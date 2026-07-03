import pandas as pd

from indicators.atr import atr

df = pd.DataFrame(
    {
        "High": [10,11,12,13,14,15,16,17,18,19,20,21,22,23,24],
        "Low":  [9,10,11,12,13,14,15,16,17,18,19,20,21,22,23],
        "Close":[9.5,10.5,11.5,12.5,13.5,14.5,15.5,16.5,17.5,18.5,19.5,20.5,21.5,22.5,23.5],
    }
)

print(atr(df.High, df.Low, df.Close))