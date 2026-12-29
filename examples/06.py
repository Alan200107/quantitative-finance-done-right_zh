from random import Random

def replay(upper, cap, trials=20000):
    rng = Random(42)
    hits = pending = steps = 0
    net = 0.0
    for _ in range(trials):
        x, t = 3, 0
        while 0 < x < upper and t < cap:
            x += 1 if rng.random() < 0.5 else -1
            t += 1
        hits += int(x == upper)
        pending += int(0 < x < upper)
        steps += t
        net += x - 3 - 0.01*t
    return hits/trials, steps/trials, net/trials, pending

for u in (4, 6, 10):
    p, d, v, left = replay(u, 1000)
    print(u, round(p, 3), round(d, 2), round(v, 3), left)
    assert left == 0 and abs(p - 3/u) < 0.02
    assert abs(d - 3*(u-3)) < 0.8
    assert abs(v + 0.01*3*(u-3)) < 0.15
assert replay(10, 1, 100)[3] == 100
