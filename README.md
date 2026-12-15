# Dashboard Performance Optimisation

**Summary:** filter load time fell from 7.646 s to 0.005 s on 1 million rows, with identical results.
The fix: aggregate once, store the small summary as Parquet, and filter that.

![Load time](load_time.png)

## Before and after
| | Before | After |
|---|---|---|
| Data read per filter change | 44.3 MB CSV | 6.3 KB summary |
| Row-by-row `apply` | Yes | No (vectorised) |
| Load time (median of 3) | 7.646 s | 0.005 s |

Preparing the summary takes 3.39 s once, and again whenever the data changes. Loading only the needed columns with smaller types uses 10 MB of memory instead of 81 MB.

## Method
`slow.py` and `fast.py` return the same two tables (sales by month and by product for one region). `benchmark.py` times both and checks that the results match.

## Choices
Pre-aggregation suits dashboards with a few fixed filters. `category` and `int32` save memory.

## Limitations
The data is simulated and the "before" version is deliberately inefficient, so a real dashboard may gain much less. Times cover data processing only, not chart drawing, and depend on the machine. The summary cannot answer questions about individual orders.

## Next time
Profile a real dashboard first to find its slowest step.

## Run
```
pip install pandas pyarrow matplotlib
python make_data.py
python benchmark.py
```
