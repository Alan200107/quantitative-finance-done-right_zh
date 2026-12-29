from heapq import heappush, heapreplace
from math import isfinite
from random import Random

def kth_lowest(stream, k):
    if type(k) is not int or k < 1:
        raise ValueError("k 必须是正整数")
    heap = []
    for price in stream:
        if not isfinite(price):
            raise ValueError("价格无效")
        if len(heap) < k:
            heappush(heap, -price)
        elif price < -heap[0]:
            heapreplace(heap, -price)
    if len(heap) < k:
        raise ValueError("有效报价不足")
    return -heap[0]

rng = Random(42)
for quotes in ([0.6, 0.4, 0.8, 0.1, 0.4], [0.2]*4,
               [rng.random() for _ in range(30)]):
    for k, want in enumerate(sorted(quotes), 1):
        assert kth_lowest(iter(quotes), k) == want
print(kth_lowest([0.6, 0.4, 0.8, 0.1, 0.4], 2))
