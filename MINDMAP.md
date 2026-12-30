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

**直观理解**　把同期盈亏金额相加，再除以总本金，就是用期初本金占比 w 加权各股收益率 r。1 bp 等于 0.01%。

**应用例子**　两只股票分别投入 70 元和 30 元，前者涨 10%，后者跌 10%。毛赚 7−3＝4 元，收益率为 4%，即 400 bp。

[读原文 · 0.1.1 · 简单收益率、基点与加权平均 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.1.1)

</details>

<details>
<summary><strong>0.1.2 · 复利、对数收益与等比数列</strong>　先涨再跌同一比例，能否回本？</summary>

**核心公式**　V<sub>T</sub> / V<sub>0</sub> = ∏<sub>t = 1</sub><sup>T</sup> (1+r<sub>t</sub>)

**直观理解**　每期都按最新本金计算盈亏，所以跨期要连乘。各期增长倍数都为正时，取对数就能改成相加。

**应用例子**　100 元先涨 10% 再跌 10%，余额是 100×1.1×0.9＝99 元。第二天跌掉的是 11 元。

[读原文 · 0.1.2 · 复利、对数收益与等比数列 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.1.2)

</details>

</details>

<details>
<summary><strong>0.2 · 概率与条件期望</strong></summary>

<details>
<summary><strong>0.2.1 · 独立性、条件概率与贝叶斯公式</strong>　异常会报警，报警就一定异常吗？</summary>

**核心公式**　P(A∣B) = (P(B∣A)P(A)) / (P(B))

**直观理解**　已知报警 B，要在全部报警中找真异常 A。若两者独立，报警后异常的概率仍等于原来的异常率。

**应用例子**　1000 笔订单中有 10 笔异常，报出 9 笔，另误报 11 笔。能检出 90% 的异常，但报警后真有异常的概率是 9÷20＝45%。

[读原文 · 0.2.1 · 独立性、条件概率与贝叶斯公式 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.2.1)

</details>

<details>
<summary><strong>0.2.2 · 随机变量、分布与条件期望</strong>　拥堵时怎样重算平均成交费？</summary>

**核心公式**　E[X∣A] = ∑<sub>x</sub> xP(X = x∣A)

**直观理解**　已知下单时的市场状态 A，就按这个状态下各种费用 x 的发生概率重新加权，估算平均费用。

**应用例子**　拥堵时立即成交率 30%，立即收 1 元，延迟收 4 元。平均费用 0.3×1＋0.7×4＝3.1 元，高于另一渠道的固定 2 元。

[读原文 · 0.2.2 · 随机变量、分布与条件期望 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.2.2)

</details>

</details>

<details>
<summary><strong>0.3 · 波动与估计误差</strong></summary>

<details>
<summary><strong>0.3.1 · 方差、协方差与相关系数</strong>　两个信号等权，相关性怎样影响风险？</summary>

**核心公式**　σ<sub>p</sub><sup>2</sup> = (σ<sup>2</sup>(1+ρ)) / 2

**直观理解**　两信号等权且各自波动率都是 σ 时，协方差为 ρσ²。相关系数 ρ 越大，等权分散风险的效果越弱。

**应用例子**　两个信号的标准差均为 2 bp，相关系数为 0.5。组合方差为 4×1.5÷2＝3 bp²，标准差约 1.73 bp。

[读原文 · 0.3.1 · 方差、协方差与相关系数 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.3.1)

</details>

<details>
<summary><strong>0.3.2 · 样本均值、标准误与置信区间</strong>　单日波动与均值误差差在哪？</summary>

**核心公式**　SE(X̅) = σ / √(n)

**直观理解**　日损益独立同分布且方差有限时，σ 衡量单日波动，标准误衡量换一批 n 天数据后均值的波动。

**应用例子**　100 天损益服从正态分布，已知日标准差 10 bp。均值 1.5 bp，标准误 1 bp，95% 区间约 [−0.46, 3.46] bp。

[读原文 · 0.3.2 · 样本均值、标准误与置信区间 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.3.2)

</details>

</details>

<details>
<summary><strong>0.4 · 线性代数与投影</strong></summary>

<details>
<summary><strong>0.4.1 · 矩阵、内积与正交投影</strong>　最小二乘的残差与谁正交？</summary>

**核心公式**　X<sup>⊤</sup>(y−Xβ̂) = 0

**直观理解**　最小二乘把目标 y 投影到特征矩阵 X 的列空间。若残差在某列方向仍有分量，沿那一列调整就能减小平方误差。

**应用例子**　用常数预测三天收益 1、2、6 bp，最优常数是 3 bp。残差 −2、−1、3 之和为零，恰好与全 1 列正交。

[读原文 · 0.4.1 · 矩阵、内积与正交投影 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.4.1)

</details>

<details>
<summary><strong>0.4.2 · 秩、特征值与二次型</strong>　复制一列收益，哪一方向波动为零？</summary>

**核心公式**　Var(r<sub>p</sub>) = w<sup>⊤</sup>Σw

**直观理解**　协方差矩阵 Σ 的二次型给出权重 w 对应的组合方差。若 w 是零特征值的方向，多空波动完全抵消。

**应用例子**　把方差为 1 的收益复制成两列，Σ 四项全为 1，秩为 1。权重 (1, −1) 一多一空，组合方差为零。

[读原文 · 0.4.2 · 秩、特征值与二次型 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.4.2)

</details>

</details>

<details>
<summary><strong>0.5 · 微积分与约束优化</strong></summary>

<details>
<summary><strong>0.5.1 · 导数、积分与边际成本</strong>　多买一股要多付多少？</summary>

**核心公式**　C(b)−C(a) = ∫<sub>a</sub><sup>b</sup>C<sup>′</sup>(q) dq

**直观理解**　成本曲线的斜率是边际成本。从 a 股加到 b 股要累加这段区间的边际成本，斜率只给出局部近似。

**应用例子**　若买 q 股的额外成本为 0.01q＋0.0001q² 元，买到 100 股时斜率为 0.03 元每股，第 101 股实际多付 0.0301 元。

[读原文 · 0.5.1 · 导数、积分与边际成本 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s0.5.1)

</details>

<details>
<summary><strong>0.5.2 · 梯度、凸性与约束最优化</strong>　拆单有上限时怎样找边界解？</summary>

**核心公式**　q<sup>∗</sup> = argmin<sub>0 ≤ q ≤ u</sub> C(q)

**直观理解**　拆单成本是可微凸函数时，先找导数为零的点。若它超过上限 u，最优首批数量就在上限。

**应用例子**　10 手分两批，成本为两批手数的平方和。各 5 手只需 50 元。首批最多 3 手时，选 3 和 7 手，成本变成 58 元。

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

**直观理解**　按实际买入价 P₀ 和卖出价 P₁ 计算持有期收益，换成基点后扣往返费用 c。成交前的跳涨无法入账。

**应用例子**　信号发出时收盘价 100 元，次日 101 元买入，再以 101.0404 元卖出。毛赚 4 bp，扣 1 bp 后，10 万元净赚 30 元。

[读原文 · 1.1 · 实际持有期与往返费用 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s1.1)

</details>

<details>
<summary><strong>1.2 · 净损益期望与盈亏平衡胜率</strong>　胜率六成，为什么仍会亏损？</summary>

**核心公式**　p<sub>∗</sub> = (ℓ+c) / (g+ℓ)

**直观理解**　赢时毛赚 g，输时毛亏 ℓ，每笔付费 c。让两种结果的加权净收益等于零，就能求出打平胜率。

**应用例子**　毛赚 4 bp 或毛亏 5 bp，费用 1 bp，打平胜率为 2/3。胜率 60% 时，每笔期望净额为 0.6×3−0.4×6＝−0.6 bp。

[读原文 · 1.2 · 净损益期望与盈亏平衡胜率 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s1.2)

</details>

<details>
<summary><strong>1.3 · 条件均值与条件中位数</strong>　平方损失换成绝对损失会怎样？</summary>

**核心公式**　m<sub>2</sub> = E[Y∣X], m<sub>1</sub> = Q<sub>0.5</sub>(Y∣X)

**直观理解**　按下单前已知的 X 分组。平方损失对大误差惩罚更重，选组内均值。绝对损失选组内中位数，即 50% 分位数。

**应用例子**　A 组 50 笔中，40 笔赚 4 bp，10 笔亏 5 bp。预测毛收益时，按平方损失报 110÷50＝2.2 bp，按绝对损失报 4 bp。

[读原文 · 1.3 · 条件均值与条件中位数 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s1.3)

</details>

<details>
<summary><strong>1.4 · 空仓基准、参与率与净收益</strong>　按每笔成交还是每次机会算？</summary>

**核心公式**　r̅<sub>all</sub> = (1 / N) ∑<sub>i = 1</sub><sup>N</sup> a<sub>i</sub>(Y<sub>i</sub>−c)

**直观理解**　按固定本金计算，成交时 a 为 1，净额为毛损益 Y 减费用 c。空仓跳过时 a 为 0，仍计入机会总数 N。

**应用例子**　100 次机会只做 50 笔，每笔平均净赚 1.2 bp。换算到每次机会是 50%×1.2＝0.6 bp，全空仓则为零。

[读原文 · 1.4 · 空仓基准、参与率与净收益 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s1.4)

</details>

<details>
<summary><strong>1.5 · 组别未知时的全期望公式</strong>　属于 A 组的概率和交易胜率有何不同？</summary>

**核心公式**　E[Y∣q] = qμ<sub>A</sub>+(1−q)μ<sub>B</sub>

**直观理解**　q 表示下单时属于 A 组的概率，和胜率要分开。若给定组别后 q 不再影响毛均值，就按两组概率加权。

**应用例子**　A、B 两组毛均值为 2.2 和 −1.4 bp。若属于 A 组的概率为 75%，预期毛额为 1.3 bp，扣 1 bp 后还剩 0.3 bp。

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

**直观理解**　同刻顺序不明时，发布和入库都须早于打分。重训还要等标签可见，且不能用新版财报改写历史输入。

**应用例子**　旧版值为 7。新版 9 在 10 时整发布、10 时 05 分入库。10 时 03 分打分仍用 7，10 时 06 分才可用 9。

[读原文 · 2.1 · 特征可见时点与标签成熟时点 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s2.1)

</details>

<details>
<summary><strong>2.2 · SQL 左连接与版本去重</strong>　按今天的名单回测，会有幸存者偏差吗？</summary>

**核心公式**　v<sub>i</sub><sup>∗</sup> = max{v:t<sub>v</sub> &lt; t<sub>i</sub>}

**直观理解**　以当日名单左连接，避免漏掉后来退市的股票。按决策取截止前可见的最高版本完整快照，缺报也留行。

**应用例子**　四次决策分别匹配 0、1、1、2 版，左连接得 5 行，去重还原 4 行。若删掉缺报行，覆盖率会从 3/4 虚高到 3/3。

[读原文 · 2.2 · SQL 左连接与版本去重 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s2.2)

</details>

<details>
<summary><strong>2.3 · 持有期与标签可用日</strong>　次日入场，持有五天，何时能训练？</summary>

**核心公式**　y<sub>t</sub> = O<sub>t+6</sub> / O<sub>t+1</sub>−1

**直观理解**　第 t 日收盘打分，次日开盘价 O 入场。持有五个开盘到开盘的区间，离场价入库后才有完整标签。

**应用例子**　若开盘价当日收盘前入库，第 100 日收盘最晚能用第 94 日信号。第 95 日的仓位第 101 日才退出。

[读原文 · 2.3 · 持有期与标签可用日 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s2.3)

</details>

<details>
<summary><strong>2.4 · 扩展窗与滚动窗验证</strong>　验证期选窗后，何时能用新标签重训？</summary>

**核心公式**　ŷ<sub>k</sub> = (1 / k) ∑<sub>j = m−k+1</sub><sup>m</sup> y<sub>j</sub>

**直观理解**　按时间排好 m 个已成熟标签。扩展窗取全部，滚动窗取最近 k 个。选窗和重训都只能看当时已成熟的标签。

**应用例子**　重训时已知 94 个标签，前 80 个为 1 bp，后 14 个为 −1 bp。扩展窗预测约 0.70 bp，最近 20 个预测 −0.40 bp。

[读原文 · 2.4 · 扩展窗与滚动窗验证 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s2.4)

</details>

<details>
<summary><strong>2.5 · 标准化泄漏与未来扰动测试</strong>　改动未来值，历史预测应否变化？</summary>

**核心公式**　z<sub>t</sub> = (x<sub>t</sub>−μ<sub>train</sub>) / σ<sub>train</sub>

**直观理解**　均值和标准差只从训练窗估计。把未来值大幅改写，再查过去的标准分与预测是否保持不变。

**应用例子**　训练值为 0、2，总体标准差为 1。当前值 2 的标准分是 1。若混入未来值 100，均值变成 34，标准分反而变负。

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

**直观理解**　先按股票配对得分与收益，再求两列名次的相关。并列取平均名次，任一列全同分时相关无定义。

**应用例子**　三股得分 1、2、2，收益 2、4、4 bp。两列名次都是 (1, 2.5, 2.5)，Rank IC 为 1。若得分全改成 2，记为缺失。

[读原文 · 3.1 · Rank IC（Spearman 秩相关） ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s3.1)

</details>

<details>
<summary><strong>3.2 · 带截距的最小二乘回归（OLS）</strong>　得分多一分，收益多多少 bp？</summary>

**核心公式**　b̂ = (Cov(x,y)) / (Var(x))

**直观理解**　带截距且等权时，斜率衡量得分 x 多一分，拟合收益 y 相差多少。得分须有变动，协方差和方差用相同分母。

**应用例子**　得分为 3、1、−1、−3，收益为 1、3、−3、−1 bp。两列均值为零，斜率为 12÷20＝0.6 bp/分。

[读原文 · 3.2 · 带截距的最小二乘回归（OLS） ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s3.2)

</details>

<details>
<summary><strong>3.3 · 行业固定效应与组内去均值</strong>　全市场斜率为正，行业内为何能为负？</summary>

**核心公式**　y<sub>i</sub>−y̅<sub>g</sub> = b̂(x<sub>i</sub>−x̅<sub>g</sub>)+ê<sub>i</sub>

**直观理解**　每个行业 g 有自己的截距。把得分和收益都减去行业均值，斜率只看同行内部的差异，排除行业间的均值差。

**应用例子**　两行业得分为 (3, 1)、(−1, −3)，收益为 (1, 3)、(−3, −1) bp。全市场斜率为 0.6，行业内却都是 −1 bp/分。

[读原文 · 3.3 · 行业固定效应与组内去均值 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s3.3)

</details>

<details>
<summary><strong>3.4 · 全市场与行业内多空组合</strong>　按得分选股，怎么对齐两组敞口？</summary>

**核心公式**　r<sub>p</sub> = ∑<sub>i</sub> w<sub>i</sub>y<sub>i</sub>

**直观理解**　高分做多，低分做空。用带正负号的权重 w 乘收益 y。比较时对齐多空金额和持股数，行业中性还要求行业净额为零。

**应用例子**　得分降序，前两股同业，后两股同业，收益 1、3、−3、−1 bp。每股权重 ±0.5，多前二空后二赚 4 bp，各行业一多一空共亏 2 bp。

[读原文 · 3.4 · 全市场与行业内多空组合 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s3.4)

</details>

<details>
<summary><strong>3.5 · 逐日截面排名与跨日汇总</strong>　把不同日期混排会改变结论吗？</summary>

**核心公式**　IC̅ = (1 / T) ∑<sub>t = 1</sub><sup>T</sup> IC<sub>t</sub>

**直观理解**　只能在当天的股票之间选股，所以先算每天的 Rank IC，再对有效日期取均值。跨日混排会混入市场整体变化。

**应用例子**　两天得分分别为 (1, 2)、(3, 4)，收益为 (2, 1)、(4, 3) bp。每天都排反，日均 IC 为 −1，四行混排却得到 0.6。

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

**直观理解**　按资产、时点和标签区间配对后，取两模型绝对误差之差 D＝A−B。协方差项扣除了同日共同波动。

**应用例子**　四天误差 A 为 2、4、6、8 bp，B 为 1、3、7、5 bp。差值为 1、1、−1、3 bp，样本方差为 8/3 bp²。

[读原文 · 4.1 · 同日配对与差值方差 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s4.1)

</details>

<details>
<summary><strong>4.2 · 小样本均值的 t 置信区间</strong>　假设四天的差值独立、同分布且正态</summary>

**核心公式**　D̅ ± t<sub>0.975,n−1</sub>s<sub>D</sub> / √(n)

**直观理解**　假设 n 天的配对差值独立同分布且正态。总体方差未知，用样本标准差和 t 分位数构造双侧 95% 置信区间。

**应用例子**　四日差值 1、1、−1、3 bp，均值 1 bp。区间 1±3.182×0.8165 约为 [−1.60, 3.60] bp，包含零。

[读原文 · 4.2 · 小样本均值的 t 置信区间 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s4.2)

</details>

<details>
<summary><strong>4.3 · 重叠窗口与重复计权</strong>　七天滚出三个五日和，哪天权重最大？</summary>

**核心公式**　Y̅ = (1 / m) ∑<sub>j</sub> c<sub>j</sub>r<sub>j</sub>

**直观理解**　固定本金下，把 m 个窗口的损益和取平均。第 j 天损益 r 被用到几次，就按几次计权，次数记为 c。

**应用例子**　用四天数据滚出两个三日和。第 2 天多赚 1 bp，两个窗口都受影响，均值也多 1 bp。第 1 天多赚 1 bp，均值只多 0.5 bp。

[读原文 · 4.3 · 重叠窗口与重复计权 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s4.3)

</details>

- [周报任务 · 复核五日损益区间](https://alan200107.github.io/quantitative-finance-done-right_zh/#sample)

<details>
<summary><strong>4.4 · 标准误修正与有效样本量</strong>　日损益独立，重叠窗口也独立吗？</summary>

**核心公式**　n<sub>eff</sub> = (m<sup>2</sup>h) / (∑<sub>j</sub> c<sub>j</sub><sup>2</sup>)

**直观理解**　日损益独立同方差时，m 个 h 日和共用的每一天都要按出现次数 c 的平方计入方差，再按同等精度折算独立窗口数。

**应用例子**　四天滚出两个三日和，每天出现 1、2、2、1 次。平方和为 10，等效独立窗口数为 2²×3÷10＝1.2。

[读原文 · 4.4 · 标准误修正与有效样本量 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s4.4)

</details>

<details>
<summary><strong>4.5 · 分块自助法（Block Bootstrap）</strong>　如何保留配对关系和短期依赖？</summary>

**核心公式**　SÊ = sd(D̅<sub>1</sub><sup>∗</sup>,…,D̅<sub>B</sub><sup>∗</sup>)

**直观理解**　差值序列近似平稳、依赖随间隔减弱时，有放回抽连续日期块。每次拼回原长度，取 B 次重抽均值的样本标准差。

**应用例子**　同日配对的四天差值是 1、1、−1、3 bp。两次都抽到第 2 至 3 天，拼成 1、−1、1、−1 bp，这次均值为零。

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

**直观理解**　m 个零假设全成立，且 p 值独立、均匀时，用 1 减去全部高于门槛 u 的概率，就得到至少误报一次的概率。

**应用例子**　试 100 条无效策略，每条有 5% 误报率。独立时至少误报一次的概率约 99.41%，平均误报 5 条。

[读原文 · 5.1 · 整体误报率（FWER）与最小 p 值 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s5.1)

</details>

<details>
<summary><strong>5.2 · 候选计数与试验登记</strong>　窗口、清洗、阈值到底试过几种？</summary>

**核心公式**　m = n<sub>w</sub>n<sub>c</sub>n<sub>q</sub>

**直观理解**　窗口、清洗方法和阈值的每种组合都有机会入选时，候选数按乘法算。落选和失败的版本也要登记。

**应用例子**　5 个窗口、4 种清洗、5 档阈值，完整搜索共 100 个候选。原样重跑其中一项仍沿用原编号。

[读原文 · 5.2 · 候选计数与试验登记 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s5.2)

</details>

<details>
<summary><strong>5.3 · 并集上界与 Bonferroni 校正</strong>　候选相关时怎样控制整体误报？</summary>

**核心公式**　u = α/m

**直观理解**　给预定的 m 个检验平分预算 α。只要 p 值有效，误报概率相加就能给出整体误报率的上界，无需假设相互独立。

**应用例子**　100 个检验共用 5% 的预算，单项门槛为 0.0005。即使最小的 p 值是 0.0008，也不通过。

[读原文 · 5.3 · 并集上界与 Bonferroni 校正 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s5.3)

</details>

<details>
<summary><strong>5.4 · 相关策略的最大值模拟</strong>　共同冲击怎样改变择优偏差？</summary>

**核心公式**　Z<sub>j</sub> = √(ρ) U+√(1−ρ) E<sub>j</sub>

**直观理解**　用独立标准正态冲击模拟无信号的策略。U 是共同冲击，E 是各自的冲击。每轮取最高分，重现挑赢家的过程。

**应用例子**　100 条策略，两两相关系数 ρ 从 0 升到 1 时，最高分的 95% 分位数从约 3.28 降到约 1.645，因为此时所有得分完全相同。

[读原文 · 5.4 · 相关策略的最大值模拟 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s5.4)

</details>

<details>
<summary><strong>5.5 · 冻结基准与留出检验</strong>　扣费后怎样的结果会推翻策略？</summary>

**核心公式**　d<sub>t</sub> = r<sub>t</sub>−c<sub>t</sub>−b<sub>t</sub>

**直观理解**　用策略毛收益 r 扣去费用 c，再减基准净收益 b。看留出期前就要选好基准，并写清净差区间和回撤怎样才算通过。

**应用例子**　四天相对现金的净差为 2、−2、0、−1 bp，均值 −0.25 bp。虽比原方案的 −0.75 bp 好，仍未跑赢现金。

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

**直观理解**　若两股价格不平稳、一阶差分平稳，且按固定比例 b 组成的价差平稳，就有协整关系。截距 a 定位偏离。

**应用例子**　A 报 161，B 报 100。取 a＝3、b＝1.5，价差为 8。做空 1 股 A、买入 1.5 股 B，价差回到 5 时毛赚 3。

[读原文 · 6.1 · 价差、对冲比例与协整直觉 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s6.1)

</details>

<details>
<summary><strong>6.2 · AR(1) 均值回复与多步预测</strong>　晚一期入场，预期毛利能否覆盖费用？</summary>

**核心公式**　E<sub>t</sub>[S<sub>t+h</sub>] = ϕ<sup>h</sup>S<sub>t</sub>

**直观理解**　在无截距的 AR(1) 中，若冲击的条件均值为零且 φ 的绝对值小于 1，价差预测逐步趋零。算收益只算入场以后的变化。

**应用例子**　价差为 8，φ＝0.75，未来两期预测为 6、4.5。下一期做空，再下一期平仓，往返费 2，预期净额为 6−4.5−2＝−0.5。

[读原文 · 6.2 · AR(1) 均值回复与多步预测 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s6.2)

</details>

<details>
<summary><strong>6.3 · 两状态冲击与条件方差</strong>　冲击方向随机，为什么会有波动聚集？</summary>

**核心公式**　h<sub>t+1</sub> = E<sub>t</sub>[ϵ<sub>t+1</sub><sup>2</sup>]

**直观理解**　给定历史，若冲击的符号正负等概率且与幅度独立，条件均值为零。大幅波动容易延续时，条件方差 h 也会持续偏高。

**应用例子**　今天的冲击幅度为 4。明天有 90% 概率仍为 4，10% 概率变成 1。条件方差为 0.9×16＋0.1×1＝14.5。

[读原文 · 6.3 · 两状态冲击与条件方差 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s6.3)

</details>

<details>
<summary><strong>6.4 · GARCH(1,1) 型方差递推</strong>　固定参数下，冲击何时影响仓位？</summary>

**核心公式**　h<sub>t+1</sub> = ω+αϵ<sub>t</sub><sup>2</sup>+βh<sub>t</sub>

**直观理解**　明日方差由基准项、今日冲击平方和原方差预报加权得到。收盘后才看到的冲击，只能用来调整之后的仓位。

**应用例子**　固定参数 ω＝0.2、α＝0.1、β＝0.8。今天预报方差为 2，实际冲击为 −4，明日方差预报为 0.2＋1.6＋1.6＝3.4。

[读原文 · 6.4 · GARCH(1,1) 型方差递推 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s6.4)

</details>

<details>
<summary><strong>6.5 · 均值与方差预测的样本外评分</strong>　比较方差预测为何要共用残差？</summary>

**核心公式**　L<sub>t</sub> = (h<sub>t</sub>−ϵ<sub>t</sub><sup>2</sup>)<sup>2</sup>

**直观理解**　评价方差预报 h 时，同日共用同一均值模型的残差 ε，才能隔离方差算法的影响。预报必须先于当期结果。

**应用例子**　预报方差为 1，揭晓的残差为 −4，损失为 (1−16)²＝225。若偷看当期结果把预报改成 6，损失就会虚降到 100。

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

**直观理解**　协方差矩阵 Σ 记录各资产怎样一起波动。每天按同一权重 w 合成收益，再算样本方差，可独立核对矩阵计算。

**应用例子**　用百分点算，两资产方差均为 1，协方差为 0.5。等权组合方差为 0.75，与三天收益 1、−0.5、−0.5 的样本方差一致。

[读原文 · 7.1 · 协方差矩阵与组合方差 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s7.1)

</details>

<details>
<summary><strong>7.2 · 等相关模型与半正定性</strong>　等权持股再多，风险下限在哪？</summary>

**核心公式**　σ<sub>p</sub><sup>2</sup> = σ<sup>2</sup>(ρ+(1−ρ) / n)

**直观理解**　n 只等权股票波动率同为 σ，两两相关系数同为 ρ。正相关带来的共同风险难以分散。半正定要求任何组合方差都非负。

**应用例子**　100 只股票日波动均为 2%，ρ＝0.2，组合日波动约 0.912%。继续增加股票数，日波动趋近 0.894%。

[读原文 · 7.2 · 等相关模型与半正定性 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s7.2)

</details>

<details>
<summary><strong>7.3 · 等权、等风险贡献与最小方差</strong>　两只不相关资产该怎样分配资金？</summary>

**核心公式**　w<sub>A</sub><sup>∗</sup> = σ<sub>B</sub><sup>2</sup> / (σ<sub>A</sub><sup>2</sup>+σ<sub>B</sub><sup>2</sup>)

**直观理解**　两资产均有波动且不相关，满仓只做多时，最小方差权重与各自方差成反比。若要求风险贡献相同，权重与波动率成反比。

**应用例子**　A、B 日波动率分别为 1%、2%。等资金时 A 占一半，等风险时占 2/3，最小方差时占 4/5。

[读原文 · 7.3 · 等权、等风险贡献与最小方差 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s7.3)

</details>

<details>
<summary><strong>7.4 · 仓位上限与行业敞口</strong>　多头查满仓，多空查总额和净额</summary>

**核心公式**　N = ∑<sub>i</sub> w<sub>i</sub>, G = ∑<sub>i</sub> |w<sub>i</sub>|

**直观理解**　先查单股上限。满仓只做多时权重和为 1。多空组合要分开查净敞口 N 和总敞口 G，还要逐行业加总权重。

**应用例子**　银行股多头占净值 40%，科技股空头占 40%。净敞口为零，总敞口 80%。若仅银行股涨 5%，组合毛赚 2%。

[读原文 · 7.4 · 仓位上限与行业敞口 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s7.4)

</details>

<details>
<summary><strong>7.5 · 协方差收缩与调仓成本</strong>　估计只变一点，最优权重为何大变？</summary>

**核心公式**　w<sub>A</sub><sup>∗</sup> = (b−c) / (a+b−2c)

**直观理解**　a、b 为方差，c 为协方差。分母为正时求满仓最小方差解，只做多再限于 0 到 1。若分母为零，各配置方差相同。

**应用例子**　原来各投一半，a＝1.0001、b＝1、c＝0.9999，A 的最小方差权重为 1/3。把 c 乘 0.9，权重回到约 49.98%。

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

**直观理解**　目标权重 w 乘当前净值 V，减去手中股数 q 乘现价 p，得到订单金额。买卖都计入换手 T，还要留现金付费。

**应用例子**　100 万元持仓由各半漂移至六四开，目标为四六开。买卖各 20 万元，换手 40%。按 2.5 bp 收费需 100 元，无现金时须少买。

[读原文 · 8.1 · 权重漂移、双边换手与现金约束 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s8.1)

</details>

<details>
<summary><strong>8.2 · 临界费率与策略容量</strong>　相对不调仓，增量能否覆盖成本？</summary>

**核心公式**　k<sub>∗</sub> = (g<sub>new</sub>−g<sub>old</sub>) / T

**直观理解**　假设不动仓免费，调仓按成交额线性收费。毛收益增量除以双边换手 T，得到能承受的最高费率。放大规模还须检查成交量。

**应用例子**　预期毛收益从 0.5 升到 0.8 bp，换手 40%，临界费率为 0.75 bp。若实际费率为 1 bp，调仓反而少赚 0.1 bp。

[读原文 · 8.2 · 临界费率与策略容量 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s8.2)

</details>

<details>
<summary><strong>8.3 · 复利净值与最大回撤</strong>　从哪个历史峰值计算亏损？</summary>

**核心公式**　D<sub>t</sub> = 1−V<sub>t</sub> / (max<sub>s ≤ t</sub> V<sub>s</sub>)

**直观理解**　无外部资金流时，净值 V 由逐期收益复利累积。每期都和截至当时的最高净值比较，再取所有回撤 D 的最大值。

**应用例子**　净值从 100 升到 110，跌到 88，再回到 108。期末赚 8%，途中从 110 跌到 88，最大回撤为 20%。

[读原文 · 8.3 · 复利净值与最大回撤 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s8.3)

</details>

<details>
<summary><strong>8.4 · 夏普比率与年化条件</strong>　超额收益零波动或自相关时怎么办？</summary>

**核心公式**　SR = x̅/s<sub>x</sub>

**直观理解**　超额收益 x 的均值除以样本标准差，零波动时无定义。等长各期均值与方差稳定、彼此不相关，才可按期数平方根年化。

**应用例子**　月均超额收益为 1%，月波动率 2%，月夏普为 0.5。若满足年化条件，年夏普约为 0.5×√12＝1.73。

[读原文 · 8.4 · 夏普比率与年化条件 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#s8.4)

</details>

<details>
<summary><strong>8.5 · 现金、持仓与清仓核账</strong>　核对借券费、滑点和末期成交额</summary>

**核心公式**　V = C+∑<sub>i</sub> q<sub>i</sub>p<sub>i</sub>

**直观理解**　净值 V 等于现金 C 加带符号的持仓市值。买卖可抵消现金流，计费时成交额取绝对值，清仓后现金应等于净值。

**应用例子**　多空各成交 100 万元，成交费含滑点为 1.5 bp，共扣 300 元。空头按每天 0.1 bp 借券五天再扣 50 元，合计 350 元。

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

**直观理解**　无截距模型中，两列特征完全相同时，数据最多只能确定系数之和。系数变化很大，两个数据源同步时的预测却可能不变。

**应用例子**　两家都报涨幅 1%，系数 (2, 2) 和 (12, −8) 都预测 4%。若第二家改报 0%，两套预测就变成 2% 和 12%。

[读原文 · M1.1 · 共线性与系数可识别性 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM1.1)

</details>

<details>
<summary><strong>M1.2 · 岭回归（Ridge）与奇异值</strong>　用训练集标准化后，哪些方向收缩最多？</summary>

**核心公式**　η(s) = s<sup>2</sup> / (s<sup>2</sup>+λ)

**直观理解**　先用训练集标准化。岭回归在残差平方和上加系数平方惩罚，强度为 λ。奇异值 s 越小，拟合信号保留的比例 η 越低。

**应用例子**　令 λ＝0.25。若 s＝0.5，该方向只保留 50% 的拟合幅度。若 s＝1，则保留 80%。

[读原文 · M1.2 · 岭回归（Ridge）与奇异值 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM1.2)

</details>

<details>
<summary><strong>M1.3 · 交互项与决策树的分裂增益</strong>　树能表示交互，首层增益为何为零？</summary>

**核心公式**　G = S<sub>parent</sub>−S<sub>L</sub>−S<sub>R</sub>

**直观理解**　回归树用叶内误差平方和 S 的下降量 G 衡量分裂收益。两个特征必须合看才有用时，先看其中一个可能完全没有增益。

**应用例子**　两个符号特征的四种组合各一笔，同号赚 2 bp，异号亏 2 bp。先按任一特征分裂，增益为 16−8−8＝0，乘积项却能完全拟合。

[读原文 · M1.3 · 交互项与决策树的分裂增益 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM1.3)

</details>

<details>
<summary><strong>先实作 · 四折训练与同成本比较</strong></summary>

- [实作导读 · 逐折训练与同成本比较](https://alan200107.github.io/quantitative-finance-done-right_zh/#train)

<details>
<summary><strong>1 · 前推验证（Walk-forward）</strong>　标签何时成熟？开发期如何用 Brier 选型？</summary>

**核心公式**　𝒟<sub>T</sub> = {i:m<sub>i</sub> ≤ T}

**直观理解**　每折只把标签成熟时点 m 不晚于训练时点 T 的样本放进训练集。用开发期各折的样本外预测比较 Brier 均值。

**应用例子**　信号在 6 个交易日后结算。第 40 日收盘重训时，第 34 日信号刚可用，第 35 日的结果还要等一天。

[读原文 · 1 · 前推验证（Walk-forward） ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#train1)

</details>

<details>
<summary><strong>2 · 逻辑回归与浅层分类树</strong>　加交互项和让树学习分裂，怎样公平比较？</summary>

**核心公式**　log(p / (1−p)) = b+ux+vy+wxy

**直观理解**　逻辑回归加乘积项，让 x 的作用随 y 改变。浅树可通过分裂学到这种关系。用同一批日期、交易名额和费率比较。

**应用例子**　令 b、u、v 为 0，w＝ln 3。两个特征都取 ±1，同号时胜算为 3，胜率 75%。异号时胜算为 1/3，胜率 25%。

[读原文 · 2 · 逻辑回归与浅层分类树 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#train2)

</details>

<details>
<summary><strong>3 · 未来扰动、重训与留出检验</strong>　锁定候选后，留出期只评估一次</summary>

**核心公式**　g̅ = (3W−6L) / N bp

**直观理解**　改动以后才成熟的标签，过去的预报应不变。锁定模型再重训，留出期只验一次。按本例费率，用胜负笔数独立核对净额。

**应用例子**　10 次机会做了 4 笔，3 胜 1 负。每胜净赚 3 bp，每负净亏 6 bp，合计 3 bp。按全部机会平摊是 0.3 bp，按成交是 0.75 bp。

[读原文 · 3 · 未来扰动、重训与留出检验 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#train3)

</details>

</details>

<details>
<summary><strong>M1.4 · 单次切分与消融实验</strong>　固定四叶树和加性 OLS 差在哪一项？</summary>

**核心公式**　p̂ = β<sub>0</sub>+β<sub>1</sub>a+β<sub>2</sub>b+γab

**直观理解**　a、b 各取 ±1 时，固定四叶树能给每格单独报胜率。要检验交互项，保留主效应，在同一次切分中比较有无乘积项。

**应用例子**　假设基础胜率为 50%，两个主效应都为零，γ＝0.2。同号报 70%，异号报 30%。令 γ＝0，两组都回到 50%。

[读原文 · M1.4 · 单次切分与消融实验 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM1.4)

</details>

<details>
<summary><strong>M1.5 · 同覆盖率下的 Brier 与净收益</strong>　每天四选二，误差更低就更赚钱吗？</summary>

**核心公式**　r̅ = (∑<sub>i</sub> a<sub>i</sub>r<sub>i</sub>) / N

**直观理解**　各模型每天按自己的排名选相同笔数。入选时 a 为 1，否则为 0。净收益 r 已扣费，分母 N 包括所有机会。

**应用例子**　四笔中前两笔赢、后两笔输。两组胜率预报由 60%、40% 改成 80%、20%，Brier 从 0.16 降至 0.04。仍选前两笔，净额不变。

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

**直观理解**　给定稳定胜率后各笔独立。n 笔命中 k 笔，先验给胜负加权 a、b。样本越小，预测越接近先验均值。

**应用例子**　取 Beta(20,20)，8/10 和 80/100 的胜率预报为 56% 和 71.43%。若净盈亏为 +3、−6 bp，仅后者超过打平线 2/3。

[读原文 · M2.1 · Beta–二项模型与胜率收缩 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM2.1)

</details>

<details>
<summary><strong>M2.2 · 概率校准与 Brier 分数</strong>　预测胜率与实测频率相差几个标准误？</summary>

**核心公式**　BS = (1 / n) ∑<sub>i</sub> (p<sub>i</sub>−y<sub>i</sub>)<sup>2</sup>

**直观理解**　Brier 衡量概率 p 与实际胜负 y 的平均平方误差。检验校准时按预测概率分组，比较组内预测均值与命中率。

**应用例子**　50 笔独立同胜率交易都报 90%，命中 80%，Brier 为 0.17。频率标准误约 5.66 个百分点，预测高出约 1.77 个标准误。

[读原文 · M2.2 · 概率校准与 Brier 分数 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM2.2)

</details>

<details>
<summary><strong>M2.3 · 筛选偏差与随机对照</strong>　覆盖率减半，改进有多少来自选样？</summary>

**核心公式**　Δ = r̅<sub>sel</sub>−E[r̅<sub>rand</sub>]

**直观理解**　按全部机会算平均净额，跳过时留现金记零。让随机对照也选同样多的交易，差值才能衡量筛选相对随机减仓的贡献。

**应用例子**　全做每次机会亏 0.6 bp，随机做一半预计亏 0.3 bp。若模型选一半赚 0.6 bp，筛选贡献为 0.6−(−0.3)＝0.9 bp。

[读原文 · M2.3 · 筛选偏差与随机对照 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM2.3)

</details>

<details>
<summary><strong>M2.4 · 反事实标签与成交约束</strong>　没挂出的限价单，能验证成交吗？</summary>

**核心公式**　p̂<sub>fill</sub> = n<sub>filled</sub> / n<sub>sent</sub>

**直观理解**　只在实际发出的订单中统计成交率。未挂单就没有真实队列位置。可以另算纸面价格涨跌，但无法据此断定限价单是否成交。

**应用例子**　100 次机会只挂出 40 笔限价单，其中 30 笔成交。已挂订单成交率是 75%，另 60 次若也挂单会怎样，数据无法直接回答。

[读原文 · M2.4 · 反事实标签与成交约束 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sM2.4)

</details>

<details>
<summary><strong>M2.5 · 标签成熟与停机规则</strong>　排名不变，校准偏差和净额如何预警？</summary>

**核心公式**　p̅−y̅ ≥ 0.25  ∧  r̅ &lt; 0

**直观理解**　整批标签到齐后，若平均胜率预报 p 比实际命中率高至少 25 个百分点，且平均每笔净额为负，在下一决策时点暂停。

**应用例子**　假设 20 笔均报 80%，命中 10 笔，净赚 3 bp 或净亏 6 bp。高估 30 个百分点，每笔平均亏 1.5 bp。整批可见后触发暂停。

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

**直观理解**　日期 t 和证券 i 一起确定一条行情。每个键出现的次数最多为一，写入字典前先查重，避免新值默默覆盖旧值。

**应用例子**　第 8 日甲股有两行收益，分别为 2% 和 5%。若直接覆盖，颠倒行序就会改变结果。先报重复，再查清哪一行有效。

[读原文 · 1 · Python 字典与复合键 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#basics1)

</details>

<details>
<summary><strong>2 · pandas 左连接与一对一校验</strong>　缺了收益，哪些持仓仍要保留？</summary>

**核心公式**　N<sub>out</sub> = ∑<sub>k∈L</sub> max(1,m<sub>k</sub>)

**直观理解**　左表持仓键唯一时，右表每个键的匹配数 m 决定输出行数。零匹配也保留一行，多匹配则重复计算持仓。

**应用例子**　甲、乙各一笔持仓。甲有两行报价，乙缺报。直接左连接会得到 2＋1＝3 行。一对一校验应先报错，乙的收益仍未知。

[读原文 · 2 · pandas 左连接与一对一校验 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#basics2)

</details>

<details>
<summary><strong>3 · NumPy 点积与空头权重</strong>　股价下跌时，空头贡献的符号是什么？</summary>

**核心公式**　r<sub>p</sub> = w<sup>⊤</sup>r = ∑<sub>i</sub> w<sub>i</sub>r<sub>i</sub>

**直观理解**　按证券对齐期初权重和同期收益，再求点积。空头权重为负，股价下跌对账户是正贡献。

**应用例子**　做多甲占净值 40%，做空乙占 30%。甲涨 2%，乙跌 1%，费用前组合收益为 0.4×2%＋(−0.3)×(−1%)＝1.1%。

[读原文 · 3 · NumPy 点积与空头权重 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#basics3)

</details>

</details>

<details>
<summary><strong>时间戳面板与泄漏测试</strong></summary>

- [实作导读 · 时间戳面板与泄漏](https://alan200107.github.io/quantitative-finance-done-right_zh/#panel)

<details>
<summary><strong>1 · 财报发布与入库的双重截止</strong>　修订后，哪天的打分可以改变？</summary>

**核心公式**　max(t<sub>pub</sub>,t<sub>in</sub>) &lt; t<sub>score</sub>

**直观理解**　财报要同时公开且已入库才能打分。这里用严格小于，两个时钟中较慢的那个决定何时可用。

**应用例子**　15:55 公开的修订值在 16:00 入库。16:00 打分仍取可见旧版，16:01 再查才可用修订值。

[读原文 · 1 · 财报发布与入库的双重截止 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#panel1)

</details>

<details>
<summary><strong>2 · merge_asof 与分组滚动</strong>　shift 和 rolling 怎样避免串股？</summary>

**核心公式**　C̅<sub>t</sub> = (C<sub>t−3</sub>+C<sub>t−2</sub>+C<sub>t−1</sub>) / 3

**直观理解**　财报用 merge_asof 向过去找。价格先补齐交易日，再按证券分组做 shift 和 rolling，三个收盘价都得在打分前可用。

**应用例子**　甲股前三天收盘为 9、12、15 元，今天为 30 元。此前三日均价是 12 元。若算出 19 元，就把今天也算进去了。

[读原文 · 2 · merge_asof 与分组滚动 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#panel2)

</details>

<details>
<summary><strong>3 · 未来扰动与泄漏测试</strong>　修改一笔报价，验算哪些行应保持不变</summary>

**核心公式**　⌀ ≠ Δ ⊆ {(i,t):t ≥ t<sub>0</sub>}

**直观理解**　扰动证券 i 的一笔报价，预先确定特征最早可变日。按键对齐，再检查变化行集合 Δ 既非空又不越界。

**应用例子**　甲股第 6 日收盘价上调 3 元。完整的此前三日均价从第 7 日起应连续三天各升 1 元。乙股和甲股第 6 日的该均价不变。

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

**直观理解**　买入 Q 股，卖一价为 a。相对中价 m 的成本，分成跨过半价差和成交均价高于卖一的两部分。实际成交价已包含二者。

**应用例子**　中价 50 元，卖一 50.02 元，买入 100 股均价 50.03 元。比卖一多付 1 元，比中价多付 3 元，其中 2 元是半价差。

[读原文 · 1 · 中间价与扫单滑点 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#execution1)

</details>

<details>
<summary><strong>2 · 整单期望成本与临界成交率</strong>　排队与立即买入何时打平？</summary>

**核心公式**　p<sub>∗</sub> = L / (G+L)

**直观理解**　和立即买齐相比，排到省 G，没排到补买多花 L，打平时预期节省等于预期多付。只看成交单会漏掉补买损失。

**应用例子**　同样买齐 200 股，排到省 2 元，未成交补买多付 3 元。临界成交率为 60%。若只有一半机会排到，平均多花 0.5 元。

[读原文 · 2 · 整单期望成本与临界成交率 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#execution2)

</details>

<details>
<summary><strong>3 · 成交后中间价与逆向选择</strong>　为什么更容易成交反而可能亏钱？</summary>

**核心公式**　π<sub>buy</sub> = m<sup>′</sup>−P

**直观理解**　买单成交后，用下一刻中价 m′ 减买价 P 检查每股盯市结果。若更容易在下跌前买到，成交率越高未必越好。

**应用例子**　中价原为 50 元，挂单以 49.98 元成交，省 2 分。随后中价降至 49.94 元，按新价估值每股反而亏 4 分，尚未扣费。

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

**直观理解**　用入场日 a 和退出日 b 联合配对，再减同期净收益。各组先查重复键，再对完整日历，才能抓到双方共同缺失的时期。

**应用例子**　两张五日账本都只有第 1 至 6 日和第 11 至 16 日的记录。行数、日期集合都相同，但第 6 至 11 日缺失，不能直接算全期均值。

[读原文 · 1 · 持有期配对与缺失检查 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#pair1)

</details>

<details>
<summary><strong>2 · 相对净额与最大回撤</strong>　分别与空仓、全市场选股比较</summary>

**核心公式**　D = max<sub>t</sub> (1−V<sub>t</sub> / (max<sub>0 ≤ j ≤ t</sub> V<sub>j</sub>))

**直观理解**　相对收益逐期扣掉基准净收益。最大回撤另用策略自身净值 V，与截至当期的最高点比较，初始净值也算高点。

**应用例子**　策略净值为 100、110、99，最大回撤为 10%。首期策略赚 10%，全市场赚 7%，故对零息现金领先 10 个百分点，对市场领先 3 个百分点。

[读原文 · 2 · 相对净额与最大回撤 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#pair2)

</details>

<details>
<summary><strong>3 · 循环分块自助法</strong>　用 63 个持有期评估配对优势</summary>

**核心公式**　d̅<sup>∗</sup> = (1 / n) ∑<sub>t = 1</sub><sup>n</sup> d<sub>t</sub><sup>∗</sup>

**直观理解**　先求配对净差，再从随机起点连续抽取一块，到末尾绕回。拼满 n 期取均值，重复后用分位数估计区间，保留块内短期依赖。

**应用例子**　四期净差为 1、3、5、7 bp。每块取两期，起点抽到第 4 和第 1 期，就拼成 7、1、1、3 bp，这次均值为 3 bp。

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

**直观理解**　X 含截距和市场因子，还可加规模与价值。用 SVD 检查列秩并求伪逆 X⁺，再拟合行业超额收益 y。

**应用例子**　市场超额收益为 −5、0、5 bp 时，行业超额收益为 −6、4、14 bp。单因子斜率为 2，截距为 4 bp。换成三因子还需更多月份。

[读原文 · 1 · 单因子与三因子 OLS ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#factors1)

</details>

<details>
<summary><strong>2 · 异方差与自相关稳健标准误</strong>　近共线时，怎样复核 HC0 与 HAC？</summary>

**核心公式**　V<sub>1</sub> = ∑<sub>t</sub> z<sub>t</sub><sup>2</sup>+∑<sub>t = 2</sub><sup>n</sup> z<sub>t</sub>z<sub>t−1</sub>

**直观理解**　z 是各月对同一系数的影响。HC0 只算平方和，一阶 Bartlett HAC 再加相邻乘积和。近共线用 SVD 复核。

**应用例子**　四个月对截距的影响为 1、1、−1、−1 bp。相邻乘积和为 1 bp²，方差由 4 增至 5 bp²，标准误从 2 升至约 2.24 bp。

[读原文 · 2 · 异方差与自相关稳健标准误 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#factors2)

</details>

<details>
<summary><strong>3 · 月均收益归因与截距 α</strong>　把行业月均超额收益拆成几部分</summary>

**核心公式**　y̅ = α̂+∑<sub>j</sub> β̂<sub>j</sub>f̅<sub>j</sub>

**直观理解**　带截距的最小二乘回归使样本残差均值为零。把同一批月份里每个因子的均值乘以暴露，再加截距，就能核对月均超额收益。

**应用例子**　行业月均超额收益 30 bp，市场、规模、价值各贡献 24、5、−3 bp，截距为 4 bp。它随基准变化，不能直接归为选股能力。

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

**直观理解**　只用复核时已成熟且入选的 n 条记录。预报 p 减胜负标签 y 的均值为正，说明这组预报偏高。若 n 为零，暂不评分。

**应用例子**　入选三笔只到期两笔，预报为 70% 和 90%，一胜一负。已成熟组平均预报 80%，命中率 50%，高估 30 个百分点。

[读原文 · 1 · 入选组的概率校准 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#monitor1)

</details>

<details>
<summary><strong>2 · 整批成熟与首次停机回放</strong>　如何避免提前使用尚未揭晓的结果？</summary>

**核心公式**　t ≥ max<sub>i∈B</sub> m<sub>i</sub>

**直观理解**　整批 B 中最晚的成熟日 m 到了，才可在信号日 t 检查。平均高估至少 25 个百分点且每笔平均净额为负，才触发暂停。

**应用例子**　每五天发信号。某批最后一笔第 50 日发出，第 56 日成熟。即使整批高估 30 个百分点、每笔平均亏 1.5 bp，也要等第 60 日才能暂停。

[读原文 · 2 · 整批成熟与首次停机回放 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#monitor2)

</details>

<details>
<summary><strong>3 · 分布漂移与停机成本</strong>　配对模拟误停、漏报与检出延迟</summary>

**核心公式**　L = R<sub>now</sub>−R<sub>rule</sub>

**直观理解**　模拟突变后，在同一路径上用变化日即停与按规则停机的净额作差，均按全部机会计。区分漏报和晚停，稳定时另算误停。

**应用例子**　模拟第 20 日突变，第 30 日才停，延迟 10 个交易日。若立即停机每次机会净赚 0.6 bp，按规则赚 0.2 bp，延迟损失为 0.4 bp。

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

**直观理解**　同一证券、同一报告期的完整快照先查公开时间 p 和接收时间 r，再保留最高可见版本。没有符合者就记缺失。

**应用例子**　新版 v3 在 12 时公开、13 时收到，旧版 v2 在 10 时公开、14 时才到。15 时查询，两版都可见，仍应保留 v3。

[读原文 · 1 · 单遍扫描与可见最大版本 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#coding1)

</details>

<details>
<summary><strong>2 · 滚动均值与窗口边界</strong>　只看过去，如何排除今天？</summary>

**核心公式**　S<sub>t+1</sub> = S<sub>t</sub>+x<sub>t</sub>−x<sub>t−k</sub>

**直观理解**　S 是今天之前 k 行的和。先输出 S 除以 k，再把今天的数加进来、最早的数减出去。每前进一步只需一次加减。

**应用例子**　窗口为 3，过去三笔是 2、4、9，今天是 8。今天读到均值 5，明天读到 (15＋8−2)/3＝7。

[读原文 · 2 · 滚动均值与窗口边界 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#coding2)

</details>

<details>
<summary><strong>3 · 二项尾概率与重复监控</strong>　批次独立时，多次检查有多大误停风险？</summary>

**核心公式**　P(stop) = 1−(1−q)<sup>B</sup>

**直观理解**　先由二项分布算单批误停率 q。若 B 个可触发批次独立且误停率相同，用一次都未误停的概率取补集。

**应用例子**　每批 2 笔，各笔独立且胜率 80%，两笔全负就停。单批误停率 4%，连看 3 批至少误停一次的概率为 1−0.96³≈11.53%。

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

**直观理解**　买入先吃最低卖价，同价按到达先后成交。用每档实际买到的股数 q 加权，才知道整笔买单的均价。

**应用例子**　中价 100 元，200 股买在 100.01 元、100 股买在 100.02 元。均价约 100.0133 元，300 股共多付 4 元。

[读原文 · T1.1 · 订单簿深度与价格时间优先 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT1.1)

</details>

<details>
<summary><strong>T1.2 · 部分成交与补单成本</strong>　剩余股数按什么价格补齐？</summary>

**核心公式**　C = q(P−m)+(Q−q)(P<sup>′</sup>−m)

**直观理解**　以决策中价 m 为准。目标 Q 股，按 P 买到 q 股，再按 P′ 补足。用相同的最终股数比较两种方案。

**应用例子**　中价 100 元，以 100.01 元买 200 股，再以 100.05 元补 100 股。共多付 7 元。若立即买齐只多付 4 元，补单贵 3 元。

[读原文 · T1.2 · 部分成交与补单成本 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT1.2)

</details>

<details>
<summary><strong>T1.3 · 先进先出与泊松尾概率</strong>　每单一份且无撤单，一秒内能成交吗？</summary>

**核心公式**　f = P(N<sub>T</sub> ≥ a+1)

**直观理解**　前面有 a 份，每笔主动卖单吃一份。无撤单或插队时，时限 T 内到达的卖单数 N 必须超过 a 才轮到自己。

**应用例子**　前面有 2 份，卖单按每秒 2 笔的泊松过程到达。1 秒内成交须至少来 3 笔，概率为 1−5e⁻²，约 32.33%。

[读原文 · T1.3 · 先进先出与泊松尾概率 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT1.3)

</details>

<details>
<summary><strong>T1.4 · 撤单位置与队列估计</strong>　只看盘口快照，能判断谁离队吗？</summary>

**核心公式**　a<sup>′</sup> = a−c<sub>front</sub>

**直观理解**　自己前方原有 a 份。前方撤单才能让自己前移。盘口总量无法说明撤单位置。

**应用例子**　前方 2 份，卖单每秒平均来 2 笔，每次吃 1 份。按泊松模型，前方撤 1 份后下一秒成交率约 59.40%，后方撤则仍为 32.33%。

[读原文 · T1.4 · 撤单位置与队列估计 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT1.4)

</details>

<details>
<summary><strong>T1.5 · 全期望与未成交条件成本</strong>　排不到时，补买价会不会更贵？</summary>

**核心公式**　E[C] = fC̅<sub>F</sub>+(1−f)C̅<sub>U</sub>

**直观理解**　用成交率 f 加权两条路径的平均整单成本。未成交路径的成本应按没排到时的补买价格计算，尤其要防上涨时买不到。

**应用例子**　假设排到多付 1 元，未成交后补买共多付 7 元。成交率为 32.33% 时，预期多付约 5.06 元，超过立即买齐的 4 元。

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

**直观理解**　做市商已经成交 F，要在成交人群里估计知情者 I 的占比。知情者更愿接单，来客比例会低估这笔交易的风险。

**应用例子**　100 位客户中有 20 位知情。知情者成交 18 笔，普通客户成交 12 笔。成交后知情概率为 18÷30＝60%，高于来客中的 20%。

[读原文 · T2.1 · 贝叶斯更新与知情交易 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT2.1)

</details>

<details>
<summary><strong>T2.2 · 似然比与条件独立性</strong>　连续两笔成交，似然比在何时能相乘？</summary>

**核心公式**　O<sub>2</sub> = O<sub>0</sub> L<sub>1</sub>L<sub>2</sub>

**直观理解**　O 是知情对普通的赔率，L 是两类成交率之比。同一客户类型固定、给定类型后决策独立时，才可直接连乘。

**应用例子**　初始赔率为 1∶4，每次成交似然比为 6。两次都成交，赔率升至 36∶4，知情概率为 90%。一笔拆成两行只能算一次。

[读原文 · T2.2 · 似然比与条件独立性 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT2.2)

</details>

<details>
<summary><strong>T2.3 · 半价差与逆向选择</strong>　加宽报价后，来成交的客户有何变化？</summary>

**核心公式**　E[π∣F] = s−pd

**直观理解**　卖出一股赚取半价差 s。若仅知情成交会使中价上涨 d，就要扣去成交后知情概率 p 乘以涨幅。加宽报价也会改变 p。

**应用例子**　知情买单让中价涨 4 分。半价差 1 分、知情占比 60% 时每股期望亏 1.4 分。加宽至 2 分后占比升至 72.41%，仍亏约 0.90 分。

[读原文 · T2.3 · 半价差与逆向选择 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT2.3)

</details>

<details>
<summary><strong>T2.4 · 库存损益与成交后盯市</strong>　旧仓盈亏、新成交和费用怎样分开？</summary>

**核心公式**　ΔE = qΔm+Δq(m<sup>′</sup>−P)−c

**直观理解**　旧仓 q 随中价涨跌。新成交按新中价 m′ 与成交价 P 的差额盯市，买入时 Δq 为正、卖出为负，最后扣费用 c。

**应用例子**　原有 2 股，中价上涨 4 分。期间卖出 1 股，卖价比新中价低 3 分，费用 0.1 分。权益增加 8−3−0.1＝4.9 分，卖单本身却亏了。

[读原文 · T2.4 · 库存损益与成交后盯市 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sT2.4)

</details>

<details>
<summary><strong>T2.5 · 共同随机数与事件回放</strong>　让两套报价面对同一批潜在订单</summary>

**核心公式**　F<sub>j</sub> = 𝟏{U &lt; p<sub>j</sub>}

**直观理解**　同一事件让各策略共用一个在 0 到 1 间均匀抽取的随机数 U。各自的成交率 p 决定是否成交，未成交的事件也会影响库存估值。

**应用例子**　同一位客户的 U 为 0.08。窄报价成交率 15%，宽报价为 7.5%，只有窄报价成交。下一次来客相同，两边的库存却已不同。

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

**直观理解**　两状态下用期权到期支付差除以股价差，得到复制所需股数。再用借贷补齐任一状态的差额，另一状态也会配平。

**应用例子**　利率为零，股价和执行价均为 100 元。终价 120 或 90 元时看涨支付 20 或 0 元。买 2/3 股借 60 元，净成本约 6.67 元。

[读原文 · D1.1 · 欧式看涨期权与 Delta 复制 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sD1.1)

</details>

<details>
<summary><strong>D1.2 · 风险中性概率与无套利定价</strong>　折现后如何核对复制成本？</summary>

**核心公式**　C<sub>0</sub> = (qC<sub>u</sub>+(1−q)C<sub>d</sub>) / R

**直观理解**　无分红二叉树中，选上涨权重 q，使股票按两种终价加权后等于现价乘本息倍数 R。再用同一权重给期权折现。

**应用例子**　现价 100 元，终价 120 或 90 元，R＝1.01。由 90＋30q＝101 得 q＝11/30。支付 20 或 0 元，现值约 7.26 元。

[读原文 · D1.2 · 风险中性概率与无套利定价 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sD1.2)

</details>

<details>
<summary><strong>D1.3 · 看涨看跌平价</strong>　换执行价能否发现看涨、看跌接反？</summary>

**核心公式**　C<sub>0</sub>−P<sub>0</sub> = S<sub>0</sub>−K / R

**直观理解**　同到期、同执行价 K 的欧式期权，买看涨卖看跌，到期净得股价减 K。无分红、无摩擦时等价于持股并借入 K 的现值。

**应用例子**　现价 100 元，零利率。执行价取 100 元时，两种期权同价，接反也能过测试。改成 110 元，看涨减看跌必须为 −10 元。

[读原文 · D1.3 · 看涨看跌平价 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sD1.3)

</details>

<details>
<summary><strong>D1.4 · 三状态与不完全市场</strong>　两种资产还能复制任意支付吗？</summary>

**核心公式**　ΔS<sub>i</sub>+BR = H<sub>i</sub>

**直观理解**　持有 Δ 股和现金 B，存款本息倍数为 R。三种终价对应的支付 H 若不共线，两项资产就无法精确复制。

**应用例子**　零利率，看涨执行价 100 元。2/3 股减 60 元可配平终价 90 和 120 元。若终价为 100 元，组合剩约 6.67 元，合约却付零。

[读原文 · D1.4 · 三状态与不完全市场 ↗](https://alan200107.github.io/quantitative-finance-done-right_zh/#sD1.4)

</details>

<details>
<summary><strong>D1.5 · 二叉树倒推与动态对冲</strong>　中途如何调仓？有手续费还成立吗？</summary>

**核心公式**　V<sub>t</sub> = (qV<sub>u</sub>+(1−q)V<sub>d</sub>) / R

**直观理解**　每个节点将下一期价值按风险中性权重加权折现，再重算持股。逐步倒推依赖中途能交易，额外费用会消耗复制资金。

**应用例子**　两期看涨，零利率，上涨权重 1/3。到期支付 44、8、0 元。向前倒推一步得 20 元与 8/3 元，今天的价值是 (20＋2×8/3)÷3≈8.44 元。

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
