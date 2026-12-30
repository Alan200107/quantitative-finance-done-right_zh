# Quant 求职实战 · 导图目录

[打开动态导图 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#map)

展开概念可直接看公式、直觉和算例。需要推导、代码或练习时，再点「读原文」。

<details>
<summary><strong>入门与学习路线</strong></summary>

- [环境、空白包与首次运行](https://alan200107.github.io/quantitative-finance-done-right_zh/#setup)
- [数学诊断与免修](https://alan200107.github.io/quantitative-finance-done-right_zh/#diagnosis)
- [按目标岗位调整顺序](https://alan200107.github.io/quantitative-finance-done-right_zh/#roles)
- [第一周快速路线 · 12 小时](https://alan200107.github.io/quantitative-finance-done-right_zh/#fast)
- [四笔机会 · 版本筛选与扣费](https://alan200107.github.io/quantitative-finance-done-right_zh/#quick)
- [首次独立编程模拟 · 40 分钟](https://alan200107.github.io/quantitative-finance-done-right_zh/#screen)
- [随机午读与全部 12 节](https://alan200107.github.io/quantitative-finance-done-right_zh/#lunch)
- [主线学习顺序](https://alan200107.github.io/quantitative-finance-done-right_zh/#first)
- [逐章练法与项目安排](https://alan200107.github.io/quantitative-finance-done-right_zh/#method)
- [全书学习预算 · 主线 79 小时](https://alan200107.github.io/quantitative-finance-done-right_zh/#hours)
- [错题、收藏、笔记与记录备份](https://alan200107.github.io/quantitative-finance-done-right_zh/#review)

</details>

<details>
<summary><strong>数学基础</strong></summary>

- [第 0 章 · 本章导读](https://alan200107.github.io/quantitative-finance-done-right_zh/#ch0)

<details>
<summary><strong>0.1 · 收益率与复利</strong></summary>

<details>
<summary><strong>0.1.1 · 简单收益率、基点与加权平均</strong>　一涨一跌时怎样按本金合并？</summary>

**核心公式**　r<sub>p</sub> = ∑<sub>i</sub> w<sub>i</sub>r<sub>i</sub>

**直观理解**　同一持有期内不调仓。各股期初本金占比 w 乘收益率 r，得到对组合收益率的贡献，相加即得组合收益率。1 bp 是万分之一。

**应用例子**　甲投 70 元涨 10%，乙投 30 元跌 10%。同期按本金加权，0.7×10%−0.3×10%＝4%，即 400 bp。

[读原文 · 0.1.1 · 简单收益率、基点与加权平均 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.1.1)

</details>

<details>
<summary><strong>0.1.2 · 复利、对数收益与等比数列</strong>　先涨再跌同一比例，能否回本？</summary>

**核心公式**　V<sub>T</sub> / V<sub>0</sub> = ∏<sub>t = 1</sub><sup>T</sup> (1+r<sub>t</sub>)

**直观理解**　无外部出入金时，每期收益率 r 都作用在上期末净值 V 上，故 T 期增长倍数要连乘。各倍数为正时，对数收益可相加。

**应用例子**　100 元先涨 10% 再跌 10%，余额是 100×1.1×0.9＝99 元。第二天跌掉的是 11 元。

[读原文 · 0.1.2 · 复利、对数收益与等比数列 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.1.2)

</details>

</details>

<details>
<summary><strong>0.2 · 概率与条件期望</strong></summary>

<details>
<summary><strong>0.2.1 · 独立性、条件概率与贝叶斯公式</strong>　异常会报警，报警就一定异常吗？</summary>

**核心公式**　P(A∣B) = (P(B∣A)P(A)) / (P(B))

**直观理解**　异常 A、报警 B 都有正概率时，用两者同时发生的概率除以报警概率，得到报警后的异常率。若独立，它等于原异常率。

**应用例子**　1000 笔中有 10 笔异常，报出 9 笔，另误报 11 笔。检出率为 90%，报警后真异常率为 90%×1%÷2%＝45%。

[读原文 · 0.2.1 · 独立性、条件概率与贝叶斯公式 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.2.1)

</details>

<details>
<summary><strong>0.2.2 · 随机变量、分布与条件期望</strong>　拥堵时怎样重算平均成交费？</summary>

**核心公式**　E[X∣A] = ∑<sub>x</sub> xP(X = x∣A)

**直观理解**　费用 X 只有几种可能值。下单前已知市场状态 A，就按该状态下各种费用 x 的条件概率加权。须有 P(A)＞0。

**应用例子**　拥堵时立即成交率 30%，立即收 1 元，延迟收 4 元。平均费用 0.3×1＋0.7×4＝3.1 元，高于另一渠道的固定 2 元。

[读原文 · 0.2.2 · 随机变量、分布与条件期望 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.2.2)

</details>

</details>

<details>
<summary><strong>0.3 · 波动与估计误差</strong></summary>

<details>
<summary><strong>0.3.1 · 方差、协方差与相关系数</strong>　两个信号等权，相关性怎样影响风险？</summary>

**核心公式**　σ<sub>p</sub><sup>2</sup> = (σ<sup>2</sup>(1+ρ)) / 2

**直观理解**　两信号各占一半且波动率同为 σ＞0 时，协方差为 ρσ²。两者相加后再减半，方差就要除以四，相关系数 ρ 越大越难分散。

**应用例子**　两个信号的标准差均为 2 bp，相关系数为 0.5。组合方差为 4×1.5÷2＝3 bp²，标准差约 1.73 bp。

[读原文 · 0.3.1 · 方差、协方差与相关系数 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.3.1)

</details>

<details>
<summary><strong>0.3.2 · 样本均值、标准误与置信区间</strong>　单日波动与均值误差差在哪？</summary>

**核心公式**　SE(X̅) = σ / √(n)

**直观理解**　日损益 X 独立同分布且方差有限时，σ 衡量单日波动，标准误衡量换一批 n 天数据后均值的波动。

**应用例子**　100 天独立正态损益，已知日标准差 10 bp。标准误为 1 bp。均值 1.5 bp，95% 区间为 1.5±1.96，即 [−0.46, 3.46] bp。

[读原文 · 0.3.2 · 样本均值、标准误与置信区间 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.3.2)

</details>

</details>

<details>
<summary><strong>0.4 · 线性代数与投影</strong></summary>

<details>
<summary><strong>0.4.1 · 矩阵、内积与正交投影</strong>　最小二乘的残差与谁正交？</summary>

**核心公式**　X<sup>⊤</sup>(y−Xβ̂) = 0

**直观理解**　普通最小二乘将目标 y 投影到特征矩阵 X 的列空间。拟合系数 β̂ 让残差与每列正交，否则沿该列移动还能减小平方误差。

**应用例子**　用同一个常数预测三天收益 1、2、6 bp，X 只有一列 1。残差和须为零，故常数取 (1＋2＋6)÷3＝3 bp。

[读原文 · 0.4.1 · 矩阵、内积与正交投影 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.4.1)

</details>

<details>
<summary><strong>0.4.2 · 秩、特征值与二次型</strong>　复制一列收益，哪一方向波动为零？</summary>

**核心公式**　Var(r<sub>p</sub>) = w<sup>⊤</sup>Σw

**直观理解**　固定权重 w 时，组合收益是各资产收益的线性组合。若协方差矩阵 Σ 乘非零 w 得零向量，w 对应零特征值，组合方差为零。

**应用例子**　把方差为 1 的收益复制成两列，Σ 四项全为 1，秩为 1。乘以 (1, −1) 得 (0, 0)，一多一空正好抵消波动。

[读原文 · 0.4.2 · 秩、特征值与二次型 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.4.2)

</details>

</details>

<details>
<summary><strong>0.5 · 微积分与约束优化</strong></summary>

<details>
<summary><strong>0.5.1 · 导数、积分与边际成本</strong>　多买一股要多付多少？</summary>

**核心公式**　C(b)−C(a) = ∫<sub>a</sub><sup>b</sup>C<sup>′</sup>(q) dq

**直观理解**　把成本 C 视为下单量 q 的连续可微函数。斜率是当下的边际成本，整段增量还要从 a 股到 b 股累加沿途斜率。

**应用例子**　成本 C(q)＝0.01q＋0.0001q² 元。买到 100 股时斜率为 0.03 元每股。再买一股斜率还在增加，实际多付 0.0301 元。

[读原文 · 0.5.1 · 导数、积分与边际成本 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.5.1)

</details>

<details>
<summary><strong>0.5.2 · 梯度、凸性与约束最优化</strong>　拆单有上限时怎样找边界解？</summary>

**核心公式**　q<sup>∗</sup> = argmin<sub>0 ≤ q ≤ u</sub> C(q)

**直观理解**　把首批数量 q 视作连续量，上限为 u。成本 C 可微且严格凸时，区间内导数为零处最优。若在区间内一直递减，就取上限。

**应用例子**　分两批买 10 手，成本 q²＋(10−q)² 元，在 q＝5 最低。若首批最多 3 手，可行区间内成本递减，取 3 手，花 3²＋7²＝58 元。

[读原文 · 0.5.2 · 梯度、凸性与约束最优化 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.5.2)

</details>

</details>

<details>
<summary><strong>经典课后题</strong></summary>

- [课后题总览](https://alan200107.github.io/quantitative-finance-done-right_zh/#drill0)
- [1 · 复利与回本涨幅](https://alan200107.github.io/quantitative-finance-done-right_zh/#math1)
- [2 · 抛硬币的二项分布与条件概率](https://alan200107.github.io/quantitative-finance-done-right_zh/#math2)
- [3 · 用贝叶斯公式判断抽到的盒子](https://alan200107.github.io/quantitative-finance-done-right_zh/#math3)
- [4 · 两个独立均匀变量的最大值](https://alan200107.github.io/quantitative-finance-done-right_zh/#math4)
- [5 · 几何分布与首次正面的等待时间](https://alan200107.github.io/quantitative-finance-done-right_zh/#math5)
- [6 · 零相关能否推出独立](https://alan200107.github.io/quantitative-finance-done-right_zh/#math6)
- [7 · 复制样本对标准误的影响](https://alan200107.github.io/quantitative-finance-done-right_zh/#math7)
- [8 · 平方损失为何选均值](https://alan200107.github.io/quantitative-finance-done-right_zh/#math8)
- [9 · 重复特征与最小范数解](https://alan200107.github.io/quantitative-finance-done-right_zh/#math9)
- [10 · 有仓位上限的最小方差组合](https://alan200107.github.io/quantitative-finance-done-right_zh/#math10)

</details>

</details>

<details>
<summary><strong>量化研究</strong></summary>

<details>
<summary><strong>01–03 · 交易决策、数据时点与选股</strong></summary>

<details>
<summary><strong>01 · 条件期望、交易决策与费用</strong></summary>

- [岗位任务 · 胜率 60%，应该每次都交易吗？](https://alan200107.github.io/quantitative-finance-done-right_zh/#chR1)
- [章前诊断 · 3 题](https://alan200107.github.io/quantitative-finance-done-right_zh/#quizR1)

<details>
<summary><strong>1.1 · 实际持有期与往返费用</strong>　次日开盘才买，隔夜跳涨算谁的？</summary>

**核心公式**　r<sub>net</sub> = 10<sup>4</sup>(P<sub>1</sub> / P<sub>0</sub>−1)−c

**直观理解**　做多且无分红、拆股时，用实际买价 P₀ 和卖价 P₁ 求收益，乘一万换成基点，再扣按买入本金计的往返费用 c（bp）。

**应用例子**　收盘发信号时报 100 元，次日 101 元买入，101.0404 元卖出。只赚持有期的 4 bp，扣 1 bp，10 万元净赚 30 元。

[读原文 · 1.1 · 实际持有期与往返费用 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s1.1)

</details>

<details>
<summary><strong>1.2 · 净损益期望与盈亏平衡胜率</strong>　胜率六成，为什么仍会亏损？</summary>

**核心公式**　p<sub>∗</sub> = (ℓ+c) / (g+ℓ)

**直观理解**　赢时毛赚 g，输时毛亏 ℓ，费用 c。三者固定且 g＋ℓ＞0 时，令期望净额 pg−(1−p)ℓ−c 为零求胜率。若 c＞g 则无法打平。

**应用例子**　毛赚 4 或毛亏 5 bp，每笔付 1 bp。打平胜率为 (5＋1)÷(4＋5)＝2/3。胜率 60% 时，净期望 0.6×3−0.4×6＝−0.6 bp。

[读原文 · 1.2 · 净损益期望与盈亏平衡胜率 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s1.2)

</details>

<details>
<summary><strong>1.3 · 条件均值与条件中位数</strong>　平方损失换成绝对损失会怎样？</summary>

**核心公式**　m<sub>2</sub> = E[Y∣X], m<sub>1</sub> = Q<sub>0.5</sub>(Y∣X)

**直观理解**　按下单前已知的 X 分组预测毛收益 Y。组内二阶矩有限时，平方损失由均值 m₂ 最小化，绝对损失可选中位数 m₁。

**应用例子**　A 组 40 笔赚 4 bp，10 笔亏 5 bp。平方损失下报均值 (40×4−10×5)÷50＝2.2 bp。过半都赚 4 bp，中位数就是 4 bp。

[读原文 · 1.3 · 条件均值与条件中位数 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s1.3)

</details>

<details>
<summary><strong>1.4 · 空仓基准、参与率与净收益</strong>　按每笔成交还是每次机会算？</summary>

**核心公式**　r̅<sub>all</sub> = (1 / N) ∑<sub>i = 1</sub><sup>N</sup> a<sub>i</sub>(Y<sub>i</sub>−c)

**直观理解**　每次从空仓开始。固定本金做多时 a＝1，净额为毛损益 Y 减费用 c。跳过时 a＝0，净额也为零，仍计入机会总数 N。

**应用例子**　100 次机会只做 50 笔，每笔平均净赚 1.2 bp。换算到每次机会是 50%×1.2＝0.6 bp，全空仓则为零。

[读原文 · 1.4 · 空仓基准、参与率与净收益 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s1.4)

</details>

<details>
<summary><strong>1.5 · 组别未知时的全期望公式</strong>　属于 A 组的概率和交易胜率有何不同？</summary>

**核心公式**　E[Y∣q] = qμ<sub>A</sub>+(1−q)μ<sub>B</sub>

**直观理解**　令 q 为根据下单前信息判断的 A 组条件概率。若给定组别后这些信息不再改变毛收益 Y 的均值 μ，便可按组别概率加权。q 与胜率要分开。

**应用例子**　A、B 毛均值为 2.2 和 −1.4 bp。若 q＝75%，预期为 0.75×2.2−0.25×1.4＝1.3 bp，扣 1 bp 剩 0.3 bp。

[读原文 · 1.5 · 组别未知时的全期望公式 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s1.5)

</details>

<details>
<summary><strong>练习与交付</strong></summary>

- [实验 · 胜率与净损益](https://alan200107.github.io/quantitative-finance-done-right_zh/#labR1)
- [代码 · 按组比较下单规则](https://alan200107.github.io/quantitative-finance-done-right_zh/#codeR1)
- [变式 · 组别占比与中位数决策](https://alan200107.github.io/quantitative-finance-done-right_zh/#drillR1)
- [交付 · 按每次机会净额选动作](https://alan200107.github.io/quantitative-finance-done-right_zh/#workR1)
- [面试 · 只看命中率能否决定交易？](https://alan200107.github.io/quantitative-finance-done-right_zh/#mockR1)

</details>

</details>

<details>
<summary><strong>02 · 数据时点、标签与防泄漏</strong></summary>

- [岗位任务 · 把未来信息挡在训练集外](https://alan200107.github.io/quantitative-finance-done-right_zh/#chR2)
- [章前诊断 · 3 题](https://alan200107.github.io/quantitative-finance-done-right_zh/#quizR2)

<details>
<summary><strong>2.1 · 特征可见时点与标签成熟时点</strong>　财报已公开，尚未入库，能用吗？</summary>

**核心公式**　max(t<sub>pub</sub>,t<sub>in</sub>) &lt; t<sub>score</sub>

**直观理解**　同一时区内，公开和入库的较晚时刻必须早于打分，同刻先后不明就不用。训练另查标签是否已知，不能用修订值回填历史。

**应用例子**　旧版值 7。新版 9 在 10:00 公开，10:05 入库。10:03 打分仍用 7，10:06 可用 9。以后重训也须保留 10:03 的输入 7。

[读原文 · 2.1 · 特征可见时点与标签成熟时点 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s2.1)

</details>

<details>
<summary><strong>2.2 · SQL 左连接与版本去重</strong>　按今天的名单回测，会有幸存者偏差吗？</summary>

**核心公式**　v<sub>i</sub><sup>∗</sup> = max{v:t<sub>v</sub> &lt; t<sub>i</sub>}

**直观理解**　用当日名单左连接同一股票、指标和报告期的完整快照。版本 v 在公开和入库都完成时才可用，记为 tᵥ。取决策时刻 tᵢ 前的最高版本，缺报仍留行。

**应用例子**　四次决策可见版本为 ∅、{1}、{1}、{1, 2}。缺报保留一行，末次选第 2 版，左连接的 5 行还原为 4 行，覆盖率为 3/4。

[读原文 · 2.2 · SQL 左连接与版本去重 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s2.2)

</details>

<details>
<summary><strong>2.3 · 持有期与标签可用日</strong>　次日入场，持有五天，何时能训练？</summary>

**核心公式**　y<sub>t</sub> = O<sub>t+6</sub> / O<sub>t+1</sub>−1

**直观理解**　无分红、拆股或停牌时，第 t 日收盘打分，次日开盘入场，持有五个开盘到开盘的区间。离场开盘价 O 入库后标签才成熟。

**应用例子**　第 94 日信号按第 95 日开盘 100 元买入，第 100 日开盘 102 元卖出，标签为 2%。若当日收盘前入库，收盘重训即可用。

[读原文 · 2.3 · 持有期与标签可用日 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s2.3)

</details>

<details>
<summary><strong>2.4 · 扩展窗与滚动窗验证</strong>　验证期选窗后，何时能用新标签重训？</summary>

**核心公式**　ŷ<sub>k</sub> = (1 / k) ∑<sub>j = m−k+1</sub><sup>m</sup> y<sub>j</sub>

**直观理解**　按时间排好 m 个已成熟标签 y。用历史均值预测时，扩展窗取 k＝m，滚动窗取最近 k 个。选窗和重训都只用当时已知的结果。

**应用例子**　前 80 笔各赚 1 bp，后 14 笔各亏 1 bp。全窗 (80−14)÷94≈0.70 bp，近 20 笔 (6−14)÷20＝−0.4 bp。

[读原文 · 2.4 · 扩展窗与滚动窗验证 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s2.4)

</details>

<details>
<summary><strong>2.5 · 标准化泄漏与未来扰动测试</strong>　改动未来值，历史预测应否变化？</summary>

**核心公式**　z<sub>t</sub> = (x<sub>t</sub>−μ<sub>train</sub>) / σ<sub>train</sub>

**直观理解**　用训练窗均值 μ 和标准差 σ＞0 将特征 x 换成以标准差为单位的偏离量。只改打分时刻之后的数据，不应改变当时的标准分或预测。

**应用例子**　训练值为 0、2，均值 1，总体标准差 1。当前值 2 的标准分是 1。若混入未来值 100，均值变成 34，标准分反而变负。

[读原文 · 2.5 · 标准化泄漏与未来扰动测试 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s2.5)

</details>

<details>
<summary><strong>练习与交付</strong></summary>

- [实验 · 持有期与训练截止日](https://alan200107.github.io/quantitative-finance-done-right_zh/#labR2)
- [代码 · 还原版本与训练样本](https://alan200107.github.io/quantitative-finance-done-right_zh/#codeR2)
- [变式 · 数据晚到与持有期缩短](https://alan200107.github.io/quantitative-finance-done-right_zh/#drillR2)
- [交付 · 核对 D4 首次打分日](https://alan200107.github.io/quantitative-finance-done-right_zh/#workR2)
- [面试 · 为什么训练日期早于测试日期仍会泄漏？](https://alan200107.github.io/quantitative-finance-done-right_zh/#mockR2)

</details>

</details>

<details>
<summary><strong>03 · 截面选股、秩相关与行业中性</strong></summary>

- [岗位任务 · 选到了强股票，还是强行业？](https://alan200107.github.io/quantitative-finance-done-right_zh/#chR3)
- [章前诊断 · 3 题](https://alan200107.github.io/quantitative-finance-done-right_zh/#quizR3)

<details>
<summary><strong>3.1 · Rank IC（Spearman 秩相关）</strong>　遇到并列或全同分，怎样算秩相关？</summary>

**核心公式**　IC<sub>rank</sub> = Corr(R<sub>x</sub>,R<sub>y</sub>)

**直观理解**　同一天按股票配对得分 x 与收益 y，把两列各自转成秩 R，再算皮尔逊相关。并列取平均秩，任一列全同分时相关无定义。

**应用例子**　三股得分 1、2、2，收益 2、4、4 bp。两列名次都是 (1, 2.5, 2.5)，Rank IC 为 1。若得分全改成 2，记为缺失。

[读原文 · 3.1 · Rank IC（Spearman 秩相关） ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s3.1)

</details>

<details>
<summary><strong>3.2 · 带截距的最小二乘回归（OLS）</strong>　得分多一分，收益多多少 bp？</summary>

**核心公式**　b̂ = (Cov(x,y)) / (Var(x))

**直观理解**　带截距的一元等权最小二乘回归中，得分 x 每高一分，拟合收益 y 相差 b̂。得分须有变动，协方差和方差用相同分母。

**应用例子**　得分 3、1、−1、−3，收益 1、3、−3、−1 bp。两列均值为零，乘积和 12 除以得分平方和 20，斜率为 0.6 bp/分。

[读原文 · 3.2 · 带截距的最小二乘回归（OLS） ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s3.2)

</details>

<details>
<summary><strong>3.3 · 行业固定效应与组内去均值</strong>　全市场斜率为正，行业内为何能为负？</summary>

**核心公式**　y<sub>i</sub>−y̅<sub>g</sub> = b̂(x<sub>i</sub>−x̅<sub>g</sub>)+ê<sub>i</sub>

**直观理解**　各行业 g 分设截距。得分 x 和收益 y 都减去各自行业均值，再拟合共同斜率 b̂，残差记作 ê。若每个行业内部都同分，斜率无定义。

**应用例子**　两行业得分 (3,1)、(−1,−3)，收益 (1,3)、(−3,−1) bp。全市场斜率 0.6，同行内得分高 2 分都少赚 2 bp，斜率 −1。

[读原文 · 3.3 · 行业固定效应与组内去均值 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s3.3)

</details>

<details>
<summary><strong>3.4 · 全市场与行业内多空组合</strong>　按得分选股，怎么对齐两组敞口？</summary>

**核心公式**　r<sub>p</sub> = ∑<sub>i</sub> w<sub>i</sub>y<sub>i</sub>

**直观理解**　高分做多，低分做空。带正负号的期初权重 w 乘同期收益 y 再求和。比较时对齐多空金额和持股数，行业中性另要求各行业净额为零。

**应用例子**　按得分降序，前两股同业，后两股属另一行业，收益为 1、3、−3、−1 bp。权重各 ±0.5，多前二空后二赚 4 bp，行业内各多一空一亏 2 bp。

[读原文 · 3.4 · 全市场与行业内多空组合 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s3.4)

</details>

<details>
<summary><strong>3.5 · 逐日截面排名与跨日汇总</strong>　把不同日期混排会改变结论吗？</summary>

**核心公式**　IC̅ = (1 / T) ∑<sub>t = 1</sub><sup>T</sup> IC<sub>t</sub>

**直观理解**　按日选股就应先算每天的 Rank IC，再把 T 个有效日的相关系数等权平均。跨日混排会把不同日期的整体变化也算进选股能力。

**应用例子**　两天得分为 (1, 2)、(3, 4)，收益为 (2, 1)、(4, 3) bp。每天都排反，日均 IC 为 −1。因次日两列整体抬升，混排却得 0.6。

[读原文 · 3.5 · 逐日截面排名与跨日汇总 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s3.5)

</details>

<details>
<summary><strong>练习与交付</strong></summary>

- [实验 · 行业变化与斜率符号](https://alan200107.github.io/quantitative-finance-done-right_zh/#labR3)
- [代码 · 排名、回归与多空组合](https://alan200107.github.io/quantitative-finance-done-right_zh/#codeR3)
- [变式 · 行业收益与回归权重](https://alan200107.github.io/quantitative-finance-done-right_zh/#drillR3)
- [交付 · 项目 A 的两种 Rank IC](https://alan200107.github.io/quantitative-finance-done-right_zh/#workR3)
- [面试 · 如果允许主动配置行业，中性化会删掉什么？](https://alan200107.github.io/quantitative-finance-done-right_zh/#mockR3)

</details>

</details>

</details>

<details>
<summary><strong>04–05 · 抽样误差与多重检验</strong></summary>

<details>
<summary><strong>04 · 配对比较与重叠样本推断</strong></summary>

- [岗位任务 · 模型领先多少，证据有多强？](https://alan200107.github.io/quantitative-finance-done-right_zh/#chR4)
- [章前诊断 · 3 题](https://alan200107.github.io/quantitative-finance-done-right_zh/#quizR4)

<details>
<summary><strong>4.1 · 同日配对与差值方差</strong>　比较误差时，协方差起什么作用？</summary>

**核心公式**　s<sub>D</sub><sup>2</sup> = s<sub>A</sub><sup>2</sup>+s<sub>B</sub><sup>2</sup>−2s<sub>AB</sub>

**直观理解**　两模型绝对误差 A、B 按资产、时点和标签区间配对，取差 D＝A−B。两列样本方差不变时，协方差越大，差值方差越小。

**应用例子**　四日 A 为 2、4、6、8 bp，B 为 1、3、7、5 bp。样本方差均为 20/3，协方差 16/3，差值方差为 (40−32)÷3＝8/3 bp²。

[读原文 · 4.1 · 同日配对与差值方差 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s4.1)

</details>

<details>
<summary><strong>4.2 · 小样本均值的 t 置信区间</strong>　假设四天的差值独立、同分布且正态</summary>

**核心公式**　D̅ ± t<sub>0.975,n−1</sub>s<sub>D</sub> / √(n)

**直观理解**　配对差值 D 独立同分布且正态，总体方差未知。用 n 天样本标准差 s 估算均值的标准误，再用自由度 n−1 的 t 分位数构造双侧 95% 区间。

**应用例子**　差值 1、1、−1、3 bp，均值 1，标准误 √(8/3)÷2≈0.8165。区间 1±3.182×0.8165 约为 [−1.60, 3.60] bp。

[读原文 · 4.2 · 小样本均值的 t 置信区间 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s4.2)

</details>

<details>
<summary><strong>4.3 · 重叠窗口与重复计权</strong>　七天滚出三个五日和，哪天权重最大？</summary>

**核心公式**　Y̅ = (1 / m) ∑<sub>j</sub> c<sub>j</sub>r<sub>j</sub>

**直观理解**　固定本金下，m 个窗口的损益和取平均。第 j 天损益 r 出现在 c 个窗口中，对均值的权重就是 c 除以 m。

**应用例子**　用四天数据滚出两个三日和。第 2 天多赚 1 bp，两个窗口都受影响，均值也多 1 bp。第 1 天多赚 1 bp，均值只多 0.5 bp。

[读原文 · 4.3 · 重叠窗口与重复计权 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s4.3)

</details>

- [周报任务 · 复核五日损益区间](https://alan200107.github.io/quantitative-finance-done-right_zh/#sample)

<details>
<summary><strong>4.4 · 标准误修正与有效样本量</strong>　日损益独立，重叠窗口也独立吗？</summary>

**核心公式**　n<sub>eff</sub> = (m<sup>2</sup>h) / (∑<sub>j</sub> c<sub>j</sub><sup>2</sup>)

**直观理解**　m 个窗口各累加 h 天损益。若每日损益独立、方差相同且非零，某天出现 c 次，方差贡献就乘 c²。按均值方差相等折算独立窗口数。

**应用例子**　四天滚出两个三日和，每天出现 1、2、2、1 次。平方和为 10，等效独立窗口数为 2²×3÷10＝1.2。

[读原文 · 4.4 · 标准误修正与有效样本量 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s4.4)

</details>

<details>
<summary><strong>4.5 · 分块自助法（Block Bootstrap）</strong>　如何保留配对关系和短期依赖？</summary>

**核心公式**　SÊ = sd(D̅<sub>1</sub><sup>∗</sup>,…,D̅<sub>B</sub><sup>∗</sup>)

**直观理解**　配对差值 D 近似平稳且依赖随间隔衰减时，有放回抽连续日期块保留短期依赖。每次拼至原长度，用 B 次重抽均值的样本标准差估计标准误。

**应用例子**　四天差值为 0、0、2、2 bp。把前两天和后两天各作一块。三次抽到前前、前后、后后，均值为 0、1、2 bp，样本标准差为 1 bp。仅作演示。

[读原文 · 4.5 · 分块自助法（Block Bootstrap） ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s4.5)

</details>

<details>
<summary><strong>练习与交付</strong></summary>

- [实验 · 窗口重叠与标准误](https://alan200107.github.io/quantitative-finance-done-right_zh/#labR4)
- [代码 · 按日重算区间](https://alan200107.github.io/quantitative-finance-done-right_zh/#codeR4)
- [变式 · 缺失报告与三日窗口](https://alan200107.github.io/quantitative-finance-done-right_zh/#drillR4)
- [交付 · 用三句话写周报结论](https://alan200107.github.io/quantitative-finance-done-right_zh/#workR4)
- [面试 · 100 个滚动窗口为什么可能只相当于约 20 个独立窗口？](https://alan200107.github.io/quantitative-finance-done-right_zh/#mockR4)

</details>

</details>

<details>
<summary><strong>05 · 多重检验与择优偏差</strong></summary>

- [岗位任务 · 冠军策略赢了多少次尝试？](https://alan200107.github.io/quantitative-finance-done-right_zh/#chR5)
- [章前诊断 · 3 题](https://alan200107.github.io/quantitative-finance-done-right_zh/#quizR5)

<details>
<summary><strong>5.1 · 整体误报率（FWER）与最小 p 值</strong>　百次尝试，误报概率与期望条数有何不同？</summary>

**核心公式**　P(p<sub>min</sub> ≤ u) = 1−(1−u)<sup>m</sup>

**直观理解**　m 次检验的零假设都成立，p 值独立且在 0 到 1 间均匀分布。至少一次误报即最小 p 值不超过 u，用 1 减去全部大于 u 的概率。

**应用例子**　100 条无效策略各按 5% 检验，平均误报 100×0.05＝5 条。若检验独立，至少一次误报的概率为 1−0.95¹⁰⁰≈99.41%。

[读原文 · 5.1 · 整体误报率（FWER）与最小 p 值 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s5.1)

</details>

<details>
<summary><strong>5.2 · 候选计数与试验登记</strong>　窗口、清洗、阈值到底试过几种？</summary>

**核心公式**　m = n<sub>1</sub>n<sub>2</sub>n<sub>3</sub>

**直观理解**　窗口、清洗方法和入选阈值分别有 n₁、n₂、n₃ 种。若每个组合都可能被选中，候选数 m 就是三者的乘积。

**应用例子**　5 个窗口各试 4 种清洗、5 档阈值，共 5×4×5＝100 个候选。失败也登记，原样重跑沿用原编号。

[读原文 · 5.2 · 候选计数与试验登记 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s5.2)

</details>

<details>
<summary><strong>5.3 · 并集上界与 Bonferroni 校正</strong>　候选相关时怎样控制整体误报？</summary>

**核心公式**　u = α/m

**直观理解**　把整体误报上限 α 平分给事先确定的 m 个检验。若在成立的零假设下误报率不超过门槛 u，至少一次误报的概率至多为 m×u，无需独立。

**应用例子**　100 个相关检验共用 5% 的预算，单项门槛为 0.05÷100＝0.0005。最小 p 值若为 0.0008，仍无一过线。

[读原文 · 5.3 · 并集上界与 Bonferroni 校正 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s5.3)

</details>

<details>
<summary><strong>5.4 · 相关策略的最大值模拟</strong>　共同冲击怎样改变择优偏差？</summary>

**核心公式**　Z<sub>j</sub> = √(ρ) U+√(1−ρ) E<sub>j</sub>

**直观理解**　公共冲击 U、各自冲击 Eⱼ 相互独立且服从标准正态，分布函数为 Φ。无信号时得分两两相关系数 0≤ρ≤1。每轮重选最高分。

**应用例子**　100 条策略按预定方向取最高分。ρ＝0 时概率相乘，解 Φ(z)¹⁰⁰＝0.95 得 95% 分位约 3.28。ρ＝1 时全相同，分位约 1.645。

[读原文 · 5.4 · 相关策略的最大值模拟 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s5.4)

</details>

<details>
<summary><strong>5.5 · 冻结基准与留出检验</strong>　扣费后怎样的结果会推翻策略？</summary>

**核心公式**　d<sub>t</sub> = r<sub>t</sub>−c<sub>t</sub>−b<sub>t</sub>

**直观理解**　先锁定基准和通过标准。把每期策略毛收益 r 扣去费用 c，再减同期基准净收益 b，才是要检验的净差 d。

**应用例子**　无息现金收益为零。四天毛收益 3、−1、2、0 bp，费用 1、1、2、1 bp。净差合计 −1 bp，日均 −0.25 bp，这四天跑输现金。

[读原文 · 5.5 · 冻结基准与留出检验 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s5.5)

</details>

<details>
<summary><strong>练习与交付</strong></summary>

- [实验 · 多次独立试验的误报率](https://alan200107.github.io/quantitative-finance-done-right_zh/#labR5)
- [代码 · 模拟相关候选的最高分](https://alan200107.github.io/quantitative-finance-done-right_zh/#codeR5)
- [变式 · 反向尝试与盲测失败](https://alan200107.github.io/quantitative-finance-done-right_zh/#drillR5)
- [交付 · 预先锁定项目 A 的判据](https://alan200107.github.io/quantitative-finance-done-right_zh/#workR5)
- [面试 · 为什么取最高分会引入偏差？](https://alan200107.github.io/quantitative-finance-done-right_zh/#mockR5)

</details>

</details>

</details>

<details>
<summary><strong>06–08 · 时序预测、组合与净值</strong></summary>

<details>
<summary><strong>06 · 价差预测与波动率模型</strong></summary>

- [岗位任务 · 预测价差方向，还是预测风险？](https://alan200107.github.io/quantitative-finance-done-right_zh/#chR6)
- [章前诊断 · 3 题](https://alan200107.github.io/quantitative-finance-done-right_zh/#quizR6)

<details>
<summary><strong>6.1 · 价差、对冲比例与协整直觉</strong>　两条上涨的价格能形成平稳价差吗？</summary>

**核心公式**　S<sub>t</sub> = A<sub>t</sub>−a−bB<sub>t</sub>

**直观理解**　若两股价格不平稳但一阶差分平稳，固定截距 a 和比例 b 后价差 S 平稳，才有该协整关系。一次回落不能证明平稳。

**应用例子**　A、B 报 161、100 元，S＝161−3−1.5×100＝8 元。空 1 股 A、多 1.5 股 B，持仓不变。若价差降至 5 元，毛赚 3 元。

[读原文 · 6.1 · 价差、对冲比例与协整直觉 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s6.1)

</details>

<details>
<summary><strong>6.2 · AR(1) 均值回复与多步预测</strong>　晚一期入场，预期毛利能否覆盖费用？</summary>

**核心公式**　E<sub>t</sub>[S<sub>t+h</sub>] = ϕ<sup>h</sup>S<sub>t</sub>

**直观理解**　无截距 AR(1) 的每期冲击条件均值为零，预测 h 期就把当前价差 S 连乘 h 次系数 φ。若 φ 的绝对值小于 1，预测趋零。

**应用例子**　价差 8 元，φ＝0.75，两期收盘预测 6、4.5 元。约定下期收盘做空，再下期收盘平仓。往返费 2 元，预期净额 6−4.5−2＝−0.5 元。

[读原文 · 6.2 · AR(1) 均值回复与多步预测 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s6.2)

</details>

<details>
<summary><strong>6.3 · 两状态冲击与条件方差</strong>　冲击方向随机，为什么会有波动聚集？</summary>

**核心公式**　h<sub>t+1</sub> = E<sub>t</sub>[ϵ<sub>t+1</sub><sup>2</sup>]

**直观理解**　给定今天的信息，明日冲击 ε 的符号等概率且与幅度独立，故条件均值为零，条件方差 h 就是冲击平方的条件均值。

**应用例子**　今天冲击幅度为 4，明天以 90% 的概率仍为 4，否则为 1。正负冲击平方相同，所以明日条件方差为 0.9×4²＋0.1×1²＝14.5。

[读原文 · 6.3 · 两状态冲击与条件方差 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s6.3)

</details>

<details>
<summary><strong>6.4 · GARCH(1,1) 型方差递推</strong>　固定参数下，冲击何时影响仓位？</summary>

**核心公式**　h<sub>t+1</sub> = ω+αϵ<sub>t</sub><sup>2</sup>+βh<sub>t</sub>

**直观理解**　用冲击 ε 的平方和已有方差预报 h 更新次日风险。取 ω＞0、α 和 β 非负。若还要长期方差回到有限均值，通常取 α＋β＜1。

**应用例子**　今日方差预报 2，收盘才看到冲击 −4。给定 ω＝0.2、α＝0.1、β＝0.8，明日方差为 0.2＋0.1×16＋0.8×2＝3.4。

[读原文 · 6.4 · GARCH(1,1) 型方差递推 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s6.4)

</details>

<details>
<summary><strong>6.5 · 均值与方差预测的样本外评分</strong>　比较方差预测为何要共用残差？</summary>

**核心公式**　L<sub>t</sub> = (h<sub>t</sub>−ϵ<sub>t</sub><sup>2</sup>)<sup>2</sup>

**直观理解**　若条件均值预测正确，残差 ε 平方的条件期望就是方差。用同日同一残差给事前方差预测 h 打分。比较期望平方损失还需残差四阶矩有限。

**应用例子**　前三期残差平方都为 1，滚动预报为 1。本期残差 −4，损失 (1−16)²＝225。若偷看结果，预报成了 (1＋1＋16)÷3＝6，损失虚降至 100。

[读原文 · 6.5 · 均值与方差预测的样本外评分 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s6.5)

</details>

<details>
<summary><strong>练习与交付</strong></summary>

- [实验 · 冲击与方差更新](https://alan200107.github.io/quantitative-finance-done-right_zh/#labR6)
- [代码 · 逐期比较预测损失](https://alan200107.github.io/quantitative-finance-done-right_zh/#codeR6)
- [变式 · 半衰期与独立冲击幅度](https://alan200107.github.io/quantitative-finance-done-right_zh/#drillR6)
- [交付 · 按损失选择预测方法](https://alan200107.github.io/quantitative-finance-done-right_zh/#workR6)
- [面试 · 方向近乎随机，为什么波动仍能预测？](https://alan200107.github.io/quantitative-finance-done-right_zh/#mockR6)

</details>

</details>

<details>
<summary><strong>07 · 组合风险、权重与约束</strong></summary>

- [岗位任务 · 一百只股票，风险真的分散了吗？](https://alan200107.github.io/quantitative-finance-done-right_zh/#chR7)
- [章前诊断 · 3 题](https://alan200107.github.io/quantitative-finance-done-right_zh/#quizR7)

<details>
<summary><strong>7.1 · 协方差矩阵与组合方差</strong>　逐日组合收益能否复核二次型？</summary>

**核心公式**　σ<sub>p</sub><sup>2</sup> = w<sup>⊤</sup>Σw

**直观理解**　权重 w 固定时，协方差矩阵 Σ 包含各资产方差和共同波动。用同一批日期、同一分母，先合成组合再算方差可复核结果。

**应用例子**　按百分点计，两股方差均为 1，协方差 0.5。等权方差为 0.5²×(1＋1＋2×0.5)＝0.75，与三天收益 1、−0.5、−0.5 的样本方差一致。

[读原文 · 7.1 · 协方差矩阵与组合方差 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s7.1)

</details>

<details>
<summary><strong>7.2 · 等相关模型与半正定性</strong>　等权持股再多，风险下限在哪？</summary>

**核心公式**　σ<sub>p</sub><sup>2</sup> = σ<sup>2</sup>(ρ+(1−ρ) / n)

**直观理解**　n≥2 只股票等权、波动率同为 σ＞0、两两相关系数同为 ρ。半正定要求 −1/(n−1)≤ρ≤1。正相关带来的共同风险难以分散。

**应用例子**　100 只股票日波动均为 2%，ρ＝0.2，等权日波动为 2%×√0.208≈0.912%。保持正相关不变，极限为 2%×√0.2≈0.894%。

[读原文 · 7.2 · 等相关模型与半正定性 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s7.2)

</details>

<details>
<summary><strong>7.3 · 等权、等风险贡献与最小方差</strong>　两只不相关资产该怎样分配资金？</summary>

**核心公式**　w<sub>A</sub><sup>∗</sup> = σ<sub>B</sub><sup>2</sup> / (σ<sub>A</sub><sup>2</sup>+σ<sub>B</sub><sup>2</sup>)

**直观理解**　两资产均有波动且不相关，满仓只做多。最小方差权重与各自方差成反比。若要求风险贡献相同，权重与波动率成反比。

**应用例子**　A、B 日波动率为 1%、2%。等资金时 A 占一半。等风险时 A 占 2÷(1＋2)＝2/3，最小方差时占 2²÷(1²＋2²)＝4/5。

[读原文 · 7.3 · 等权、等风险贡献与最小方差 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s7.3)

</details>

<details>
<summary><strong>7.4 · 仓位上限与行业敞口</strong>　多头查满仓，多空查总额和净额</summary>

**核心公式**　N = ∑<sub>i</sub> w<sub>i</sub>, G = ∑<sub>i</sub> |w<sub>i</sub>|

**直观理解**　仓位 w 按净值计，空头取负。净敞口 N 看方向，总敞口 G 看规模。两项合规时还要逐股查上限、逐行业查净额。

**应用例子**　银行多 40%、科技空 40%，N＝0，G＝80%。若单股绝对权重上限为 30%，两股都超限。银行净敞口仍有 40%，仅银行涨 5% 就毛赚 2%。

[读原文 · 7.4 · 仓位上限与行业敞口 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s7.4)

</details>

<details>
<summary><strong>7.5 · 协方差收缩与调仓成本</strong>　估计只变一点，最优权重为何大变？</summary>

**核心公式**　w<sub>A</sub><sup>∗</sup> = (b−c) / (a+b−2c)

**直观理解**　a、b 为方差，c 为协方差。分母是两股收益差的方差，接近零时权重易变。满仓最小方差解在只做多时限于 0 到 1，分母为零则任取。

**应用例子**　原持仓各半。a＝1.0001、b＝1、c＝0.9999，A 权重为 0.0001÷0.0003＝1/3。把 c 乘 0.9，权重约 49.98%，换手大减。

[读原文 · 7.5 · 协方差收缩与调仓成本 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s7.5)

</details>

<details>
<summary><strong>练习与交付</strong></summary>

- [实验 · 仓位上限与组合波动](https://alan200107.github.io/quantitative-finance-done-right_zh/#labR7)
- [代码 · 最小方差与行业敞口](https://alan200107.github.io/quantitative-finance-done-right_zh/#codeR7)
- [变式 · 持股数与负相关](https://alan200107.github.io/quantitative-finance-done-right_zh/#drillR7)
- [交付 · 项目 A 的行业风险](https://alan200107.github.io/quantitative-finance-done-right_zh/#workR7)
- [面试 · 等资金、等风险与最小方差分别在优化什么？](https://alan200107.github.io/quantitative-finance-done-right_zh/#mockR7)

</details>

</details>

<details>
<summary><strong>08 · 换手成本、净值与回撤</strong></summary>

- [岗位任务 · 从毛收益追到净值和最大回撤](https://alan200107.github.io/quantitative-finance-done-right_zh/#chR8)
- [章前诊断 · 3 题](https://alan200107.github.io/quantitative-finance-done-right_zh/#quizR8)

<details>
<summary><strong>8.1 · 权重漂移、双边换手与现金约束</strong>　从手上股数反推订单与费用</summary>

**核心公式**　T = (∑<sub>i</sub> |Vw<sub>i</sub>−q<sub>i</sub>p<sub>i</sub>|) / V

**直观理解**　按现价成交时，目标权重 w 乘交易前净值 V，减原股数 q 乘现价 p，得到订单金额。买卖取绝对值相加，除以 V 得换手 T。

**应用例子**　100 万漂移至六四，拟调至四六，买卖各 20 万，换手 40%。费率 2.5 bp，费用 40 万×0.00025＝100 元。禁透支且无现金时须少买。

[读原文 · 8.1 · 权重漂移、双边换手与现金约束 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s8.1)

</details>

<details>
<summary><strong>8.2 · 临界费率与策略容量</strong>　相对不调仓，增量能否覆盖成本？</summary>

**核心公式**　k<sub>∗</sub> = (g<sub>new</sub>−g<sub>old</sub>) / T

**直观理解**　不调仓无费用，调仓按双边换手 T 和统一费率收费。若 T＞0，同期预期毛收益 g 的增量除以 T 就是打平费率。放大资金还须检查成交量。

**应用例子**　预期毛收益从 0.5 升到 0.8 bp，换手 40%，临界费率为 (0.8−0.5)÷0.4＝0.75 bp。若收 1 bp，调仓反而少赚 0.1 bp。

[读原文 · 8.2 · 临界费率与策略容量 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s8.2)

</details>

<details>
<summary><strong>8.3 · 复利净值与最大回撤</strong>　从哪个历史峰值计算亏损？</summary>

**核心公式**　D<sub>t</sub> = 1−V<sub>t</sub> / (max<sub>s ≤ t</sub> V<sub>s</sub>)

**直观理解**　当初始净值为正且无外部资金流时，净值 V 由逐期收益复利累积。每期与当时为止的历史峰值比较，再取最大回撤。

**应用例子**　净值从 100 升到 110，跌到 88，再回到 108。全期赚 108÷100−1＝8%，途中最大回撤却有 1−88÷110＝20%。

[读原文 · 8.3 · 复利净值与最大回撤 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s8.3)

</details>

<details>
<summary><strong>8.4 · 夏普比率与年化条件</strong>　超额收益零波动或自相关时怎么办？</summary>

**核心公式**　SR = x̅/s<sub>x</sub>

**直观理解**　超额收益 x 的均值除以样本标准差，至少两期且波动非零才有定义。若等长各期均值方差稳定、彼此不相关，才可按期数平方根年化。

**应用例子**　月均超额收益 1%，月波动率 2%，月夏普为 1%÷2%＝0.5。满足上述条件时，按 12 期算术和年化得到 0.5×√12≈1.73。

[读原文 · 8.4 · 夏普比率与年化条件 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s8.4)

</details>

<details>
<summary><strong>8.5 · 现金、持仓与清仓核账</strong>　核对借券费、滑点和末期成交额</summary>

**核心公式**　V = C+∑<sub>i</sub> q<sub>i</sub>p<sub>i</sub>

**直观理解**　净值 V 为现金 C 加上股数 q 乘现价 p 的总和。空头股数为负，交易费按绝对成交额计。清仓须另扣平仓费用，此后净值等于现金。

**应用例子**　本金 100 万元，多空各建仓 100 万元，价格不变。费率含滑点 1.5 bp，扣 300 元。借券日费率 0.1 bp，五天扣 50 元。平仓前净值 999650 元。

[读原文 · 8.5 · 现金、持仓与清仓核账 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s8.5)

</details>

<details>
<summary><strong>练习与交付</strong></summary>

- [实验 · 单位费率与净收益](https://alan200107.github.io/quantitative-finance-done-right_zh/#labR8)
- [代码 · 核算夏普比率和回撤](https://alan200107.github.io/quantitative-finance-done-right_zh/#codeR8)
- [变式 · 买卖费率不对称与赎回](https://alan200107.github.io/quantitative-finance-done-right_zh/#drillR8)
- [交付 · 复核项目 A 首末两期](https://alan200107.github.io/quantitative-finance-done-right_zh/#workR8)
- [面试 · 成本翻倍、日期错位，各会改变报告中的哪些结果？](https://alan200107.github.io/quantitative-finance-done-right_zh/#mockR8)

</details>

</details>

</details>

</details>

<details>
<summary><strong>量化机器学习</strong></summary>

<details>
<summary><strong>M1 · 线性模型、决策树与样本外验证</strong></summary>

- [岗位任务 · 复杂模型值得替换线性基准吗？](https://alan200107.github.io/quantitative-finance-done-right_zh/#chM1)
- [章前诊断 · 3 题](https://alan200107.github.io/quantitative-finance-done-right_zh/#quizM1)

<details>
<summary><strong>M1.1 · 共线性与系数可识别性</strong>　系数变号，预测一定跟着变吗？</summary>

**核心公式**　ŷ = x(β<sub>1</sub>+β<sub>2</sub>)

**直观理解**　无截距线性预测为 β₁x₁＋β₂x₂。若两列始终相同，都记作 x，数据最多只能确定系数之和。输入一旦不同，两组系数的预测就可能分开。

**应用例子**　两家都报涨幅 1%，系数 (2, 2) 和 (12, −8) 之和均为 4，都预测 4%。若第二家改报 0%，预测就分别是 2% 和 12%。

[读原文 · M1.1 · 共线性与系数可识别性 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM1.1)

</details>

<details>
<summary><strong>M1.2 · 岭回归（Ridge）与奇异值</strong>　用训练集标准化后，哪些方向收缩最多？</summary>

**核心公式**　η(s) = s<sup>2</sup> / (s<sup>2</sup>+λ)

**直观理解**　仅按训练集标准化。岭回归在残差平方和上加 λ 倍系数平方和，截距除外。λ＞0 时，训练矩阵奇异值 s 越小，拟合幅度保留比例 η 越低。

**应用例子**　固定 λ＝0.25。若 s＝0.5，拟合幅度保留 0.25÷(0.25＋0.25)＝50%。若 s＝1，则保留 1÷1.25＝80%。

[读原文 · M1.2 · 岭回归（Ridge）与奇异值 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM1.2)

</details>

<details>
<summary><strong>M1.3 · 交互项与决策树的分裂增益</strong>　树能表示交互，首层增益为何为零？</summary>

**核心公式**　G = S<sub>parent</sub>−S<sub>L</sub>−S<sub>R</sub>

**直观理解**　回归树用节点均值预测。分裂增益 G 是父节点误差平方和 S 减去左右子节点的两项。只接受正增益的树，可能学不到需要两层的交互。

**应用例子**　两个 ±1 特征四种组合各一次，同号赚 2 bp，异号亏 2 bp。按任一特征分裂，两侧均值仍为零，增益 16−8−8＝0。乘积的 2 倍恰好拟合。

[读原文 · M1.3 · 交互项与决策树的分裂增益 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM1.3)

</details>

<details>
<summary><strong>先实作 · 四折训练与同成本比较</strong></summary>

- [实作导读 · 逐折训练与同成本比较](https://alan200107.github.io/quantitative-finance-done-right_zh/#train)

<details>
<summary><strong>1 · 前推验证（Walk-forward）</strong>　标签何时成熟？开发期如何用 Brier 选型？</summary>

**核心公式**　𝒟<sub>T</sub> = {i:m<sub>i</sub> ≤ T}

**直观理解**　每折在时点 T 重训。样本 i 的标签首次可用时刻 mᵢ 不晚于 T 才能入选。汇总各折验证期的预测，选平均 Brier 最低的模型。

**应用例子**　每 5 个交易日打分，信号 6 日后结算。第 41 日收盘重训，第 31 日信号在第 37 日已成熟，第 36 日信号要等到第 42 日。

[读原文 · 1 · 前推验证（Walk-forward） ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#train1)

</details>

<details>
<summary><strong>2 · 逻辑回归与浅层分类树</strong>　加交互项和让树学习分裂，怎样公平比较？</summary>

**核心公式**　log(p / (1−p)) = b+ux+vy+wxy

**直观理解**　胜率 p 除以失败率得到胜算，左边取其自然对数。交互系数 w 让 x 的作用随 y 改变。与浅树比较时，固定日期、名额和费率。

**应用例子**　仅保留 w＝ln 3，特征取 ±1。同号时 xy＝1，胜算为 3，胜率 3÷4＝75%。异号时胜算为 1/3，胜率 25%。

[读原文 · 2 · 逻辑回归与浅层分类树 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#train2)

</details>

<details>
<summary><strong>3 · 未来扰动、重训与留出检验</strong>　锁定候选后，留出期只评估一次</summary>

**核心公式**　g̅ = (3W−6L) / N bp

**直观理解**　先查未来标签不影响早期预测，再锁定候选并重训，留出期只验一次。W、L 为成交胜负笔数。跳过的机会净额为零，仍计入总数 N。

**应用例子**　两次各 4 选 2，共 3 胜 1 负。扣费后胜赚 3、负亏 6 bp。每次机会净额 (3×3−6)÷8＝0.375 bp，每笔成交为 0.75 bp。

[读原文 · 3 · 未来扰动、重训与留出检验 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#train3)

</details>

</details>

<details>
<summary><strong>M1.4 · 单次切分与消融实验</strong>　固定四叶树和加性 OLS 差在哪一项？</summary>

**核心公式**　p̂ = β<sub>0</sub>+β<sub>1</sub>a+β<sub>2</sub>b+γab

**直观理解**　a、b 各为 ±1，四格都有样本时，含交互项的 OLS 逐格拟合训练胜率，等价于固定四叶树。用同一切分删掉乘积项重拟合，检验其贡献。

**应用例子**　四格等频，同号两格各胜 70%，异号两格各胜 30%。截距为 0.5，两主效应均为零，γ＝0.2。去掉 ab 后各格都报 50%。

[读原文 · M1.4 · 单次切分与消融实验 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM1.4)

</details>

<details>
<summary><strong>M1.5 · 同覆盖率下的 Brier 与净收益</strong>　每天四选二，误差更低就更赚钱吗？</summary>

**核心公式**　r̅ = (∑<sub>i</sub> a<sub>i</sub>r<sub>i</sub>) / N

**直观理解**　Brier 对概率与胜负标签之差求平方再平均。按排名选前两笔，入选时 a＝1，否则为 0。净收益 r 已扣费，总额除以机会数 N。

**应用例子**　前两胜后两负。两组胜率预报从 60%、40% 改为 80%、20%，Brier 从 0.4² 降至 0.2²。仍选前两笔，每胜净赚 3 bp，每次机会仍赚 1.5 bp。

[读原文 · M1.5 · 同覆盖率下的 Brier 与净收益 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM1.5)

</details>

<details>
<summary><strong>练习与交付</strong></summary>

- [实验 · 改变交互项系数](https://alan200107.github.io/quantitative-finance-done-right_zh/#labM1)
- [代码 · 岭回归与交互项消融](https://alan200107.github.io/quantitative-finance-done-right_zh/#codeM1)
- [变式 · 特征缩放与交互反转](https://alan200107.github.io/quantitative-finance-done-right_zh/#drillM1)
- [交付 · 比较项目 C 的误差与收益](https://alan200107.github.io/quantitative-finance-done-right_zh/#workM1)
- [面试 · 为什么能表示交互的树也可能学不出来？](https://alan200107.github.io/quantitative-finance-done-right_zh/#mockM1)

</details>

</details>

<details>
<summary><strong>M2 · 概率校准、筛选与停机</strong></summary>

- [岗位任务 · 模型失准后，什么时候暂停？](https://alan200107.github.io/quantitative-finance-done-right_zh/#chM2)
- [章前诊断 · 3 题](https://alan200107.github.io/quantitative-finance-done-right_zh/#quizM2)

<details>
<summary><strong>M2.1 · Beta–二项模型与胜率收缩</strong>　同为八成胜率，样本量如何影响下单？</summary>

**核心公式**　q = (k+a) / (n+a+b)

**直观理解**　给定稳定胜率后各笔独立。用 Beta(a,b) 先验，观察 n 笔中命中 k 笔，预测下笔胜率 q。样本越少，先验的权重越大。

**应用例子**　a＝b＝20。8/10 预测 28/50＝56%，80/100 预测 100/140≈71.43%。净盈亏 +3、−6 bp 时仅后者超过打平线 2/3。

[读原文 · M2.1 · Beta–二项模型与胜率收缩 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM2.1)

</details>

<details>
<summary><strong>M2.2 · 概率校准与 Brier 分数</strong>　预测胜率与实测频率相差几个标准误？</summary>

**核心公式**　BS = (1 / n) ∑<sub>i</sub> (p<sub>i</sub>−y<sub>i</sub>)<sup>2</sup>

**直观理解**　Brier 是预报概率 p 与胜负标签 y（1 或 0）的平均平方误差。同组 n 笔若独立同胜率，命中率 f 的估计标准误为 √[f(1−f)/n]。

**应用例子**　50 笔均报 90%，40 胜。Brier＝0.8×0.1²＋0.2×0.9²＝0.17。高估 10 个百分点，除以标准误 5.66 个百分点得 1.77。

[读原文 · M2.2 · 概率校准与 Brier 分数 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM2.2)

</details>

<details>
<summary><strong>M2.3 · 筛选偏差与随机对照</strong>　覆盖率减半，改进有多少来自选样？</summary>

**核心公式**　Δ = r̅<sub>sel</sub>−E[r̅<sub>rand</sub>]

**直观理解**　固定每笔本金，按全部机会算平均净额，跳过记零。让均匀随机对照选同样多的交易，差值 Δ 才能剔除少做交易带来的变化。

**应用例子**　全做每次机会亏 0.6 bp，随机做一半预计亏 0.3 bp。若模型选一半后每次机会赚 0.6 bp，筛选贡献为 0.6−(−0.3)＝0.9 bp。

[读原文 · M2.3 · 筛选偏差与随机对照 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM2.3)

</details>

<details>
<summary><strong>M2.4 · 反事实标签与成交约束</strong>　没挂出的限价单，能验证成交吗？</summary>

**核心公式**　p̂<sub>fill</sub> = n<sub>filled</sub> / n<sub>sent</sub>

**直观理解**　按订单统计，成交率为已成交订单数除以发单数，分母须大于零。先约定部分成交是否算成交。未挂单没有真实队列位置，无法仅凭价格判断。

**应用例子**　100 次机会只挂出 40 笔限价单，其中 30 笔成交。已挂订单成交率为 30÷40＝75%。其余 60 次若也挂单会怎样，仍然未知。

[读原文 · M2.4 · 反事实标签与成交约束 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM2.4)

</details>

<details>
<summary><strong>M2.5 · 标签成熟与停机规则</strong>　排名不变，校准偏差和净额如何预警？</summary>

**核心公式**　p̅−y̅ ≥ 0.25  ∧  r̅ &lt; 0

**直观理解**　仅在入选组整批标签到齐后检查。若预报概率 p 的均值比胜负标签 y 的均值高至少 25 个百分点，且净额 r 均值为负，就在首个可决策时点暂停。

**应用例子**　20 笔均报 80%，命中 10 笔，高估 30 个百分点。胜赚 3 bp，负亏 6 bp，每笔平均 (30−60)÷20＝−1.5 bp，满足暂停条件。

[读原文 · M2.5 · 标签成熟与停机规则 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM2.5)

</details>

<details>
<summary><strong>练习与交付</strong></summary>

- [实验 · 命中率与扣费净额](https://alan200107.github.io/quantitative-finance-done-right_zh/#labM2)
- [代码 · 按成熟日期复核暂停](https://alan200107.github.io/quantitative-finance-done-right_zh/#codeM2)
- [变式 · 小样本先验与费用变化](https://alan200107.github.io/quantitative-finance-done-right_zh/#drillM2)
- [交付 · 项目 C 何时可以暂停](https://alan200107.github.io/quantitative-finance-done-right_zh/#workM2)
- [面试 · 被拒绝的订单没有实际成交，怎样验证模型？](https://alan200107.github.io/quantitative-finance-done-right_zh/#mockM2)

</details>

</details>

</details>

<details>
<summary><strong>数据与执行实作</strong></summary>

- [全部 8 组实作与空白包](https://alan200107.github.io/quantitative-finance-done-right_zh/#tasks)

<details>
<summary><strong>Python 表格预热</strong></summary>

- [实作导读 · Python 表格预热](https://alan200107.github.io/quantitative-finance-done-right_zh/#basics)

<details>
<summary><strong>1 · Python 字典与复合键</strong>　同一证券同一天出现两次怎么办？</summary>

**核心公式**　k = (t,i), n<sub>k</sub> ≤ 1

**直观理解**　这张日收益表约定每只证券每天至多一行。用日期 t 和证券 i 组成键 k，写入字典前先检查同键行数 nₖ。

**应用例子**　甲股第 8 日有 2% 和 5% 两条收益。同一个键出现 2 次，违反唯一性。直接覆盖会让结果取决于行序，应先查重。

[读原文 · 1 · Python 字典与复合键 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#basics1)

</details>

<details>
<summary><strong>2 · pandas 左连接与一对一校验</strong>　缺了收益，哪些持仓仍要保留？</summary>

**核心公式**　N<sub>out</sub> = ∑<sub>k∈L</sub> max(1,m<sub>k</sub>)

**直观理解**　L 是持仓表的键集合，每键一行。左连接必须保留持仓，所以右表匹配数 m 为零时也要输出一行，多次匹配则会重复持仓。

**应用例子**　甲、乙各一笔持仓。甲匹配 2 行报价，乙匹配 0 行。普通左连接输出 2＋1＝3 行，一对一校验会报错。乙的收益要保留为空。

[读原文 · 2 · pandas 左连接与一对一校验 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#basics2)

</details>

<details>
<summary><strong>3 · NumPy 点积与空头权重</strong>　股价下跌时，空头贡献的符号是什么？</summary>

**核心公式**　r<sub>p</sub> = w<sup>⊤</sup>r = ∑<sub>i</sub> w<sub>i</sub>r<sub>i</sub>

**直观理解**　期内不调仓、忽略费用且现金不计息时，各证券盈亏可直接相加。先按证券对齐期初净值权重 w 与同期简单收益 r，再求点积。

**应用例子**　多头甲占净值 40%，空头乙占 30%。甲涨 2%，乙跌 1%。空头权重为负，所以组合收益为 0.4×2%＋(−0.3)×(−1%)＝1.1%。

[读原文 · 3 · NumPy 点积与空头权重 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#basics3)

</details>

</details>

<details>
<summary><strong>时间戳面板与泄漏测试</strong></summary>

- [实作导读 · 时间戳面板与泄漏](https://alan200107.github.io/quantitative-finance-done-right_zh/#panel)

<details>
<summary><strong>1 · 财报发布与入库的双重截止</strong>　修订后，哪天的打分可以改变？</summary>

**核心公式**　max(t<sub>pub</sub>,t<sub>in</sub>) &lt; t<sub>score</sub>

**直观理解**　公开和入库都完成后，才能使用财报。因此两者中的较晚时刻也须早于打分。若恰好同刻，先后不明就排除。

**应用例子**　修订值 15:55 公开，16:00 入库。较晚时刻恰等于 16:00，故这次打分仍用可见旧版。16:01 再查才可用修订值。

[读原文 · 1 · 财报发布与入库的双重截止 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#panel1)

</details>

<details>
<summary><strong>2 · merge_asof 与分组滚动</strong>　shift 和 rolling 怎样避免串股？</summary>

**核心公式**　C̅<sub>t</sub> = (C<sub>t−3</sub>+C<sub>t−2</sub>+C<sub>t−1</sub>) / 3

**直观理解**　财报按版本顺序可用时，用 merge_asof 向过去查且排除同刻。收盘价 C 按股补齐交易日网格，组内先滞后一日再滚动，缺价留空。

**应用例子**　甲股前三个交易日收盘价 9、12、15 元都已可用。第 t 日只取这三天，均价为 36÷3＝12 元。若误含今天的 30 元，会得到 19 元。

[读原文 · 2 · merge_asof 与分组滚动 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#panel2)

</details>

<details>
<summary><strong>3 · 未来扰动与泄漏测试</strong>　修改一笔报价，验算哪些行应保持不变</summary>

**核心公式**　∅ ≠ Δ ⊆ {(i,t):t ≥ t<sub>0</sub>}

**直观理解**　对只依赖本股的特征，选一笔确定会影响计算的报价来改。变化行集合 Δ 应非空，且只含股票 i 从最早受影响日 t₀ 起的行。

**应用例子**　把甲第 6 日收盘价调高 3 元。每个完整窗口只取此前三天，故只有甲第 7–9 日的均价各升 3÷3＝1 元。其余日期和其他股票都不变。

[读原文 · 3 · 未来扰动与泄漏测试 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#panel3)

</details>

- [选做 · 旧版晚到的反例](https://alan200107.github.io/quantitative-finance-done-right_zh/#versions)　最后收到与可见最高版本有何不同？

</details>

<details>
<summary><strong>成交与未成交成本</strong></summary>

- [实作导读 · 成交与未成交成本](https://alan200107.github.io/quantitative-finance-done-right_zh/#execution)

<details>
<summary><strong>1 · 中间价与扫单滑点</strong>　和卖一相比，多付的部分有何不同？</summary>

**核心公式**　C<sub>m</sub> = Q(a−m)+Q(P̅−a)

**直观理解**　立即买 Q 股。卖一 a 减中价 m 为半价差，成交均价高于卖一的部分来自更深档位。以实际成交价核账时，两项已包含在内。

**应用例子**　中价 50 元，卖一 50.02 元，买 100 股均价 50.03 元。跨半价差多付 2 元，扫到更深档位再付 1 元，相对中价多付 3 元。

[读原文 · 1 · 中间价与扫单滑点 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#execution1)

</details>

<details>
<summary><strong>2 · 整单期望成本与临界成交率</strong>　排队与立即买入何时打平？</summary>

**核心公式**　p<sub>∗</sub> = L / (G+L)

**直观理解**　和立即买齐相比，排到平均省 G，排不到平均多花 L。固定这两项正金额，成交率 p 满足 pG＝(1−p)L 时两种方案期望成本相同。

**应用例子**　同样买齐 200 股，排到省 2 元，排不到多花 3 元。打平概率为 3÷5＝60%。若只一半能排到，平均多付 (3−2)÷2＝0.5 元。

[读原文 · 2 · 整单期望成本与临界成交率 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#execution2)

</details>

<details>
<summary><strong>3 · 成交后中间价与逆向选择</strong>　为什么更容易成交反而可能亏钱？</summary>

**核心公式**　π<sub>buy</sub> = m<sup>′</sup>−P

**直观理解**　买单以 P 成交后，用下一刻中价 m′ 估值，差额是费前每股盯市损益。若下跌前更容易买到，成交率越高未必越好。

**应用例子**　中价原为 50 元，挂单以 49.98 元成交，省 2 分。随后中价降至 49.94 元，按新估值每股损益为 49.94−49.98＝−0.04 元。

[读原文 · 3 · 成交后中间价与逆向选择 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#execution3)

</details>

</details>

</details>

<details>
<summary><strong>项目与面试</strong></summary>

<details>
<summary><strong>A · 选股核账与月度归因</strong></summary>

- [项目 A · 冻结选股规则与比较基准](https://alan200107.github.io/quantitative-finance-done-right_zh/#A)

<details>
<summary><strong>五日模拟账本 · 配对与回撤</strong></summary>

- [实作导读 · A · 配对核账与回撤](https://alan200107.github.io/quantitative-finance-done-right_zh/#pair)

<details>
<summary><strong>1 · 持有期配对与缺失检查</strong>　两张等长账本能按行相减吗？</summary>

**核心公式**　d<sub>a,b</sub> = r<sub>a,b</sub><sup>A</sup>−r<sub>a,b</sub><sup>B</sup>

**直观理解**　策略 A、B 按入场日 a 和退出日 b 配对，同一持有期的净收益 r 才能相减。先查重复和缺期，即使两表等长也要核对完整日历。

**应用例子**　第 1 至 6 日两策略净赚 5、2 bp，净差为 3 bp。若两表下一笔都从第 11 日才开始，第 6 至 11 日共同缺失，无法算全期均值。

[读原文 · 1 · 持有期配对与缺失检查 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#pair1)

</details>

<details>
<summary><strong>2 · 相对净额与最大回撤</strong>　分别与空仓、全市场选股比较</summary>

**核心公式**　D = max<sub>t</sub> (1−V<sub>t</sub> / (max<sub>0 ≤ j ≤ t</sub> V<sub>j</sub>))

**直观理解**　用策略自身净值 V 算最大回撤 D。每期只和此前及当期最高净值比，含初始值，假设没有外部资金流。和基准的收益差另算。

**应用例子**　净值 100、110、99，最大回撤 1−99÷110＝10%。首期赚 10%，比零息现金多 10 个百分点，比赚 7% 的市场多 3 个百分点。

[读原文 · 2 · 相对净额与最大回撤 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#pair2)

</details>

<details>
<summary><strong>3 · 循环分块自助法</strong>　用 63 个持有期评估配对优势</summary>

**核心公式**　d̅<sup>∗</sup> = (1 / n) ∑<sub>t = 1</sub><sup>n</sup> d<sub>t</sub><sup>∗</sup>

**直观理解**　若配对净差近似平稳、依赖随间隔减弱，就有放回抽连续块，越界绕回，保留块内短期联系。拼满 n 期得重抽净差 d*，再用多次均值的分位数估计区间。

**应用例子**　四期净差 1、3、5、7 bp。每块取两期，起点抽到第 4 和第 1 期，就拼成 7、1、1、3 bp，这次均值为 12÷4＝3 bp。

[读原文 · 3 · 循环分块自助法 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#pair3)

</details>

</details>

- [评审 · 配对、回撤与行业内打乱得分](https://alan200107.github.io/quantitative-finance-done-right_zh/#audit)

<details>
<summary><strong>独立月度归因 · OLS 与 HAC</strong></summary>

- [实作导读 · A · OLS、HAC 与归因](https://alan200107.github.io/quantitative-finance-done-right_zh/#factors)

<details>
<summary><strong>1 · 单因子与三因子 OLS</strong>　用 SVD 拟合市场、规模、价值暴露</summary>

**核心公式**　b̂ = X<sup>+</sup>y

**直观理解**　用含截距和因子的矩阵 X 拟合行业超额收益 y。月份多于列数且满列秩时，用 SVD 求伪逆 X⁺，可唯一估计截距和因子暴露。

**应用例子**　市场超额收益 −5、0、5 bp，行业超额收益 −6、4、14 bp。三点落在直线上，斜率 (14＋6)÷10＝2，市场超额为零时截距为 4 bp。

[读原文 · 1 · 单因子与三因子 OLS ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#factors1)

</details>

<details>
<summary><strong>2 · 异方差与自相关稳健标准误</strong>　近共线时，怎样复核 HC0 与 HAC？</summary>

**核心公式**　V<sub>1</sub> = ∑<sub>t</sub> z<sub>t</sub><sup>2</sup>+∑<sub>t = 2</sub><sup>n</sup> z<sub>t</sub>z<sub>t−1</sub>

**直观理解**　对单个系数，z 是月残差乘伪逆对应权重。近共线用 SVD 求权重。一阶 Bartlett HAC 不作小样本修正，相邻两方向各半权，合计一份。

**应用例子**　四个月的 z 为 1、1、−1、−1 bp。HC0 方差为 4 bp²，HAC 加上 1−1＋1 后为 5 bp²，标准误从 2 升到约 2.24 bp。

[读原文 · 2 · 异方差与自相关稳健标准误 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#factors2)

</details>

<details>
<summary><strong>3 · 月均收益归因与截距 α</strong>　把行业月均超额收益拆成几部分</summary>

**核心公式**　y̅ = α̂+∑<sub>j</sub> β̂<sub>j</sub>f̅<sub>j</sub>

**直观理解**　带截距的最小二乘回归使样本残差均值为零。对同一批月份取算术均值，行业超额收益 y 就能分解为截距 α 加各因子均值乘暴露 β。

**应用例子**　市场月均 20 bp，暴露 1.2，贡献 24 bp。规模、价值贡献 5 和 −3 bp，行业月均超额 30 bp，故 α＝30−24−5＋3＝4 bp。

[读原文 · 3 · 月均收益归因与截距 α ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#factors3)

</details>

- [Fama–French 真实月度数据](https://alan200107.github.io/quantitative-finance-done-right_zh/#data)　核对版本，与模拟选股账本分开报告

</details>

</details>

<details>
<summary><strong>C · 模型监控与停机损失</strong></summary>

- [项目 C · 区分固定基准和重训模型](https://alan200107.github.io/quantitative-finance-done-right_zh/#C)　先完成 M1 四折训练与 M2 校准

<details>
<summary><strong>实作 · 校准、漂移与误停</strong></summary>

- [实作导读 · C · 校准、漂移与误停](https://alan200107.github.io/quantitative-finance-done-right_zh/#monitor)

<details>
<summary><strong>1 · 入选组的概率校准</strong>　复核日有多少条可用标签？</summary>

**核心公式**　g = (1 / n) ∑<sub>i = 1</sub><sup>n</sup> (p<sub>i</sub>−y<sub>i</sub>)

**直观理解**　只取复核时已成熟且入选的 n 笔，若没有则不评分。胜记 y＝1，负记 0。平均预报 p 减去胜率得校准差 g，正值表示这批预报偏高。

**应用例子**　入选三笔只到期两笔，预报 70% 和 90%，一胜一负。成熟组预报均值 80%，命中率 1÷2＝50%，高估 30 个百分点。此时整批尚不能用于停机。

[读原文 · 1 · 入选组的概率校准 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#monitor1)

</details>

<details>
<summary><strong>2 · 整批成熟与首次停机回放</strong>　如何避免提前使用尚未揭晓的结果？</summary>

**核心公式**　t ≥ max<sub>i∈B</sub> m<sub>i</sub>

**直观理解**　信号日 t 先查批次 B 的最晚成熟日 m。全批到齐后，若平均高估至少 25 个百分点且每笔平均净额为负，就从该信号日起暂停新仓。

**应用例子**　每五个交易日决策。某批最后一笔第 50 日发出，第 56 日成熟。整批高估 30 个百分点且每笔平均亏 1.5 bp，最早可在第 60 日暂停。

[读原文 · 2 · 整批成熟与首次停机回放 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#monitor2)

</details>

<details>
<summary><strong>3 · 分布漂移与停机成本</strong>　配对模拟误停、漏报与检出延迟</summary>

**核心公式**　L = (R<sub>now</sub>−R<sub>rule</sub>) / N

**直观理解**　在检出的模拟路径上，R 是固定本金下逐笔净额之和。突变即停减按规则停机，再除以全期机会数 N。每 5 日决策，10 次一批，标签晚 6 日成熟。

**应用例子**　第 155 日批首突变，第 200 日发末笔，206 日到齐且达阈值，210 日才停，晚 55 个交易日。多做 22 笔共亏 96 bp，损失为 96÷240＝0.4 bp。

[读原文 · 3 · 分布漂移与停机成本 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#monitor3)

</details>

</details>

</details>

- [选读 B · 做市报价与库存上限](https://alan200107.github.io/quantitative-finance-done-right_zh/#B)　同一订单流回放，限仓对回撤有何影响？

<details>
<summary><strong>概率白板题</strong></summary>

- [白板题总览](https://alan200107.github.io/quantitative-finance-done-right_zh/#board)
- [次序统计量与尾积分](https://alan200107.github.io/quantitative-finance-done-right_zh/#board4)　最低报价能省多少钱？
- [状态递推与等待时间](https://alan200107.github.io/quantitative-finance-done-right_zh/#board5)　连续两笔买单要等多久？
- [随机游走、首次触界与费用](https://alan200107.github.io/quantitative-finance-done-right_zh/#board6)　止盈能把公平游戏变成盈利策略吗？

</details>

<details>
<summary><strong>现场编程三题</strong></summary>

- [实作导读 · 现场编程三题](https://alan200107.github.io/quantitative-finance-done-right_zh/#coding)

<details>
<summary><strong>1 · 单遍扫描与可见最大版本</strong>　旧版迟到，如何保留正确财报？</summary>

**核心公式**　v<sup>∗</sup> = max{v:p<sub>v</sub> &lt; t, r<sub>v</sub> &lt; t}

**直观理解**　固定证券和报告期，每版都是完整快照。扫描时只在公开时间 p 和接收时间 r 都早于截止 t 的版本中取最大版本号 v。集合为空则记缺失。

**应用例子**　v3 在 12 时公开、13 时收到，v2 在 10 时公开、14 时才到。15 时两版均可见，最大版本号为 3，迟到的 v2 不能覆盖 v3。

[读原文 · 1 · 单遍扫描与可见最大版本 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#coding1)

</details>

<details>
<summary><strong>2 · 滚动均值与窗口边界</strong>　只看过去，如何排除今天？</summary>

**核心公式**　S<sub>t+1</sub> = S<sub>t</sub>+x<sub>t</sub>−x<sub>t−k</sub>

**直观理解**　S 是此前 k 行的和，不足 k 行则均值缺失。第 t 行先输出 S 除以 k，等新值 xₜ 可见后，再加上它并减去最早一行的值。

**应用例子**　k＝3，过去三笔是 2、4、9，今天是 8。今天的均值是 15÷3＝5。明天的窗口换成 4、9、8，均值为 (15＋8−2)÷3＝7。

[读原文 · 2 · 滚动均值与窗口边界 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#coding2)

</details>

<details>
<summary><strong>3 · 二项尾概率与重复监控</strong>　批次独立时，多次检查有多大误停风险？</summary>

**核心公式**　P(stop) = 1−(1−q)<sup>B</sup>

**直观理解**　模型稳定时，先用二项分布算单批误停率 q。若 B 批相互独立且误停率相同，可将各批不停的概率相乘，再取补集。

**应用例子**　简化规则为每批 2 笔、全负即停。各笔独立且胜率 80%，单批误停率为 0.2²＝4%。查看 3 批，至少误停一次的概率为 1−0.96³≈11.53%。

[读原文 · 3 · 二项尾概率与重复监控 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#coding3)

</details>

</details>

- [项目汇报与追问](https://alan200107.github.io/quantitative-finance-done-right_zh/#interview)

</details>

<details>
<summary><strong>交易与定价 · 选读</strong></summary>

<details>
<summary><strong>T1 · 订单簿、排队与成交成本</strong></summary>

- [岗位任务 · 立即买入，还是排队等成交？](https://alan200107.github.io/quantitative-finance-done-right_zh/#chT1)
- [章前诊断 · 3 题](https://alan200107.github.io/quantitative-finance-done-right_zh/#quizT1)

<details>
<summary><strong>T1.1 · 订单簿深度与价格时间优先</strong>　买单跨过多档，成交均价高出中价多少？</summary>

**核心公式**　P̅ = (∑<sub>i</sub> q<sub>i</sub>P<sub>i</sub>) / (∑<sub>i</sub> q<sub>i</sub>)

**直观理解**　按价格优先、同价时间优先买入。各档成交量 q 不同，每股均价要用成交总额除以总股数。P 为各档成交价，暂不计费。

**应用例子**　中价 100 元，在 100.01 元买 200 股、100.02 元买 100 股。共付 30004 元，均价约 100.0133 元，多付 4 元。

[读原文 · T1.1 · 订单簿深度与价格时间优先 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT1.1)

</details>

<details>
<summary><strong>T1.2 · 部分成交与补单成本</strong>　剩余股数按什么价格补齐？</summary>

**核心公式**　C = q(P−m)+(Q−q)(P<sup>′</sup>−m)

**直观理解**　C 是相对决策中价 m 的买入成本。目标 Q 股，先按 P 买 q 股，再按 P′ 补足。两段都算才能和立即买齐公平比较。

**应用例子**　中价 100 元。先以 100.01 元买 200 股，再以 100.05 元补 100 股，多付 2＋5＝7 元。若立即买齐多付 4 元，排队就贵 3 元。

[读原文 · T1.2 · 部分成交与补单成本 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT1.2)

</details>

<details>
<summary><strong>T1.3 · 先进先出与泊松尾概率</strong>　每单一份且无撤单，一秒内能成交吗？</summary>

**核心公式**　f = 1−e<sup>−μ</sup>∑<sub>k = 0</sub><sup>a</sup> μ<sup>k</sup> / (k!)

**直观理解**　同价先到先得，无撤单或插队，每笔卖单吃一份。前有 a 份，须等至少 a＋1 笔。若笔数服从均值 μ 的泊松分布，取至多 a 笔的补集。

**应用例子**　前有 2 份，卖单平均每秒 2 笔。等 1 秒时 μ＝2，成交概率为 1−e⁻²×(1＋2＋2²÷2)＝1−5e⁻²≈32.33%。

[读原文 · T1.3 · 先进先出与泊松尾概率 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT1.3)

</details>

<details>
<summary><strong>T1.4 · 撤单位置与队列估计</strong>　只看盘口快照，能判断谁离队吗？</summary>

**核心公式**　a<sup>′</sup> = a−c

**直观理解**　前有 a 份，若只有撤单，前方撤去 c 份，前方余量就减少 c 份。盘口快照无法定位撤单，只能分情景重算。

**应用例子**　前有 2 份，卖单每笔吃 1 份，下一秒笔数服从均值为 2 的泊松分布。前方撤 1 份后须来至少 2 笔，概率 59.40%。后方撤则仍须 3 笔，概率 32.33%。

[读原文 · T1.4 · 撤单位置与队列估计 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT1.4)

</details>

<details>
<summary><strong>T1.5 · 全期望与未成交条件成本</strong>　排不到时，补买价会不会更贵？</summary>

**核心公式**　E[C] = fC̅<sub>F</sub>+(1−f)C̅<sub>U</sub>

**直观理解**　挂单以概率 f 成交。成交 F 和未成交 U 覆盖全部情形，分别算整单平均成本。未成交时只用该情形下的补买价。

**应用例子**　相对中价，排到多付 1 元，排不到补齐后平均多付 7 元。成交率 32.33%，故预期多付 0.3233×1＋0.6767×7≈5.06 元。

[读原文 · T1.5 · 全期望与未成交条件成本 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT1.5)

</details>

<details>
<summary><strong>练习与交付</strong></summary>

- [实验 · 队列长度与成交率](https://alan200107.github.io/quantitative-finance-done-right_zh/#labT1)
- [代码 · 扫单与泊松概率](https://alan200107.github.io/quantitative-finance-done-right_zh/#codeT1)
- [变式 · 补单价与大额卖单](https://alan200107.github.io/quantitative-finance-done-right_zh/#drillT1)
- [交付 · 立即买齐还是排队](https://alan200107.github.io/quantitative-finance-done-right_zh/#workT1)
- [面试 · 盘口数量少了一份，怎样判断自己是否前进了一位？](https://alan200107.github.io/quantitative-finance-done-right_zh/#mockT1)

</details>

</details>

<details>
<summary><strong>T2 · 做市、逆向选择与库存风险</strong></summary>

- [岗位任务 · 做市赚了价差，为什么还会亏？](https://alan200107.github.io/quantitative-finance-done-right_zh/#chT2)
- [章前诊断 · 3 题](https://alan200107.github.io/quantitative-finance-done-right_zh/#quizT2)

<details>
<summary><strong>T2.1 · 贝叶斯更新与知情交易</strong>　已知成交，知情客户占多少？</summary>

**核心公式**　P(I∣F) = (P(F∣I)P(I)) / (P(F))

**直观理解**　已知成交 F，就在全部成交中找知情者 I。若知情者更愿意成交，直接用来客中的知情比例就会低估交易风险。

**应用例子**　100 次报价中有 20 次知情来客，其中 18 次成交，普通客户另成交 12 次。知情后验概率为 0.9×0.2÷0.3＝60%。

[读原文 · T2.1 · 贝叶斯更新与知情交易 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT2.1)

</details>

<details>
<summary><strong>T2.2 · 似然比与条件独立性</strong>　连续两笔成交，似然比在何时能相乘？</summary>

**核心公式**　O<sub>2</sub> = O<sub>0</sub> L<sub>1</sub>L<sub>2</sub>

**直观理解**　O 是知情对普通的赔率，L 是知情成交率除以普通成交率。同一客户类型固定、两次决策在给定类型后独立时，可把各次的 L 相乘。

**应用例子**　同一人连续两次成交，知情与普通接受率为 90% 和 15%，L＝6。满足条件独立时，赔率从 1∶4 升至 36∶4，知情概率 36÷40＝90%。

[读原文 · T2.2 · 似然比与条件独立性 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT2.2)

</details>

<details>
<summary><strong>T2.3 · 半价差与逆向选择</strong>　加宽报价后，来成交的客户有何变化？</summary>

**核心公式**　E[π∣F] = s−pd

**直观理解**　做市商卖出成交 F 后，费前每股损益 π 等于半价差 s 减中价涨幅。若仅知情买单推高中价 d，就按成交中知情占比 p 扣掉平均涨幅。

**应用例子**　知情成交推高中价 4 分。半价差 1 分、知情占比 60%，每股期望亏 1.4 分。加宽至 2 分，若占比 72.41%，仍亏约 0.90 分。

[读原文 · T2.3 · 半价差与逆向选择 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT2.3)

</details>

<details>
<summary><strong>T2.4 · 库存损益与成交后盯市</strong>　旧仓盈亏、新成交和费用怎样分开？</summary>

**核心公式**　ΔE = qΔm+Δq(m<sup>′</sup>−P)−c

**直观理解**　权益变化 ΔE 分两笔。旧仓 q 赚中价变动 Δm，新成交按新中价 m′ 与成交价 P 的差额盯市。买入 Δq 为正、卖出为负，最后扣费 c。

**应用例子**　原有 2 股，中价涨 4 分。卖 1 股时 Δq＝−1，卖价低于新中价 3 分，费用 0.1 分。权益增加 2×4−1×3−0.1＝4.9 分。

[读原文 · T2.4 · 库存损益与成交后盯市 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT2.4)

</details>

<details>
<summary><strong>T2.5 · 共同随机数与事件回放</strong>　让两套报价面对同一批潜在订单</summary>

**核心公式**　F<sub>j</sub> = 𝟏{U &lt; p<sub>j</sub>}

**直观理解**　各策略共用同一来客的均匀随机数 U，取值在 0 到 1 之间。仅当 U 小于策略 j 的成交率 p 时，成交标记 F 为 1。这样能隔离抽签运气。

**应用例子**　同一客户的 U 为 0.08。窄报价成交率 15%，宽报价为 7.5%。因 0.075＜0.08＜0.15，只有窄报价成交，此后库存不同。

[读原文 · T2.5 · 共同随机数与事件回放 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT2.5)

</details>

<details>
<summary><strong>练习与交付</strong></summary>

- [实验 · 成交后知情概率与损益](https://alan200107.github.io/quantitative-finance-done-right_zh/#labT2)
- [代码 · 库存与逐笔盯市](https://alan200107.github.io/quantitative-finance-done-right_zh/#codeT2)
- [变式 · 知情成交的盈亏平衡点](https://alan200107.github.io/quantitative-finance-done-right_zh/#drillT2)
- [交付 · 核对事件 66、67 的权益](https://alan200107.github.io/quantitative-finance-done-right_zh/#workT2)
- [面试 · 加宽报价会改变哪些客户愿意成交？](https://alan200107.github.io/quantitative-finance-done-right_zh/#mockT2)

</details>

</details>

<details>
<summary><strong>D1 · 期权复制与无套利定价</strong></summary>

- [岗位任务 · 核对期权报价与复制成本](https://alan200107.github.io/quantitative-finance-done-right_zh/#chD1)
- [章前诊断 · 3 题](https://alan200107.github.io/quantitative-finance-done-right_zh/#quizD1)

<details>
<summary><strong>D1.1 · 欧式看涨期权与 Delta 复制</strong>　两个到期状态要配多少股票和现金？</summary>

**核心公式**　Δ = (C<sub>u</sub>−C<sub>d</sub>) / (S<sub>u</sub>−S<sub>d</sub>)

**直观理解**　无分红和交易费，可借贷和交易零碎股。两种终价 S 对应支付 C，复制时两行现金相同。相减就能确定持股量 Δ。

**应用例子**　零利率，现价和执行价均为 100 元。终价 120、90 元，看涨支付 20、0 元。买 20÷30＝2/3 股，借 60 元，净成本约 6.67 元。

[读原文 · D1.1 · 欧式看涨期权与 Delta 复制 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sD1.1)

</details>

<details>
<summary><strong>D1.2 · 风险中性概率与无套利定价</strong>　折现后如何核对复制成本？</summary>

**核心公式**　C<sub>0</sub> = (qC<sub>u</sub>+(1−q)C<sub>d</sub>) / R

**直观理解**　无分红、无摩擦的二叉树中，现价乘无风险本息倍数 R 须严格介于两终价间。选上涨权重 q 匹配该值，再将期权支付 C 加权折现。

**应用例子**　现价 100，R＝1.01，90＜101＜120，90＋30q＝101，得 q＝11/30。支付 20 或 0 元，现值 20q÷1.01≈7.26 元。

[读原文 · D1.2 · 风险中性概率与无套利定价 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sD1.2)

</details>

<details>
<summary><strong>D1.3 · 看涨看跌平价</strong>　换执行价能否发现看涨、看跌接反？</summary>

**核心公式**　C<sub>0</sub>−P<sub>0</sub> = S<sub>0</sub>−K / R

**直观理解**　无分红、无摩擦时，同期同执行价 K 的欧式看涨 C 减看跌 P，到期净得股价减 K。按本息倍数 R 借入 K 的现值，再持有一股即可复制。

**应用例子**　现价 100 元，零利率即 R＝1。执行价取 100 元，价差为零，接反也能过测试。改成 110 元，看涨减看跌必须为 100−110＝−10 元。

[读原文 · D1.3 · 看涨看跌平价 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sD1.3)

</details>

<details>
<summary><strong>D1.4 · 三状态与不完全市场</strong>　两种资产还能复制任意支付吗？</summary>

**核心公式**　H<sub>i</sub> = Δ⋅S<sub>i</sub>+BR

**直观理解**　只交易一次，持有 Δ 股和现金 B，本息倍数 R。到期组合价值随终价 S 沿直线变化。若三个状态的终价与支付 H 不共线，就无法精确复制。

**应用例子**　零利率，看涨执行价 100 元。终价 90、120 要求买 2/3 股借 60 元。终价 100 时组合剩 100×2/3−60≈6.67 元，期权付零。

[读原文 · D1.4 · 三状态与不完全市场 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sD1.4)

</details>

<details>
<summary><strong>D1.5 · 二叉树倒推与动态对冲</strong>　中途如何调仓？有手续费还成立吗？</summary>

**核心公式**　V<sub>t</sub> = (qV<sub>u</sub>+(1−q)V<sub>d</sub>) / R

**直观理解**　在可无成本调仓的两期树中，各节点按风险中性上涨权重 q 和本息倍数 R 折现子节点价值 V，再重算持股。交易费会消耗复制资金。

**应用例子**　两期看涨，零利率，q＝1/3。到期从高到低付 44、8、0 元。先倒推得 20、8/3 元，再算今天价值 (20＋2×8/3)÷3≈8.44 元。

[读原文 · D1.5 · 二叉树倒推与动态对冲 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sD1.5)

</details>

<details>
<summary><strong>练习与交付</strong></summary>

- [实验 · 执行价与看涨价格](https://alan200107.github.io/quantitative-finance-done-right_zh/#labD1)
- [代码 · 核对定价与复制](https://alan200107.github.io/quantitative-finance-done-right_zh/#codeD1)
- [变式 · 数字期权与负权重](https://alan200107.github.io/quantitative-finance-done-right_zh/#drillD1)
- [交付 · 第三种终价下的对冲缺口](https://alan200107.github.io/quantitative-finance-done-right_zh/#workD1)
- [面试 · 真实世界的上涨概率会改变两状态复制成本吗？](https://alan200107.github.io/quantitative-finance-done-right_zh/#mockD1)

</details>

</details>

</details>
