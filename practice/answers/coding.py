from math import comb, expm1, fsum, log1p


def revisions(rows, cutoff):
    chosen = {}
    for asset, published, received, version, value in rows:
        if max(published, received) >= cutoff:
            continue
        if asset not in chosen or version > chosen[asset][0]:
            chosen[asset] = version, value
    return {name: v for name, (_, v) in chosen.items()}


def trailing_mean(values, window):
    result = []
    running = 0
    for t, value in enumerate(values):
        result.append(running / window if t >= window else None)
        running += value
        if t >= window:
            running -= values[t-window]
    return result


def false_stop(p, batches):
    def mass(k):
        return comb(20, k) * p**k * (1-p)**(20-k)

    q = (fsum(mass(k) for k in range(12)) if p >= .5
         else 1 - fsum(mass(k) for k in range(12, 21)))
    # q 很小时 1-q 会舍入成 1。q=1 单独处理，避免对 0 取对数。
    if batches == 0 or q == 1:
        return q, float(batches > 0)
    return q, -expm1(batches * log1p(-q))
