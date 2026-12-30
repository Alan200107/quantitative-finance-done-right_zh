from math import exp, isclose, isfinite, lgamma, log

book = [(10002, 1, 400), (10001, 2, 120), (10001, 3, 80)]

def buy(qty, limit):
    if type(qty) is not int or qty < 0 or type(limit) is not int or limit <= 0:
        raise ValueError("股数须为非负整数，限价须以正整数分表示")
    left, paid, fills = qty, 0, []
    for price, seq, depth in sorted(book):
        if not left or price > limit:
            break
        n = min(left, depth)
        fills.append((seq, n))
        paid += n*price
        left -= n
    assert sum(n for seq, n in fills) + left == qty
    return paid, left, fills

def probability(ahead, rate=2, seconds=1):
    mu = rate*seconds
    if type(ahead) is not int or ahead < 0 or min(rate, seconds) < 0 or not isfinite(mu):
        raise ValueError("前方份数须为非负整数，到达强度和时长须非负且有限")
    if mu == 0:
        return 0.0
    # log(k!) = lgamma(k+1)，避免直接计算大次幂与阶乘。
    right = ahead+1 >= mu
    k = ahead+1 if right else ahead
    term = exp(k*log(mu) - mu - lgamma(k+1))
    total = 0.0
    while total + term > total:
        total += term
        if right:
            k += 1
            term *= mu/k
        else:
            term *= k/mu
            k -= 1
    return total if right else 1-total

assert buy(150, 10002)[2] == [(2, 120), (3, 30)]
assert buy(300, 10001)[:2] == (2000200, 100)
assert buy(700, 10002)[:2] == (6001000, 100)
assert buy(300, 10000) == (0, 300, [])
assert isclose(probability(0), 1-exp(-2))
assert round(probability(2, rate=3), 4) == 0.5768
f = probability(2)
now = buy(300, 10002)[0]/100 - 30000
wait = [round(2-f+(1-f)*cost, 2) for cost in (5, 2)]
assert now == 4 and wait == [5.06, 3.03]
print(now, round(f, 4), wait)
