import pandas as pd
from pathlib import Path
data= {

 "date": [
        "2026-01-01", "2026-01-02",
        "2026-01-02", "2026-01-03",
        "2026-01-04", "2026-01-01",
        "2026-01-02", "2026-01-03",
        "2026-01-04", "2026-01-05"
    ],

    "asset": [
        "BTC", "BTC", "BTC", "BTC", "BTC",
        "ETH", "ETH", "ETH", "ETH", "ETH"
    ],

    "close": [
        100000, 102000, 102000, None, 103500,
        3500, 3600, 3550, None, 3700
    ],

    "volume": [
        120, 135, 135, 128, None,
        900, 950, 870, 910, 1000
    ]

}

df=pd.DataFrame(data)
print(df)
print(df.shape)
print(df.info())

print("\nMissing value:")
print(df.isna().sum())
print("\nDublicate.rows:")
print(df[df.duplicated()])

df=df.drop_duplicates()

print("\nData after removing duplicates:")
print(df)
print("\nNew shape:")
print(df.shape)

df=df.dropna(subset=["close"])

pd.options.display.float_format = '{:.3f}'.format

print("\ncleaned data: ")

print(df)

print("\n data shape:")
print(df.shape)


df["date"]= pd.to_datetime(df["date"])
print("\nData after converting dates:")
df.info()
summary = df.groupby("asset")["volume"].agg(
    ["mean", "max", "min"]
)

print("\nAsset price analysis:")
print(summary)


df= df.sort_values(["asset","date"])
print("/nsorted financial data:")

print(df)

df["return_pct"]=( 
    df.groupby("asset")["close"]
                  .pct_change()*100).round(2)
print("\n return response:")
print(df[["asset","close","return_pct"]])

output_path = Path(__file__).resolve().parent / "financial_analysis.csv"

df.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print(f"\nCSV file saved successfully: {output_path}")