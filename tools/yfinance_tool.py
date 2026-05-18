from datetime import datetime, timedelta

import pandas as pd
import yfinance as yf
from loguru import logger

from config.settings import settings


def fetch_ohlcv(ticker: str, lookback_days: int) -> pd.DataFrame | None:
    """Busca candles OHLCV diários no yfinance para um ticker em janela de dias."""
    try:
        start_date = datetime.now() - timedelta(days=lookback_days)
        df = yf.download(
            ticker,
            start=start_date,
            interval="1d",
            auto_adjust=True,
            progress=False,
        )
        if df.empty:
            raise ValueError(f"Nenhum dado OHLCV retornado para o ticker {ticker}.")
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df = df.rename(columns=str.lower)
        required_columns = ["open", "high", "low", "close", "volume"]
        missing_columns = [column for column in required_columns if column not in df.columns]
        if missing_columns:
            raise ValueError(
                f"Colunas OHLCV ausentes para o ticker {ticker}: {', '.join(missing_columns)}"
            )
        df = df.dropna(subset=required_columns)
        df = df.sort_index(ascending=True)
        df["ticker"] = ticker
        logger.debug(f"Ticker {ticker}: {len(df)} candles retornados.")
        return df
    except Exception as error:
        logger.error(f"Erro ao buscar OHLCV para {ticker}: {error}")
        return None


def get_current_price(ticker: str) -> float | None:
    """Retorna o último preço de fechamento disponível para o ticker."""
    df = fetch_ohlcv(ticker=ticker, lookback_days=settings.lookback_days)
    if df is None or df.empty:
        return None
    return float(df["close"].iloc[-1])


def get_price_change_pct(df: pd.DataFrame) -> float:
    """Calcula a variação percentual do último fechamento versus o penúltimo."""
    if len(df.index) < 2:
        return 0.0
    previous_close = float(df["close"].iloc[-2])
    current_close = float(df["close"].iloc[-1])
    if previous_close == 0:
        return 0.0
    return ((current_close - previous_close) / previous_close) * 100
