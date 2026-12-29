import csv
from pathlib import Path
from statistics import mean

def alarm(forecast, hit_rate, net, ready, today):
    return today >= ready and forecast >= hit_rate + 0.25 and net < 0

assert alarm(0.35, 2/20, -5.1, 1012, 1016)
assert not alarm(0.8458, 9/20, -1.95, 1012, 1011)
assert alarm(0.8458, 9/20, -1.95, 1012, 1016)
print((25*3-25*6)/100)

path = Path("results_C/predictions.csv")
if __name__ == "__main__" and path.exists():
    with path.open(encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["top_half"] == "1"]
    rows.sort(key=lambda r: int(r["day"]))
    days = sorted({int(r["day"]) for r in rows})
    for i in range(0, len(rows)-19, 20):
        batch = rows[i:i+20]
        ready = max(int(r["maturity"]) for r in batch)
        t = next((d for d in days if d >= ready), None)
        if t is None:
            break
        q, hit, net = [mean(float(r[k]) for r in batch)
                       for k in ("interaction", "win", "net_bp")]
        if alarm(q, hit, net, ready, t):
            print(ready, t, round(q-hit, 4), net)
            break
