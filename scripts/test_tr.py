import pandas as pd

from indicators.true_range import true_range

df = pd.DataFrame(
    {
        "High": [10, 12, 11],
        "Low": [8, 9, 10],
        "Close": [9, 11, 10.5],
    }
)

tr = true_range(
    df["High"],
    df["Low"],
    df["Close"],
)

print(tr)