def buy(book, requested, limit=None):
    if not isinstance(requested, int) or requested < 0:
        raise ValueError("买量须为非负整数")
    left, paid = requested, 0
    fills, depth = [], []
    for price, seq, size in sorted(book, key=lambda x: (x[0], x[1])):
        if price <= 0 or size < 0:
            raise ValueError("盘口数据不合法")
        take = min(left, size) if limit is None or price <= limit else 0
        if take:
            fills.append((price, seq, take))
            paid += price * take
            left -= take
        if size > take:
            depth.append((price, seq, size-take))
    done = requested-left
    assert done == sum(q for _, _, q in fills)
    assert done + sum(q for _, _, q in depth) == sum(q for _, _, q in book)
    return fills, depth, left, paid, paid/done/100 if done else None

asks = [(10002, 1, 400), (10001, 3, 80), (10001, 2, 120)]
for q, left, cost in [(0, 0, 0), (200, 0, 20002),
                      (300, 0, 30004), (700, 100, 60010)]:
    result = buy(asks, q)
    assert result[2:4] == (left, cost*100)
assert buy(asks, 0)[-1] is None
assert buy(asks, 150)[0][-1] == (10001, 3, 30)
assert buy(asks, 300, limit=10001)[2] == 100
print(buy(asks, 300))
