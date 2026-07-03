import pandas as pd

from core.validate import validate_ohlc

df = pd.DataFrame({
    "High": [10, 11, 12],
    "Low": [9, 10, 11],
    "Close": [9.5, 10.5, 11.5]
})

validate_ohlc(
    df["High"],
    df["Low"],
    df["Close"]
)

print("OK")