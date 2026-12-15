import os, time, statistics, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import slow, fast
def timed(f, *a):
    t = time.perf_counter(); out = f(*a); return time.perf_counter() - t, out
prep, _ = timed(fast.prepare)
s = [timed(slow.dashboard, "South") for _ in range(3)]
f = [timed(fast.dashboard, "South") for _ in range(3)]
for x, y in zip(s[0][1], f[0][1]): assert x.to_dict() == y.to_dict(), "results differ"
a, b = statistics.median(t for t, _ in s), statistics.median(t for t, _ in f)
big = pd.read_csv("sales.csv")
small = pd.read_csv("sales.csv", usecols=["region","product","quantity","price"], dtype={"region":"category","product":"category","quantity":"int32","price":"int32"})
text = (f"Before: {a:.3f} s per filter change\nAfter: {b:.3f} s per filter change\nSpeed-up: {a/b:.0f}x\n"
        f"One-time preparation: {prep:.2f} s\nsales.csv: {os.path.getsize('sales.csv')/1e6:.1f} MB, summary.parquet: {os.path.getsize('summary.parquet')/1e3:.1f} KB\n"
        f"Memory, all columns vs needed columns with small types: {big.memory_usage(deep=True).sum()/1e6:.0f} MB vs {small.memory_usage(deep=True).sum()/1e6:.0f} MB\nResults identical: yes\n")
print(text); open("results.txt", "w").write(text)
plt.figure(figsize=(9, 9)); bars = plt.bar(["Before", "After"], [a, b], color=["#64748b", "#0ea5e9"])
plt.bar_label(bars, labels=[f"{a:.2f} s", f"{b:.3f} s"], fontsize=18)
plt.title("Dashboard load time per filter change (1 million rows)", fontsize=14); plt.ylabel("seconds"); plt.tight_layout(); plt.savefig("load_time.png", dpi=120)
