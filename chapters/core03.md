### 3.1 排名相关有 0.6，为什么两个行业都买错了？

经理只能在同行中选股。四只股票同一天打分，分数越高越看好。持有期结束后，按股票编号配对。

| 股票 | 行业 | 得分 $x$ | 收益 $y$（bp） | 得分秩 $u$ | 收益秩 $v$ |
|---|---|---:|---:|---:|---:|
| 甲 | 一 | 3 | 1 | 4 | 3 |
| 乙 | 一 | 1 | 3 | 3 | 4 |
| 丙 | 二 | −1 | −3 | 2 | 1 |
| 丁 | 二 | −3 | −1 | 1 | 2 |

按名次选股只看顺序。把两列各自从小到大编号，求秩的 Pearson 相关，得到当天的 **Rank IC（秩信息系数）**。

两列秩的均值都是 2.5。甲的偏差乘积为 $1.5\times0.5=0.75$，其余三只也一样。两列偏差平方和各为 5，相关为 $3/\sqrt{5\times5}=0.6$。但甲得分比乙高，收益却少 2 bp。丙对丁也是如此。

**排查行序。** 收益表按乙、甲、丁、丙返回时，读到的是 $(3,1,-1,-3)$。两列等长，按位置配对却虚报 +1。先按编号取值再排名。并列第二、第三各记 2.5。全列相同则分母为零，记缺失。

### 3.2 得分每高一分，收益多多少？

估计幅度时，给每只股票相同权重，拟合直线 $a+bx$，最小化残差平方和 $\sum_i(y_i-a-bx_i)^2$。对截距求导，残差之和为零，故 $a=\bar y-b\bar x$。再对斜率求导，残差与得分的内积为零，解得

$$
\hat b=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}
{\sum_i(x_i-\bar x)^2}.
$$

原表两列均值为零，斜率是 $(3+3+3+3)/(9+1+1+9)=0.6$ bp/分。与 Rank IC 同值只是巧合。把收益乘二，斜率应变成 1.2，Rank IC 仍为 0.6。用这一步检查有没有把两个指标接反。

### 3.3 行业中性化要从哪两列扣掉行业均值？

估计同行内部的收益差，给每个行业独立截距 $a_g$，拟合 $y_i=a_{g(i)}+bx_i+e_i$。

固定斜率 $b$，使组内平方误差最小的截距是该组 $y-bx$ 的均值，残差为

$$
(y_i-\bar y_g)-b(x_i-\bar x_g).
$$

两列都减去各自的行业均值，同行之间的差值原样保留。

| 股票 | 组内得分 | 组内收益（bp） | 乘积 |
|---|---:|---:|---:|
| 甲 | 1 | −1 | −1 |
| 乙 | −1 | 1 | −1 |
| 丙 | 1 | −1 | −1 |
| 丁 | −1 | 1 | −1 |

组内斜率为 $-4/4=-1$ bp/分。全市场的分子 12 可以拆成行业均值贡献的 $2\times2\times2+2\times(-2)\times(-2)=16$，加上组内贡献的 −4。前者盖过了后者。

**排错先看分母。** 只给收益去均值，分子仍为 −4，分母却是 20，误报 −0.2。若各行业内部得分都相同，分母为零，斜率无定义。即使能估计，也未排除市值等因素的影响。

### 3.4 把两条斜率换成买卖名单

按得分买最高、卖空最低。约定多空两边名义金额各为净值的一倍，卖空权重取负，暂不计费用。持有期对净值的贡献为 $\sum_i w_i y_i$。

| 规则 | 甲 | 乙 | 丙 | 丁 | 毛损益 |
|---|---:|---:|---:|---:|---:|
| 全市场首尾 | 1 | 0 | 0 | −1 | +2 bp |
| 行业内首尾再等权 | 0.5 | −0.5 | 0.5 | −0.5 | −2 bp |

全市场组合多甲空丁，赚 $1-(-1)=2$ bp。同行组合每个行业净权重为零，但两笔都选错，合计 $(1-3-3+1)/2=-2$ bp。

**项目 A 让对照组与同行组持股数相同。** 全市场改为多甲乙、空丙丁，每只权重绝对值为 0.5，合计 $(1+3+3+1)/2=4$ bp。若某个行业内部全同分，同行组空置它的预算。全市场组用与同行组相同的总敞口和持股数，在所有合格行业中统一排名，仍可选到该行业的股票。

### 3.5 把四行扩展到几百天，先按什么分组？

第一天两只股票的得分为 $(1,2)$，收益为 $(2,1)$。第二天分别为 $(3,4)$ 和 $(4,3)$。每天都选错，日均 Rank IC 为 −1。把四行混排却得到 +0.6，因为第二天两列都整体升高。

先按交易日分组，再算排名和持仓，最后跨日汇总。若持有期重叠，相邻日期的结果也可能相关。

## 实战复盘

> 核对项目 A 开发期 `results_A_dev/daily_ic.csv` 的第 65 日。按行业分别给 20 日涨幅和第 66 至 71 日的开盘收益排名。D0 至 D4 的两列秩为 $(1,3,2,4,5)$、$(5,1,2,4,3)$，相关为 −0.2。四个行业等权得 `mean_sector_ic` 为 $(0.1+0.1-0.7-0.2)/4=-0.175$。同一天 20 只股票合排，`rank_ic` 却约为 +0.271。

## 动手实现

**先查样本，再排名。** 同一天把同一只股票录两次，可能同时买它、卖它，凭空赚到两行收益之差。按决策时可见的得分确定名单，留存无信号记录。入选样本若缺事后收益，先查结算，不能事后删股重排。

沿用项目 A 的行业内规则。每组至少两只股票才分配预算，合格组平分多空两侧的名义金额。组内按得分升序，同分按编号升序，空首只、多末只。合格组若全同分，该组预算留空，不分给其他组。行业缺失时先查分类表，不能把两只行业未知的股票当作同行。

```python
from math import isclose, isfinite
from statistics import mean, correlation

ids, x = "甲乙丙丁", [3, 1, -1, -3]
realized = {"乙": 3, "甲": 1, "丁": -1, "丙": -3}
assert set(ids) == realized.keys()
y = [realized[k] for k in ids]
sector, market = [1, 1, 2, 2], [0]*4

def ranks(v):
    return [sum(b < a for b in v) + (v.count(a)+1)/2 for a in v]

def check_pairs(a, b):
    if len(a) != len(b) or any(v is None or not isfinite(v) for col in (a, b) for v in col):
        raise ValueError("得分和收益必须等长、完整且有限")

def ic(a, b):
    check_pairs(a, b)
    if min(len(set(a)), len(set(b))) < 2:
        return None
    return correlation(ranks(a), ranks(b))

def evaluate(asset_ids, scores, returns, group):
    check_pairs(scores, returns)
    for col in (asset_ids, group):
        for key in col:
            valid = bool(key.strip()) if isinstance(key, str) else key is not None and isfinite(key)
            if not valid:
                raise ValueError("证券和行业编号不能缺失或为空白")
    if not len(asset_ids) == len(set(asset_ids)) == len(scores) == len(group):
        raise ValueError("每只证券恰好一行，行业和得分须对齐")
    buckets = {}
    for i, g in enumerate(group):
        buckets.setdefault(g, []).append(i)
    groups = [idx for idx in buckets.values() if len(idx) >= 2]
    w = [0.0]*len(group)
    xy = xx = 0
    for ids in groups:
        ids.sort(key=lambda i: (scores[i], asset_ids[i]))
        lo, hi = ids[0], ids[-1]
        if scores[lo] == scores[hi]:
            continue
        w[hi], w[lo] = 1/len(groups), -1/len(groups)
        mx = mean(scores[i] for i in ids)
        my = mean(returns[i] for i in ids)
        for i in ids:
            dx = scores[i]-mx
            xx += dx*dx
            xy += dx*(returns[i]-my)
    pnl = sum(a*b for a, b in zip(w, returns))
    return (xy/xx if xx else None), w, pnl

assert ranks([1, 1, 3]) == [1.5, 1.5, 3]
assert ic([1, 1], [2, 3]) is None
assert isclose(ic(x, list(realized.values())), 1)  # 故意错配
assert isclose(ic(x, y), 0.6)
assert isclose(ic([1,3,2,4,5], [5,1,2,4,3]), -0.2)
assert evaluate(ids, x, y, market) == (0.6, [1, 0, 0, -1], 2)
assert evaluate(ids, x, y, sector) == (-1, [.5, -.5, .5, -.5], -2)
assert evaluate(ids, [2, 2, -2, -2], y, sector)[0] is None
assert evaluate("ABC", [1, 2, 3], [0, 2, 2], [1, 1, 2])[1] == [-1, 1, 0]
assert evaluate("ABCD", [1, 2, 3, 3], y, sector)[1] == [-.5, .5, 0, 0]
assert evaluate("BADC", [1, 1, 3, 3], y, market)[1] == [0, -1, 1, 0]
doubled = [2*r for r in y]
assert isclose(ic(x, doubled), ic(x, y))
assert evaluate(ids, x, doubled, market)[::2] == (1.2, 4)
assert (sum(y[:2])-sum(y[2:]))/2 == 4  # 得分已降序，取两对
print(evaluate(ids, x, y, sector))
```

Python 3.10 及以上输出 `(-1.0, [0.5, -0.5, 0.5, -0.5], -2.0)`。

## 变式练习

### 强行业再多赚 10 bp

只给甲、乙各加 10 bp，两条回归斜率和同行组合的毛损益如何变化？

**提示** 比较组内收益差与原始得分的加权和。

**解答** 原始得分均值为零，分子增加 $10(3+1)=40$，全市场斜率变成 $52/20=2.6$。组内收益差不变，组内斜率仍是 −1，同行组合仍亏 2 bp。

### 每个行业在回归中权重相同吗？

两行业的组内斜率为 1 和 −1，组内得分平方和分别为 9 和 1。合并后的组内斜率是多少？

**提示** 用分母乘斜率还原各自的分子。

**解答** 合并斜率为 $(9-1)/(9+1)=0.8$，给每个行业同等权重平均斜率则为 0。要评价行业等权组合，应查看各行业实际贡献。

## 面试追问

**如果允许主动配置行业，还要中性化吗？**

若目标包括行业轮动，去均值会删掉想预测的行业差异，本例就丢掉分子中的 +16。应拆开评估行业配置与同行选股。

> I would test sector allocation separately. Demeaning removes the signal we want to trade.
