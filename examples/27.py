from random import Random

rng = Random(7)
events = [(rng.random(), rng.choice([-1, 1]), rng.random())
          for _ in range(2000)]

def replay(events, width, share, cap=5):
    m, cash, q = 10000, 0, 0
    count = informed_count = peak = worst = 0
    fills = carry = 0
    for u, d, v in events:
        informed = u < share
        nxt = m + (4*d if informed else 0)
        accept = {1: (0.90, 0.15), 2: (0.80, 0.05)}[width]
        carry += q*(nxt-m)
        if v < accept[0 if informed else 1] and abs(q-d) <= cap:
            quote = m + d*width
            cash += d*quote
            q -= d
            fills += d*(quote-nxt)
            count += 1
            informed_count += int(informed)
        m = nxt
        equity = cash + q*m
        assert equity == carry + fills and abs(q) <= cap
        peak, worst = max(peak, abs(q)), min(worst, equity)
    return count, informed_count, peak, worst, cash+q*m

two = [(0.1, 1, 0.01), (0.8, -1, 0.01)]
assert replay(two, 1, 0.2) == (2, 1, 1, -3, -2)
assert replay(two, 1, 0.2, cap=0) == (0, 0, 0, 0, 0)
for share in (0.2, 0.4):
    for width in (1, 2):
        print(share, width, replay(events, width, share))
