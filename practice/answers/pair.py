"""A01 核账参考。用 python practice/check_pair.py --reference 验算。"""
from decimal import Decimal
from statistics import mean


def pair(rows):
    books = {"sector": {}, "global": {}}
    for row in rows:
        if row["split"] != "test":
            continue
        rule = row["rule"]
        key = (row["entry"], row["exit"])
        if rule not in books or key[1] - key[0] != 5:
            raise ValueError(f"规则或持有期异常 {rule} {key}")
        if key in books[rule]:
            raise ValueError(f"重复持有期 {rule} {key}")
        books[rule][key] = row["net_bp"]

    sector, market = books["sector"], books["global"]
    if not sector or sector.keys() != market.keys():
        raise ValueError("缺少留出期或两个日期集合不一致")
    result = []
    for entry, exit_day in sorted(sector):
        if result and entry != result[-1][1]:
            raise ValueError(f"持有期未衔接 {entry}")
        net = sector[entry, exit_day]
        result.append((entry, exit_day, net, net - market[entry, exit_day]))
    return result


def risk(rows, rule):
    run = [r for r in rows if r["split"] == "test" and r["rule"] == rule]
    run.sort(key=lambda r: r["entry"])
    peak = run[0]["initial_nav"]
    worst = 0.0
    for row in run:
        peak = max(peak, row["end_nav"])
        loss = 1 - Decimal(str(row["end_nav"])) / Decimal(str(peak))
        worst = max(worst, float(loss))
    return mean(r["turnover"] for r in run), worst
