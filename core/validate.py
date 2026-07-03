"""
共通の入力チェック
"""

import pandas as pd


def validate_ohlc(
    high: pd.Series,
    low: pd.Series,
    close: pd.Series
) -> None:
    """
    OHLCデータの入力チェック

    Parameters
    ----------
    high : pd.Series
    low : pd.Series
    close : pd.Series

    Raises
    ------
    TypeError
        pandas.Seriesでない場合
    ValueError
        長さが一致しない場合
    """

    if not isinstance(high, pd.Series):
        raise TypeError("high must be pandas.Series")

    if not isinstance(low, pd.Series):
        raise TypeError("low must be pandas.Series")

    if not isinstance(close, pd.Series):
        raise TypeError("close must be pandas.Series")

    if not (len(high) == len(low) == len(close)):
        raise ValueError("Series lengths must be equal")