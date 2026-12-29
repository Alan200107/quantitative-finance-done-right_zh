from math import isclose, isfinite

def min_var(a, b, c, cap1=1.0, cap2=1.0):
    if not all(map(isfinite, (a, b, c, cap1, cap2))):
        raise ValueError("输入必须有限")
    if min(a, b) < 0 or c*c > a*b:
        raise ValueError("协方差矩阵不合法")
    lo, hi = max(0, 1-cap2), min(1, cap1)
    if lo > hi:
        raise ValueError("持仓上限无法覆盖全额预算")
    den = a + b - 2*c
    target = (b-c)/den if den > 0 else 0.5
    w = min(hi, max(lo, target))
    v = w*w*a + (1-w)**2*b + 2*w*(1-w)*c
    return w, 1-w, v

assert isclose(min_var(1, 4, 0)[0], 0.8)
assert min_var(1, 1, 1) == (0.5, 0.5, 1.0)
assert isclose(min_var(1.0001, 1, 0.9999)[0], 1/3)
try:
    min_var(1, 4, 0, 0.6, 0.3)
except ValueError as error:
    assert "预算" in str(error)
else:
    raise AssertionError("漏报约束冲突")
print(min_var(1, 4, 0, 0.6))
