"""练习二参考。由 python practice/check_monitor.py --reference 调用。"""
from math import fsum

from cases import BATCH, COST, GAP


def calibration(book, asof, chosen):
    group = book.loc[(book.maturity <= asof) & (book.chosen == chosen)]
    if group.empty:
        return None
    return len(group), group.p.mean(), group.win.mean(), ((group.p - group.win)**2).mean()


def replay(book):
    # 两笔/日，按信号日编号分批。等待队列只需保存下一批的编号。
    pool = book.loc[book.chosen].sort_values("day")
    size = BATCH * 2
    start = 0
    for today in sorted(book.day.unique()):
        while start + size <= len(pool):
            batch = pool.iloc[start:start+size]
            if batch.maturity.max() > today:
                break
            predicted = fsum(batch.p)
            pnl = (9*batch.win - 5 - COST).mean()
            if predicted >= batch.win.sum() + GAP*size and pnl < 0:
                return int(today)
            start += size
    return None


def impact(book, stop):
    execute = book.chosen if stop is None else book.chosen & (book.day < stop)
    net = 9*book.win - 5 - COST
    return execute.mean(), (book.chosen*net).mean(), (execute*net).mean()
