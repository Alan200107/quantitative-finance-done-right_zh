from math import comb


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
    q = sum(comb(20, k) * p**k * (1-p)**(20-k) for k in range(12))
    return q, 1-(1-q)**batches
