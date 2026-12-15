"""Create sales.csv with 1 million rows."""
import numpy as np, pandas as pd
rng = np.random.default_rng(1); n = 1_000_000
pd.DataFrame({"date": pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 730, n), "D"),
              "region": rng.choice(["North","South","East","West"], n),
              "product": rng.choice(["Laptop","Phone","Tablet","Headphones"], n),
              "quantity": rng.integers(1, 6, n),
              "price": rng.choice([45000, 18000, 22000, 2500], n),
              "note": rng.choice(["online order","store order","phone order"], n)}).to_csv("sales.csv", index=False)
