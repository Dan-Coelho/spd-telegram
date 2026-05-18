import pandas as pd
import pandas_ta as ta
from loguru import logger


def calculate_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """Enriquece o DataFrame OHLCV com indicadores técnicos calculados."""
    if df.empty:
        return df
    result = df.copy()
    _ = ta
    result.ta.sma(length=20, append=True)
    result.ta.sma(length=50, append=True)
    result.ta.sma(length=200, append=True)
    result.ta.ema(length=9, append=True)
    result.ta.ema(length=21, append=True)
    result.ta.rsi(length=14, append=True)
    result.ta.macd(fast=12, slow=26, signal=9, append=True)
    result.ta.bbands(length=20, std=2, append=True)
    result.ta.atr(length=14, append=True)
    result.ta.obv(append=True)
    result["volume_rel"] = result["volume"] / result["volume"].rolling(20).mean()
    logger.debug("Indicadores técnicos calculados com sucesso.")
    return result


def get_indicator_summary(df: pd.DataFrame) -> dict:
    """Retorna os valores mais recentes dos principais indicadores técnicos."""
    if df.empty:
        return {}
    last = df.iloc[-1]
    indicator_columns = [
        "SMA_20",
        "SMA_50",
        "SMA_200",
        "EMA_9",
        "EMA_21",
        "RSI_14",
        "MACD_12_26_9",
        "MACDh_12_26_9",
        "MACDs_12_26_9",
        "BBL_20_2.0",
        "BBM_20_2.0",
        "BBU_20_2.0",
        "BBB_20_2.0",
        "ATRr_14",
        "OBV",
        "volume_rel",
    ]
    summary = {}
    for column in indicator_columns:
        value = last.get(column)
        summary[column] = None if pd.isna(value) else float(value)
    return summary


def detect_macd_crossover(df: pd.DataFrame) -> str:
    """Identifica cruzamento recente entre linha MACD e linha de sinal."""
    if len(df.index) < 2:
        return "none"
    required_columns = {"MACD_12_26_9", "MACDs_12_26_9"}
    if not required_columns.issubset(df.columns):
        return "none"
    previous_diff = df["MACD_12_26_9"].iloc[-2] - df["MACDs_12_26_9"].iloc[-2]
    current_diff = df["MACD_12_26_9"].iloc[-1] - df["MACDs_12_26_9"].iloc[-1]
    if pd.isna(previous_diff) or pd.isna(current_diff):
        return "none"
    if previous_diff <= 0 and current_diff > 0:
        return "bullish"
    if previous_diff >= 0 and current_diff < 0:
        return "bearish"
    return "none"


def classify_rsi(rsi_value: float) -> str:
    """Classifica o RSI em sobrecomprado, sobrevendido ou neutro."""
    if rsi_value > 70:
        return "sobrecomprado"
    if rsi_value < 30:
        return "sobrevendido"
    return "neutro"


def detect_bollinger_squeeze(df: pd.DataFrame) -> bool:
    """Retorna True quando a largura de Bollinger está comprimida no percentil 20."""
    if "BBB_20_2.0" not in df.columns:
        return False
    bbb_series = df["BBB_20_2.0"].dropna()
    if len(bbb_series) < 50:
        return False
    last_50 = bbb_series.tail(50)
    threshold = last_50.quantile(0.2)
    return bool(last_50.iloc[-1] < threshold)
