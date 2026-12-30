from fractions import Fraction
from math import isclose

def price(xu, xd, s=100, up=120, down=90, R=1):
    xu, xd, s, up, down, R = (Fraction(str(v)) for v in (xu, xd, s, up, down, R))
    if not (R > 0 and 0 <= down < s*R < up):
        raise ValueError("检查现价、终价和利率")
    delta = (xu-xd)/(up-down)
    cash = (xd-delta*down)/R
    value = s*delta + cash
    q = (s*R-down)/(up-down)
    assert value == (q*xu+(1-q)*xd)/R
    for stock, payoff in [(up, xu), (down, xd)]:
        assert delta*stock+R*cash == payoff
    return float(value), float(delta), float(cash)

c, d, b = price(20, 0)
assert isclose(9-c, 7/3) and isclose(d*100+b, 20/3)
print("成本、持股、现金", c, d, b)
for R in (1, 1.01):
    for k in (80, 100, 110, 130):
        call = price(max(120-k, 0), max(90-k, 0), R=R)[0]
        put = price(max(k-120, 0), max(k-90, 0), R=R)[0]
        assert isclose(call-put, 100-k/R, abs_tol=1e-10)
        print(R, k, round(call, 4), round(put, 4))
