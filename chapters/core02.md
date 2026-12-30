### 2.1 重建一条训练样本，要查哪两个截止时刻？

- **打分时**能看到哪一版财报？它决定输入 $X_t$。
- **训练时**知道交易结果了吗？这决定标签 $y_t$ 能否参加拟合。

用财报预测五日收益，每天 16 时打分。某公司一季报有两版。

| 字段 | 第 1 版 | 第 2 版 |
|---|---|---|
| 归属期末 | 3 月 31 日 | 3 月 31 日 |
| 公开发布 | 4 月 20 日 18:00 | 5 月 10 日 10:00 |
| 系统入库 | 4 月 20 日 18:05 | 5 月 10 日 10:05 |
| 指标 | 7 | 9 |

可用时间取公开与入库的较晚者。统一时区，若同刻的先后未知，只接收严格早于决策的记录。4 月 20 日 16 时缺失，21 日取 7，5 月 10 日取 9。

**5 月重训时，4 月 21 日的输入仍是 7。** 若按归属期接入最新版，切分训练集前就已泄漏。

### 2.2 SQL 查对版本后，为什么还要查行数？

**先写预期结果。** 在三次打分之间加一次 5 月 10 日 10:03 的临时打分。第 2 版已公开，两分钟后才入库。

| 决策编号 | 1 | 2 | 3（临时） | 4 |
|---|---:|---:|---:|---:|
| 可见版本 | 无 | 1 | 1 | 1、2 |
| 应返回的值 | NULL | 7 | 7 | 9 |

按股票、指标和归属期做 `LEFT JOIN`，两个时间条件写进 `ON`。连接后共 $1+1+1+2=5$ 行。假定每版都是完整快照，按**决策编号**分组取版本号最大的一行，剩四行。

- 把时间条件移到 `WHERE`，决策 1 会消失，覆盖率从 3/4 虚高到 3/3。
- 只查公开时间，连接结果增至 6 行。按版本号降序取每组第一行后仍是 4 行，决策 3 却提前读到 9。

同样要恢复当日名单。三只股票等额买入，收益为 +10%、0、−60%（含退市结算），组合收益是 −16.67%。按今天的名单剔除退市股，就会误报 +5%。

### 2.3 第 100 日收盘训练，最晚能用哪天的信号？

第 $t$ 日收盘打分，次日开盘入场，再持有五个开盘到开盘的区间。记开盘价为 $O$，假设期间没有分红、拆股或停牌，开盘价当日收盘前入库。

$$
y_t=\frac{O_{t+6}}{O_{t+1}}-1.
$$

| 信号日 | 入场日 | 离场日 | 第 100 日收盘 |
|---|---:|---:|---|
| 93 | 94 | 99 | 可训练 |
| 94 | 95 | 100 | 可训练 |
| 95 | 96 | 101 | 等待标签 |
| 100 | 101 | 106 | 待预测 |

已知离场价要求 $t+6\le100$，最晚是第 94 日。若改成第 100 日开盘前拟合，第 94 日的离场价还未知，边界退至 93。

若每天有一千只股票、表按日期升序排列，删掉最后五行，末日仍剩 995 条记录。逐行比较标签可用时间与拟合时间，停牌时按约定重算离场日。

### 2.4 怎样让选窗口也遵守时间限制？

用训练均值预测。前 80 个标签都是 +1 bp，之后都是 −1 bp。第 100 日收盘，扩展窗用全部已知标签，预测为 $(80-14)/94\approx0.702$ bp。滚动窗只用最近 20 条，6 正、14 负，预测为 $-0.4$ bp。

短窗适应变化快，均值稳定时长窗通常更准。用已揭晓的验证标签选窗，每段开始时拟合一次。

| 时刻 | 动作 | 最晚能看到的标签 |
|---|---|---|
| 第 100 日收盘 | 拟合两种窗口，记录第 100–114 日的逐日预测 | 信号日 94 |
| 第 120 日收盘 | 用验证误差选窗，重训后预测第 120–129 日 | 信号日 114 |
| 第 135 日收盘 | 评估整个测试段 | 信号日 129 |

第 119 日虽在测试前，标签到第 125 日才完整，不能用于选窗。每天重训则逐日推进截止时间。标准化、补缺和选特征只在训练窗内拟合。

### 2.5 怎样证明测试能抓到泄漏？

历史输入 $(0,2)$ 的均值和总体标准差都是 1。当前值 2 的标准分为 1，按“正分入选”规则入选。故意混入未来值 100，均值变成 34，标准分约为 −0.686，今天反而落选。

把未来值改为 −100。正确实现的历史预测不变，错误实现会翻转。再检查未来那天确实读到新值，防止程序忽略这列也能过关。

**首次使用项目 A。** 在仓库根目录运行 `python3 projects/A.py --dev`。单独下载[选股脚本](#A) 则运行 `python3 A.py --dev`。保留 `results_A_dev` 供第 3、7、8 章使用。比较 `market.csv` 的 D4 在第 64、65 日能否算出 20 日涨幅，再用 `daily_ic.csv` 的 `excluded` 检查名单。

## 实战复盘

> D4 在第 45 日上市。第 64 日虽有 20 个收盘价，算 20 日涨幅却缺第 44 日价格，故 `n=19`、`excluded=D4`。第 65 日已有 20 个区间，`scores` 给 D4 打分 $106.6323/98.6050-1\approx8.14\%$，此时 `n=20`。

项目 A 的 `close_available_day` 按交易日记录，约定当日可用的价格已在打分前入库，所以可用日等于信号日时也能用。财报例子记录到分钟，同刻先后未知时仍须严格早于截止时刻。

## 动手实现

遮住 `WITH` 起的查询，独立写一遍。仅一季、一个指标，时间为同年同区的月日时分。

```python
import sqlite3
from statistics import mean, pstdev

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE decision(id INTEGER PRIMARY KEY, asset TEXT, cutoff TEXT);
CREATE TABLE report(asset TEXT, ver INTEGER NOT NULL, released TEXT, received TEXT, value,
                    PRIMARY KEY(asset, ver));
INSERT INTO decision VALUES
    (1,'A','04201600'),(2,'A','04211600'),
    (3,'A','05101003'),(4,'A','05101600');
INSERT INTO report VALUES
    ('A','1','04201800','04201805',7),
    ('A','2','05101000','05101005',9);
""")
def visible():
    return db.execute("""
        WITH ranked AS (
          SELECT d.id, r.value, ROW_NUMBER() OVER (
            PARTITION BY d.id ORDER BY r.ver DESC
          ) AS rn
          FROM decision d LEFT JOIN report r
          ON d.asset=r.asset AND r.released<d.cutoff
             AND r.received<d.cutoff
        )
        SELECT id, value FROM ranked WHERE rn=1 ORDER BY id
    """).fetchall()

history = [(1, None), (2, 7), (3, 7)]
assert visible() == history + [(4, 9)]
db.execute("UPDATE report SET value=900 WHERE ver=2")
assert visible() == history + [(4, 900)]
print(visible())
# 即使输入的是字符串，版本 10 也应排在版本 2 前面。
db.execute("INSERT INTO report VALUES ('A','10','05101100','05101105',12)")
assert visible() == history + [(4, 12)]
db.close()

# 每日开盘为偶数时点，收盘为下一个奇数。
def mature(cutoff):
    return [t for t in range(1, 136) if 2*(t+6) < cutoff]

assert mature(200)[-1] == 93
train, ready, final = (mature(2*d+1) for d in (100, 120, 135))
assert [train[-1], ready[-1], final[-1]] == [94, 114, 129]
y = {t: 1 if t <= 80 else -1 for t in final}
val = [t for t in ready if t >= 100]
def predict(labels, known, window):
    dates = known if window == "all" else known[-window:]
    return mean(labels[t] for t in dates)

pred = {n: predict(y, train, n) for n in (20, "all")}
loss = {n: mean((p-y[t])**2 for t in val) for n, p in pred.items()}
window = min(loss, key=loss.get)
frozen = predict(y, ready, window)  # 第 120 日重训
test = [t for t in final if 120 <= t <= 129]
assert window == 20 and frozen == -1 and len(test) == 10
assert mean((frozen-y[t])**2 for t in test) == 0
print(pred, loss, frozen)

def z(xs):
    return (2-mean(xs))/pstdev(xs)

a, b = [0, 2, 100], [0, 2, -100]
assert z(a[:2]) == z(b[:2]) == 1
assert z(a) < 0 < z(b)  # 故意引入未来值，确认会翻转
```

改成 900 后只有决策 4 会变。短窗、扩展窗验证误差分别为 0.36、2.90 bp²。第 120 日用信号日 95–114 的标签重训，预测为 −1 bp。此后标签也全是 −1，故测试误差为零。若扩展窗胜出，重训须用全部 114 条。把 94 写死会误删最早 20 条。

## 变式练习

### 数据晚到一天

首发仍在 4 月 20 日 18 时，但到 21 日 18 时才入库。连续开市时，哪天 16 时首次可用？

**提示** 取两个时间戳的较晚者。

**解答** 21 日打分早于入库，22 日才可用。

### 持有期改成三天

次日开盘入场，持有三个区间。第 100 日收盘训练，最晚可用哪天的信号？

**提示** 从入场日向后数。

**解答** $t+4\le100$，最晚为第 96 日。若离场价次日才入库，则退到 95。

## 面试追问

**训练日期更早，股票也不重合，为什么仍可能泄漏？**

甲第 99 日信号的标签到第 105 日才揭晓，第 100 日给乙打分时还用不到。跨股票验证同样要检查时间。

> Even across stocks, I check features at decision time and labels at fit time.
