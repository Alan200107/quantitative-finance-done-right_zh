from math import isclose

def review(informed, others):
    i, ni = informed
    o, no = others
    if min(i, ni, o, no) < 0:
        raise ValueError("计数不能为负")
    n = i + ni + o + no
    if not n:
        raise ValueError("没有报价")
    f = i + o
    pnl = -2*i + o
    return f/n, i/f if f else None, pnl/f if f else None, pnl/n

a = review((18, 2), (12, 68))
b = review((6, 14), (24, 56))
assert a == (0.3, 0.6, -0.8, -0.24)
assert b == (0.3, 0.2, 0.4, 0.12)
assert review((0, 2), (0, 8)) == (0, None, None, 0)
assert isclose(a[0] * a[2], a[3])
print(a, b)
