from math import isclose

def price(xu, xd, s=100, up=120, down=90, R=1.0):
    if not (R > 0 and down < s * R < up):
        raise ValueError("检查两状态涨跌幅、利率与现货的一致性")
    delta = (xu - xd) / (up - down)
    cash = (xd - delta * down) / R
    replica = s * delta + cash
    q = (s * R - down) / (up - down)
    discounted = (q * xu + (1 - q) * xd) / R
    assert isclose(delta * up + R * cash, xu, abs_tol=1e-10)
    assert isclose(delta * down + R * cash, xd, abs_tol=1e-10)
    assert isclose(replica, discounted, abs_tol=1e-10)
    return replica, delta, cash

for R in (1, 1.01):
    for k in (80, 100, 110, 130):
        c, d, b = price(max(120-k, 0), max(90-k, 0), R=R)
        p = price(max(k-120, 0), max(k-90, 0), R=R)[0]
        assert isclose(c-p, 100-k/R, abs_tol=1e-10)
        print(R, k, round(c, 4), round(d, 4), round(b, 4))
assert isclose(price(20, 0)[0], 20/3)
