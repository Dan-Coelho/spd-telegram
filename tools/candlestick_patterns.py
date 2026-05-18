import pandas as pd


def is_bullish(candle: pd.Series) -> bool:
    """Retorna True quando o candle fecha acima da abertura."""
    return float(candle["close"]) > float(candle["open"])


def is_bearish(candle: pd.Series) -> bool:
    """Retorna True quando o candle fecha abaixo da abertura."""
    return float(candle["close"]) < float(candle["open"])


def body_size(candle: pd.Series) -> float:
    """Calcula o tamanho absoluto do corpo do candle."""
    return abs(float(candle["close"]) - float(candle["open"]))


def upper_shadow(candle: pd.Series) -> float:
    """Calcula a sombra superior do candle."""
    return float(candle["high"]) - max(float(candle["open"]), float(candle["close"]))


def lower_shadow(candle: pd.Series) -> float:
    """Calcula a sombra inferior do candle."""
    return min(float(candle["open"]), float(candle["close"])) - float(candle["low"])


def detect_doji(candle: pd.Series) -> bool:
    """Detecta doji quando o corpo é menor que 10% da amplitude total."""
    candle_range = float(candle["high"]) - float(candle["low"])
    if candle_range <= 0:
        return False
    return body_size(candle) < candle_range * 0.1


def detect_hammer(candle: pd.Series) -> bool:
    """Detecta hammer por sombra inferior longa e sombra superior curta."""
    body = body_size(candle)
    if body == 0:
        return False
    return lower_shadow(candle) >= (2 * body) and upper_shadow(candle) <= (0.5 * body)


def detect_shooting_star(candle: pd.Series) -> bool:
    """Detecta shooting star por sombra superior longa e inferior curta."""
    body = body_size(candle)
    if body == 0:
        return False
    return upper_shadow(candle) >= (2 * body) and lower_shadow(candle) <= (0.5 * body)


def detect_bullish_engulfing(prev: pd.Series, curr: pd.Series) -> bool:
    """Detecta engolfo de alta entre candle anterior e atual."""
    if not is_bearish(prev) or not is_bullish(curr):
        return False
    prev_open = float(prev["open"])
    prev_close = float(prev["close"])
    curr_open = float(curr["open"])
    curr_close = float(curr["close"])
    return curr_open <= prev_close and curr_close >= prev_open


def detect_bearish_engulfing(prev: pd.Series, curr: pd.Series) -> bool:
    """Detecta engolfo de baixa entre candle anterior e atual."""
    if not is_bullish(prev) or not is_bearish(curr):
        return False
    prev_open = float(prev["open"])
    prev_close = float(prev["close"])
    curr_open = float(curr["open"])
    curr_close = float(curr["close"])
    return curr_open >= prev_close and curr_close <= prev_open


def detect_morning_star(c1: pd.Series, c2: pd.Series, c3: pd.Series) -> bool:
    """Detecta padrão morning star em sequência de três candles."""
    if not is_bearish(c1) or not is_bullish(c3):
        return False
    c1_body = body_size(c1)
    c2_body = body_size(c2)
    c3_body = body_size(c3)
    if c1_body == 0 or c3_body == 0:
        return False
    c1_mid = (float(c1["open"]) + float(c1["close"])) / 2
    return c2_body <= (c1_body * 0.5) and c3_body >= (c1_body * 0.7) and float(c3["close"]) > c1_mid


def detect_evening_star(c1: pd.Series, c2: pd.Series, c3: pd.Series) -> bool:
    """Detecta padrão evening star em sequência de três candles."""
    if not is_bullish(c1) or not is_bearish(c3):
        return False
    c1_body = body_size(c1)
    c2_body = body_size(c2)
    c3_body = body_size(c3)
    if c1_body == 0 or c3_body == 0:
        return False
    c1_mid = (float(c1["open"]) + float(c1["close"])) / 2
    return c2_body <= (c1_body * 0.5) and c3_body >= (c1_body * 0.7) and float(c3["close"]) < c1_mid


def detect_inside_bar(prev: pd.Series, curr: pd.Series) -> bool:
    """Detecta inside bar quando o candle atual fica dentro do anterior."""
    return float(curr["high"]) <= float(prev["high"]) and float(curr["low"]) >= float(prev["low"])


def detect_patterns(df: pd.DataFrame) -> list[str]:
    """Avalia os últimos candles e retorna nomes dos padrões detectados."""
    required_columns = {"open", "high", "low", "close"}
    if len(df.index) < 2 or not required_columns.issubset(df.columns):
        return []

    last_3 = df.tail(3)
    patterns: list[str] = []

    prev = last_3.iloc[-2]
    curr = last_3.iloc[-1]

    if detect_doji(curr):
        patterns.append("Doji")
    if detect_hammer(curr) and is_bearish(prev):
        patterns.append("Hammer")
    if detect_shooting_star(curr):
        patterns.append("Shooting Star")
    if detect_bullish_engulfing(prev, curr):
        patterns.append("Bullish Engulfing")
    if detect_bearish_engulfing(prev, curr):
        patterns.append("Bearish Engulfing")
    if detect_inside_bar(prev, curr):
        patterns.append("Inside Bar")

    if len(last_3.index) == 3:
        c1 = last_3.iloc[-3]
        c2 = last_3.iloc[-2]
        c3 = last_3.iloc[-1]
        if detect_morning_star(c1, c2, c3):
            patterns.append("Morning Star")
        if detect_evening_star(c1, c2, c3):
            patterns.append("Evening Star")

    return patterns
