from math import exp, factorial, isclose

book = [(10002, 1, 400), (10001, 2, 120), (10001, 3, 80)]

def buy(qty, limit):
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
    return 1-exp(-mu)*sum(mu**k/factorial(k) for k in range(ahead+1))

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
