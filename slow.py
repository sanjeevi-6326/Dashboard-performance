"""Before: read the whole CSV and loop over rows each time the filter changes."""
import pandas as pd
def dashboard(region):
    df = pd.read_csv("sales.csv")
    df["amount"] = df.apply(lambda r: r["quantity"] * r["price"], axis=1)
    df["month"] = df.apply(lambda r: r["date"][:7], axis=1)
    d = df[df.region == region]
    return d.groupby("month").amount.sum(), d.groupby("product").amount.sum()
