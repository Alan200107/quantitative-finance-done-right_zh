"""四笔机会的参考实现。运行 python practice/check_quick.py --reference。"""


def visible(rows, cutoff):
    snapshot = {}
    for asset, version, published, received, pct in rows:
        if published >= cutoff or received >= cutoff:
            continue
        if asset not in snapshot or version > snapshot[asset][0]:
            snapshot[asset] = (version, pct)
    return snapshot


def evaluate(opportunities, snapshot, fee_bp=1):
    trades = []
    total = 0.0
    for asset, gross_bp in opportunities:
        if asset in snapshot and snapshot[asset][1] >= 60:
            trades.append(asset)
            total += gross_bp - 2 * fee_bp
    return trades, total / len(opportunities)
