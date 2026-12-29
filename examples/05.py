from random import Random

def wait(events, target):
    if target not in ("HH", "HT"):
        raise ValueError("只处理 HH 和 HT")
    state, n = 0, 0
    for n, event in enumerate(events, 1):
        if event not in ("H", "T"):
            raise ValueError("未知方向")
        if state == 1 and event == target[1]:
            return n, True
        state = int(event == "H")
    return n, False

assert wait("THH", "HH") == (3, True)
assert wait("HHHT", "HT") == (4, True)
assert wait("HTT", "HH") == (3, False)

for pattern, theory in [("HH", 6), ("HT", 4)]:
    rng = Random(42)
    total = missed = 0
    trials = 30000
    for _ in range(trials):
        seq = ("H" if rng.random() < 0.5 else "T" for _ in range(200))
        steps, done = wait(seq, pattern)
        total += steps
        missed += int(not done)
    estimate = total / trials
    print(pattern, round(estimate, 3), missed)
    assert missed == 0 and abs(estimate-theory) < 0.15
