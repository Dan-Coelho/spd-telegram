import asyncio
from dataclasses import dataclass

import pandas as pd
from loguru import logger

from config.settings import settings
from tools import detect_patterns
from tools.brapi_tool import fetch_ohlcv_brapi
from tools.indicators_tool import calculate_indicators, get_indicator_summary
from tools.yfinance_tool import fetch_ohlcv, get_current_price, get_price_change_pct


@dataclass
class MarketDataResult:
    ticker: str
    current_price: float
    price_change_pct: float
    df: pd.DataFrame
    indicators: dict
    patterns: list[str]
    support_level: float
    resistance_level: float
    data_source: str
    error: str | None


def calculate_support_resistance(df: pd.DataFrame) -> tuple[float, float]:
    if df.empty:
        return 0.0, 0.0
    last_20 = df.tail(20)
    support = float(last_20["low"].min())
    resistance = float(last_20["high"].max())
    return support, resistance


def _fetch_brapi_fallback(ticker: str) -> pd.DataFrame | None:
    try:
        return asyncio.run(fetch_ohlcv_brapi(ticker=ticker, lookback_days=settings.lookback_days))
    except RuntimeError as error:
        logger.error(f"Erro de loop ao executar fallback brapi para {ticker}: {error}")
        return None


def fetch_market_data(ticker: str) -> MarketDataResult:
    data_source = "yfinance"
    df = None
    try:
        df = fetch_ohlcv(ticker=ticker, lookback_days=settings.lookback_days)
    except Exception as error:
        logger.error(f"Falha ao coletar dados via yfinance para {ticker}: {error}")

    if df is None or df.empty:
        data_source = "brapi"
        df = _fetch_brapi_fallback(ticker)

    if df is None or df.empty:
        error_message = f"Falha ao coletar dados para {ticker} via yfinance e brapi."
        logger.error(error_message)
        return MarketDataResult(
            ticker=ticker,
            current_price=0.0,
            price_change_pct=0.0,
            df=pd.DataFrame(),
            indicators={},
            patterns=[],
            support_level=0.0,
            resistance_level=0.0,
            data_source=data_source,
            error=error_message,
        )

    df = calculate_indicators(df)
    indicators = get_indicator_summary(df)
    patterns = detect_patterns(df)
    support_level, resistance_level = calculate_support_resistance(df)
    current_price = get_current_price(ticker)
    if current_price is None:
        current_price = float(df["close"].iloc[-1])
    price_change_pct = get_price_change_pct(df)

    logger.info(f"Dados de mercado coletados com sucesso para {ticker} via {data_source}.")
    return MarketDataResult(
        ticker=ticker,
        current_price=float(current_price),
        price_change_pct=float(price_change_pct),
        df=df,
        indicators=indicators,
        patterns=patterns,
        support_level=support_level,
        resistance_level=resistance_level,
        data_source=data_source,
        error=None,
    )


def fetch_all_tickers(tickers: list[str]) -> list[MarketDataResult]:
    results: list[MarketDataResult] = []
    for ticker in tickers:
        try:
            results.append(fetch_market_data(ticker))
        except Exception as error:
            logger.error(f"Erro ao coletar dados para {ticker}: {error}")
            results.append(
                MarketDataResult(
                    ticker=ticker,
                    current_price=0.0,
                    price_change_pct=0.0,
                    df=pd.DataFrame(),
                    indicators={},
                    patterns=[],
                    support_level=0.0,
                    resistance_level=0.0,
                    data_source="none",
                    error=str(error),
                )
            )
    return results
