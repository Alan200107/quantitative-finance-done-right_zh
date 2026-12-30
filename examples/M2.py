import csv
from math import fsum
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
    # 离线核对项目 C 默认日历。整表校验只查文件，暂停决策只用已成熟的批次。
    days = range(811, 1107, 5)
    book = {d: {} for d in days}
    with path.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            d, a = int(r["day"]), r["asset"]
            if d not in book or a in book[d] or int(r["maturity"]) != d+6:
                raise ValueError("信号日、重复证券或成熟日异常")
            if r["win"] not in ("0", "1") or float(r["net_bp"]) != 9*int(r["win"])-6:
                raise ValueError("命中标签与净损益不符")
            if not 0 <= float(r["interaction"]) <= 1:
                raise ValueError("预测概率必须在 0 到 1 之间")
            book[d][a] = r
    rows = []
    for day in book.values():
        if set(day) != set("ABCD"):
            raise ValueError("每个信号日须有 A–D 各一行")
        ranked = sorted(day.values(), key=lambda r: (-float(r["interaction"]), r["asset"]))
        if [r["top_half"] for r in ranked] != ["1", "1", "0", "0"]:
            raise ValueError("纸面入选标记与当日排名不符")
        rows.extend(ranked[:2])
    for i in range(0, len(rows), 20):
        batch = rows[i:i+20]
        ready = max(int(r["maturity"]) for r in batch)
        t = next((d for d in days if d >= ready), None)
        if t is None:
            break
        # 先按整批胜数判定，避免先除以 20 时把略低于门槛的值舍入到门槛上。
        predicted = fsum(float(r["interaction"]) for r in batch)
        wins = sum(int(r["win"]) for r in batch)
        net = mean(float(r["net_bp"]) for r in batch)
        if predicted >= wins+5 and net < 0:
            print(ready, t, round((predicted-wins)/20, 4), net)
            break
