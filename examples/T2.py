events = [(True, 1, .10), (False, -1, .10),
          (True, 1, .85), (False, -1, .01)]

def replay(width, cap=5):
    rates = {1: (.90, .15), 2: (.80, .05)}[width]
    mid = 10000
    q = cash = fills = carry = count = 0
    for informed, d, v in events:
        nxt = mid + (4*d if informed else 0)
        carry += q*(nxt-mid)
        if v < rates[0 if informed else 1] and abs(q-d) <= cap:
            price = mid + d*width
            q -= d
            cash += d*price
            fills += d*(price-nxt)
            count += 1
        mid = nxt
        assert abs(q) <= cap
        assert cash+q*mid == fills+carry
    return count, fills, carry, q, cash+q*mid

assert replay(1) == (4, -4, 0, 0, -4)
assert replay(2) == (2, 0, -4, 0, -4)
assert replay(1, cap=0) == (0, 0, 0, 0, 0)
print(replay(1), replay(2))
