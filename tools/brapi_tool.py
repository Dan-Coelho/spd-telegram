import httpx
import pandas as pd
from loguru import logger

from config.settings import settings

BRAPI_BASE_URL = "https://brapi.dev/api"


async def fetch_ohlcv_brapi(ticker: str, lookback_days: int) -> pd.DataFrame | None:
    """Busca candles OHLCV na brapi como fallback para ativos da B3."""
    normalized_ticker = ticker.removesuffix(".SA")
    url = f"{BRAPI_BASE_URL}/quote/{normalized_ticker}?range=3mo&interval=1d"
    timeout_seconds = int(getattr(settings, "brapi_timeout_seconds", 10))
    try:
        async with httpx.AsyncClient(timeout=timeout_seconds) as client:
            response = await client.get(url)
            response.raise_for_status()
        payload = response.json()
        candles = payload["results"][0]["historicalDataPrice"]
        if not candles:
            raise ValueError(f"Nenhum candle retornado pelo brapi para {normalized_ticker}.")
        df = pd.DataFrame(candles)
        required_columns = ["date", "open", "high", "low", "close", "volume"]
        missing_columns = [column for column in required_columns if column not in df.columns]
        if missing_columns:
            missing_columns_str = ", ".join(missing_columns)
            raise ValueError(
                "Colunas ausentes no retorno do brapi para "
                f"{normalized_ticker}: {missing_columns_str}"
            )
        df = df[required_columns]
        df["date"] = pd.to_datetime(df["date"], unit="s", utc=True)
        df = df.set_index("date")
        df = df.sort_index(ascending=True)
        df = df.dropna(subset=["open", "high", "low", "close", "volume"])
        df["ticker"] = ticker
        if lookback_days > 0:
            df = df.tail(lookback_days)
        logger.debug(f"Ticker {ticker}: {len(df)} candles retornados via brapi.")
        if df.empty:
            raise ValueError(f"Sem dados válidos de OHLCV após limpeza para {normalized_ticker}.")
        return df
    except httpx.HTTPError as error:
        logger.error(f"Erro HTTP ao buscar dados no brapi para {normalized_ticker}: {error}")
        return None
    except KeyError as error:
        logger.error(f"Campo ausente no payload do brapi para {normalized_ticker}: {error}")
        return None
    except ValueError as error:
        logger.error(f"Erro de validação no brapi para {normalized_ticker}: {error}")
        return None
