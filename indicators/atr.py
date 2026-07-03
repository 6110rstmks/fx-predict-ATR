"""
Average True Range (ATR) using Wilder's smoothing.
"""

import pandas as pd

from indicators.true_range import true_range
from core.validate import validate_ohlc


def atr(
    high: pd.Series,
    low: pd.Series,
    close: pd.Series,
    period: int = 14,
) -> pd.Series:
    """
    Calculate Average True Range using Wilder's smoothing.

    Parameters
    ----------
    high : pd.Series
    low : pd.Series
    close : pd.Series
    period : int

    Returns
    -------
    pd.Series
    """

    validate_ohlc(high, low, close)

    tr = true_range(high, low, close)

    atr = pd.Series(index=tr.index, dtype="float64")

    # 最初のATR
    atr.iloc[period - 1] = tr.iloc[:period].mean()

    # Wilder smoothing
    for i in range(period, len(tr)):
        atr.iloc[i] = (
            atr.iloc[i - 1] * (period - 1)
            + tr.iloc[i]
        ) / period

    atr.name = f"ATR_{period}"

    return atr