"""After: aggregate once, save as Parquet, filter the small table."""
import pandas as pd
def prepare():
    df = pd.read_csv("sales.csv", usecols=["date","region","product","quantity","price"],
                     dtype={"region":"category","product":"category","quantity":"int32","price":"int32"}, parse_dates=["date"])
    df["amount"] = df.quantity.astype("int64") * df.price
    df["month"] = df.date.dt.strftime("%Y-%m")
    df.groupby(["region","month","product"], observed=True, as_index=False).amount.sum().to_parquet("summary.parquet")
def dashboard(region):
    d = pd.read_parquet("summary.parquet", filters=[("region", "==", region)])
    return d.groupby("month").amount.sum(), d.groupby("product", observed=True).amount.sum()
