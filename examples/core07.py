from math import isclose, sqrt

def allocation(a, b, c, cap_a=1, cap_b=1, old=0.5):
    if min(a, b) < 0 or c*c > a*b:
        raise ValueError("协方差矩阵无效")
    lo, hi = max(0, 1-cap_b), min(1, cap_a)
    if lo > hi:
        raise ValueError("上限与全额投资冲突")
    d = a+b-2*c
    w = (b-c)/d if d > 0 else old
    w = min(hi, max(lo, w))
    v = a*w*w + b*(1-w)**2 + 2*c*w*(1-w)
    return w, sqrt(max(0, v))

assert allocation(1, 4, 0)[0] == 0.8
assert allocation(1, 1, 1, old=0.4)[0] == 0.4
w, sd = allocation(1, 4, 0, 0.6)
assert w == 0.6 and isclose(sd, 1)
print(w, sd)
for c in [0.9999, 0.9*0.9999]:
    print(f"{allocation(1.0001, 1, c)[0]:.2%}")
try:
    allocation(1, 4, 0, 0.6, 0.3)
except ValueError as e:
    print(e)
else:
    raise AssertionError("放过了不可行约束")
