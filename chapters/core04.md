### 4.1 换成模型 B，同一天能少错多少？

同事说 B 误差更小，回测也赚了钱。先查误差，再查周报。两份日志按资产、预测时点和标签区间配对。用 A 的绝对误差减 B，正数表示 B 领先。

| 交易日 | A 绝对误差（bp） | B 绝对误差（bp） | 差值 $D=A-B$ |
|---|---:|---:|---:|
| 一 | 2 | 1 | 1 |
| 二 | 4 | 3 | 1 |
| 三 | 6 | 7 | −1 |
| 四 | 8 | 5 | 3 |

平均少错 1 bp。差值减去均值后为 $(0,0,-2,2)$，样本方差为 $8/3$。从两列分别计算也应得到

$$
s_D^2=s_A^2+s_B^2-2s_{AB}
=\frac{20}{3}+\frac{20}{3}-2\frac{16}{3}=\frac83.
$$

同一天两边的误差往往一起变大。上式用协方差扣掉这部分共同波动。把 B 倒序按行拼接，平均差仍为 1，差值却变成 $(-3,-3,3,7)$，样本方差跳到 24。验收时打乱行序但保留日期键，整列差值都应不变。

### 4.2 平均改善 1 bp，为什么还不能换模型？

暂时假设四天的差值独立同分布且服从正态分布。方差未知，用样本标准差估计波动。均值的估计标准误为 $\sqrt{(8/3)/4}=0.8165$ bp。用自由度 3 的 t 分布给出双侧 95% 置信区间，

$$
1\pm3.182\times0.8165\approx[-1.60,3.60]\ \mathrm{bp}.
$$

区间还容许 B 平均多错 1.6 bp。即使能确认误差下降，也要另查扣费后的收益。刚才把标准差除以 $\sqrt{4}$，依赖的是四天彼此独立。若同一个冲击重复出现在多行，均值的标准误就要重算。

### 4.3 七天滚出三行，哪一天影响最大？

**周报手算。** 固定本金下，七天的净损益依次为 2、−1、3、0、−2、4、1 bp。窗口依次覆盖第 1 至 5、2 至 6、3 至 7 天，算出三个五日和与均值。若只把第 3 天的损益加 1 bp，均值会变多少？改动第 1 天呢？

<details><summary>核对手算 · 从每一天出现的次数推到均值方差</summary>

空格表示该天不在窗口内。

| 窗口 | 日 1 | 日 2 | 日 3 | 日 4 | 日 5 | 日 6 | 日 7 | 和（bp） |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 至 5 | 2 | −1 | 3 | 0 | −2 | | | 2 |
| 2 至 6 | | −1 | 3 | 0 | −2 | 4 | | 4 |
| 3 至 7 | | | 3 | 0 | −2 | 4 | 1 | 6 |
| 次数 | 1 | 2 | 3 | 3 | 3 | 2 | 1 | |

三行平均赚 $(2+4+6)/3=4$ bp。第 3 天若多赚 1 bp，三行一起增加 1，均值也多 1。第 1 天若多赚 1 bp，只有一行变化，均值只多 $1/3$。

**为什么要数每一天？** 记第 $j$ 天出现 $c_j$ 次。把三行加起来再除以 3，等于给第 $j$ 天的损益乘 $c_j/3$。同一个冲击乘 3，方差就乘 9。若各日独立且方差同为 $\sigma^2$，可以逐日加总方差，

$$
\operatorname{Var}(\bar Y)=\frac{\sigma^2}{3^2}\sum_j c_j^2
=\frac{\sigma^2}{9}(1+4+9+9+9+4+1)
=\frac{37\sigma^2}{9}.
$$

这里 $\bar Y$ 是三个五日和的平均值。若程序给出 $15\sigma^2/9$，说明它把 15 个非空单元格当成了 15 个独立冲击。

</details>

用这张小表测试代码，接着[复核周报](#sample)。写好三句话后再读 4.4 和 4.5 核对。已经从试做页完成周报的读者，直接往下读。

### 4.4 100 个窗口到底有多少证据？

假定 104 天的净损益独立同分布、服从正态分布，单日标准差已知为 10 bp。用下面四步核对刚才的结果。

1. **先对窗口。** 五日窗口有 $104-5+1=100$ 个。第 1 至 5 天和第 100 至 104 天分别合计 6.4609、2.0459 bp，100 个五日和的均值为 8.43 bp。直接拿日均值乘 5 会改变两端的权重。
2. **重现原区间。** 单个五日和的方差是 $5\times10^2$。同事假定 100 个窗口独立，均值标准误取 $10\sqrt{5/100}=2.2361$ bp。双侧 95% 区间用均值加减 $1.96$ 倍标准误。这里单日标准差已知，且正态变量的线性组合仍为正态。
3. **逐天数次数。** 前四天用到 1、2、3、4 次，最后四天倒过来，中间 96 天各用五次。总次数为 $2(1+2+3+4)+96\times5=500$，平方和为 $2(1^2+2^2+3^2+4^2)+96\times25=2460$。
4. **只替换标准误。** 沿用七天小表的公式，把分母的 3 换成 100，开方得 $10\sqrt{2460}/100=4.9598$ bp。均值不变，95% 区间从 $[4.05,12.81]$ 扩至 $[-1.29,18.15]$ bp。区间下限已低于零。

**面试时分清三个数。** 修正后的方差是原来的 $2460/500=4.92$ 倍，标准误是原来的 $\sqrt{4.92}\approx2.22$ 倍。独立样本的均值方差与样本数成反比，所以当前精度相当于 $100/4.92\approx20.33$ 个独立五日和。计算时仍保留全部 100 行。

<details><summary>推导 · 换一种方法复核 2460，检查原区间的覆盖率</summary>

相邻两个窗口共享四个日增量，协方差为 $4\sigma^2$，相关系数为 $4/5$。起点相距 $k=1,2,3,4$ 天的窗口有 $100-k$ 对，各共享 $5-k$ 天。方差展开中每对出现两次，故 $100\times5+2\sum_{k=1}^{4}(100-k)(5-k)=2460$。

原区间半宽只相当于真实标准误的 $1.96/\sqrt{4.92}\approx0.884$ 倍。查标准正态分布得 $P(-0.884\le Z\le0.884)\approx62.3\%$。重复抽样时，标为 95% 的原区间实际只有约六成能覆盖真实均值。

</details>

### 4.5 真实数据有额外依赖时怎么办？

4.92 只适用于这份周报的假设。若持仓延续，不重叠的窗口也可能相关。若比较两个模型的同日差值，共同冲击又可能在相减后部分抵消。

若样本较长、近似平稳且依赖随时间衰减，可以连续多天为一块，有放回地重抽窗口记录。拼到原长度后重算均值，多次重抽得到的均值标准差就是标准误的估计。比较两个模型时，同日记录要一起抽。块太短会切断依赖，太长则可用块数太少，应并列报告几个预选块长的结果。

## 实战复盘

[对照周报的三句话示范](#solution)，检查自己是否说清了均值、区间下限和下一步。区间包含零时，仍无法排除亏损，也不能断言策略一定亏损。

## 动手实现

这是[周报](#sample)的参考代码。脚本与表下载至同一目录后，在该目录运行 `python3 core04.py` 复现模拟数据，或用 `python3 core04.py daily_pnl.csv` 读取下载的表。在仓库根目录读表则运行 `python3 examples/core04.py projects/audit/daily_pnl.csv`。加 `--window 1` 时方差比应为 1。若在副本中删掉第 104 天、重复一天或把损益改成 `nan`，程序应拒绝读表。

```python
import argparse
import csv
from math import isclose, isfinite, sqrt
from random import Random
from statistics import mean

def read_days(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = csv.reader(f, strict=True)
        if next(rows, None) != ["day", "pnl_bp"]:
            raise ValueError("列名应为 day,pnl_bp")
        days = []
        for i, row in enumerate(rows, 1):
            if len(row) != 2 or row[0] != str(i):
                raise ValueError(f"第 {i} 条记录的列数或日期异常")
            value = float(row[1])
            if not isfinite(value):
                raise ValueError(f"第 {i} 天的损益必须是有限数")
            days.append(value)
    if len(days) != 104:
        raise ValueError("应有 104 天的记录")
    return days

def audit(days, h, sigma=10):
    if not isinstance(h, int) or not 1 <= h <= len(days):
        raise ValueError("检查窗口长度")
    if not isfinite(sigma) or sigma <= 0 or not all(map(isfinite, days)):
        raise ValueError("检查标准差和日损益")
    n = len(days) - h + 1
    totals, counts = [], [0]*len(days)
    for i in range(n):
        totals.append(sum(days[i:i+h]))
        for j in range(i, i+h):
            counts[j] += 1
    assert sum(counts) == n*h
    ss = sum(c*c for c in counts)
    # 用起点相距 k 天的窗口对独立复核。
    assert ss == n*h + 2*sum((n-k)*(h-k) for k in range(1, min(n, h)))
    return totals, sigma*sqrt(h/n), sigma*sqrt(ss)/n

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file", nargs="?", help="可选的周报 CSV 路径")
    parser.add_argument("--window", type=int, default=5)
    args = parser.parse_args()
    rng = Random(42)
    days = (read_days(args.file) if args.file is not None
            else [round(rng.gauss(1, 10), 8) for _ in range(104)])

    toy, _, se = audit([2, -1, 3, 0, -2, 4, 1], 5, 1)
    assert toy == [2, 4, 6] and isclose(se**2, 37/9)
    for h in (1, len(days)):
        _, a, b = audit(days, h)
        assert isclose(a, b)

    totals, naive, fixed = audit(days, args.window)
    m = mean(totals)
    ratio = (fixed/naive)**2
    print(f"{len(totals)} 个窗口，首尾为 {totals[0]:.4f}、{totals[-1]:.4f} bp")
    for label, se in [("假定独立", naive), ("计入重叠", fixed)]:
        print(label, [round(v, 2) for v in (m, se, m-1.96*se, m+1.96*se)])
    print(f"方差比 {ratio:.4f}，等效独立窗口数 {len(totals)/ratio:.2f}")
```

每行方括号内依次为均值、标准误、95% 区间下限和上限，单位都是 bp。

## 变式练习

### 周四缺报怎么办？

若 B 在周四缺报，按共同服务日和缺报回退到 A 两种规则，平均改善各是多少？

**提示** 缺报回退时，周四两种方案用的是同一个模型。

**解答** 共同服务日为 $(1+1-1)/3=1/3$ bp。回退时周四改善为零，四天平均 $1/4$ bp。上线规则决定分母。

### 窗口换成三天

六个独立同方差日增量形成四个滚动三日和。真实均值方差是独立窗口基准的几倍？

**提示** 比较出现次数的平方和与总次数。

**解答** 次数为 $(1,2,3,3,2,1)$，平方和为 28，故方差比为 $28/12=7/3$。

## 面试追问

**如果每天仓位会变，还能这样数吗？**

设第 $i$ 个窗口在第 $j$ 天对同一笔日收益的仓位为 $w_{ij}$，窗口外记零。仓位预先固定、日收益独立同方差时，把公式里的 $c_j$ 换成 $\sum_i w_{ij}$，再平方。比如同日一多一空、仓位等大，这一天的冲击就抵消了。若仓位由先前行情动态决定，须另查实际损益的依赖结构。

> I would pair the models by date and asset, then check dependence across dates. The overlap correction depends on how the positions enter each observation.
