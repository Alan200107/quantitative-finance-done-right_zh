from statistics import mean, pstdev
from math import isclose

def op(day):
    return 2*day

def close(day):
    return 2*day+1

def mature(cutoff):
    return [t for t in range(1, 141)
            if close(t) < cutoff and op(t+6) < cutoff]

def split(val_start, test_start, test_end, review_day):
    if not 1 < val_start < test_start <= test_end:
        raise ValueError("日期顺序错误")
    train = mature(close(val_start))
    val = [t for t in mature(close(test_start)) if t >= val_start]
    test = list(range(test_start, test_end+1))
    if not train or not val or op(test_end+6) >= close(review_day):
        raise ValueError("样本不足或测试标签未成熟")
    return train, val, test

assert max(mature(close(100))) == 94
assert max(mature(op(100))) == 93
train, val, test = split(100, 120, 129, 135)
assert train[-1] == 94 and val == list(range(100, 115))
assert test[0] == 120 and test[-1] == 129
for part in [train, val, test]:
    print(part[0], part[-1], "最后退出日", part[-1]+6)

def y(t):
    return 1 if t <= 80 else -1

def fit(days, window):
    selected = days if window is None else days[-window:]
    return mean(y(t) for t in selected)

def score(pred, days):
    return mean((y(t)-pred)**2 for t in days)

assert isclose(fit(train, 20), -0.4)
losses = {w: score(fit(train, w), val) for w in (None, 20)}
choice = min(losses, key=losses.get)
final = fit(mature(close(test[0])), choice)
print("窗口", choice, "测试误差", score(final, test))
assert choice == 20 and final == -1

def transform(values, end):
    x = values[:end]
    return (2-mean(x))/pstdev(x)

a, b = [0, 2, 100], [0, 2, -100]
assert transform(a, 2) == transform(b, 2) == 1
assert transform(a, 3) < 0 < transform(b, 3)
