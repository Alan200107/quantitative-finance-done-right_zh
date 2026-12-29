# Quant 求职实战

一本面向量化研究、量化机器学习与交易岗位的中文教材。全书 29 章、178 个小节。[第 0 章 · 数学基础](chapters/00.md) 附 10 道经典课后题。其余 7 篇、28 章配有 84 道诊断题、56 道带提示和解答的变式练习、28 个交互实验、28 份 Python 示例和 3 个完整模拟项目。

**[在线阅读《Quant 求职实战》](https://alan200107.github.io/quantitative-finance-done-right_zh/)**　·　[第 0 章 · 数学基础](https://alan200107.github.io/quantitative-finance-done-right_zh/#ch0)　·　[12 周学习安排](https://alan200107.github.io/quantitative-finance-done-right_zh/#weeks)

用手机浏览器打开后，可以把首页添加到主屏幕。下次用同一浏览器打开，点「继续学习」回到上次打开的章节。

**[下载单文件 HTML](https://github.com/Alan200107/quantitative-finance-done-right_zh/raw/refs/heads/main/index.html)**，保存后用现代浏览器打开。正文、公式、实验、数据与参考程序都在文件里，阅读时无需联网。也可以直接在下方按章阅读 Markdown。

## 先试一份工作

> 同事把 104 个交易日整理成了 100 笔滚动五日损益。他认为误差区间的下限高于零，打算申请模拟跟踪。你有 45 分钟复核这份周报。

领取[任务单](projects/audit/任务单.md)和[模拟数据](projects/audit/daily_pnl.csv)，先独立完成。再看[第 11 章](chapters/11.md)的两种手算与[参考实现](projects/audit/参考实现.py)。从一张七天小表就能找到问题所在。

第 1 至 28 章从岗位任务和交付要求开始。先做三道诊断，再用小表找规律、用数学解释条件、通过代码验算。改变一个条件试试结论是否还成立。最后写下给同事的意见，核对交付示范，尝试用英文回答追问。

## 章节导航

[第 0 章 · 量化研究需要的数学基础](chapters/00.md) 用 10 个手算例子复习收益与复利、概率与期望、统计误差、线性代数、微积分与优化。HTML 版可分别展开每道课后题的提示和解答，也可以从后续章节的先修栏返回对应概念。

| 篇 | 四项任务 |
|---|---|
| 一　交易与概率 | [01 胜率与盈亏](chapters/01.md) · [02 成交后的贝叶斯更新](chapters/02.md) · [03 条件期望与空仓](chapters/03.md) · [04 最优报价](chapters/04.md) |
| 二　路径与风险 | [05 报警等待](chapters/05.md) · [06 停时与公平游戏](chapters/06.md) · [07 挂单成交](chapters/07.md) · [08 共同风险](chapters/08.md) |
| 三　统计证据 | [09 小样本收缩](chapters/09.md) · [10 配对比较](chapters/10.md) · [11 重叠收益](chapters/11.md) · [12 多重检验](chapters/12.md) |
| 四　回归与时序 | [13 行业中性化](chapters/13.md) · [14 高维回归](chapters/14.md) · [15 价差预测](chapters/15.md) · [16 波动预测](chapters/16.md) |
| 五　数据与持仓 | [17 当时可见的数据](chapters/17.md) · [18 滚动验证](chapters/18.md) · [19 因子排序](chapters/19.md) · [20 组合约束](chapters/20.md) |
| 六　成交与回测 | [21 订单簿撮合](chapters/21.md) · [22 换手与成本](chapters/22.md) · [23 回撤与风险](chapters/23.md) · [24 项目评审](chapters/24.md) |
| 七　岗位专项 | [25 模型升级](chapters/25.md) · [26 可靠性与回退](chapters/26.md) · [27 做市与库存](chapters/27.md) · [28 期权复制](chapters/28.md) |

HTML 版的「学习路线」包含首轮 12 项、分岗位选读和 12 周安排。「练习与面试」可按章进入经典题、代码、实验与面试。「我的复习」汇总错题、收藏、草稿和复习计划。按 `/` 或 `⌘ K`、`Ctrl K` 搜索小节。章节内可用左右方向键换章。

## 三个作品集项目

| 项目 | 交付与复核 |
|---|---|
| [A · 选股信号](projects/A.py) | 从模拟行情重建 20 日动量，比较控制行业前后的排序、净收益与不确定性。复核现金、仓位漂移、费用和负对照。[默认结果](source/resultA.md) |
| [B · 做市回放](projects/B.py) | 在相同外部事件下比较四种报价方案。检查逆向选择、库存峰值、最终平仓和逐笔现金守恒。[默认结果](source/resultB.md) |
| [C · 模型可靠性](projects/C.py) | 在独立的模拟面板上做时序切分、特征消融、同覆盖率比较，并在标签成熟后触发回退。[默认结果](source/resultC.md) |

项目与章节示例只需 Python 3 标准库。以下命令从仓库根目录执行。项目写入当前目录下的 `results_A`、`results_B`、`results_C`，再次运行会更新同名输出。可从各自的 `decision.md` 开始检查。

```sh
python3 examples/01.py
python3 projects/audit/参考实现.py
python3 projects/A.py
python3 projects/B.py
python3 projects/C.py
```

所有任务和数据均为教学模拟，结果用于演练工作流程，不能据此推断真实市场表现。笔记、进度与复习时间仅在当前浏览器本地保存。浏览器可能限制本地文件的存储，重要记录请及时导出。个人报告不应加入公开仓库。

## 构建和测试

正文位于 `chapters/`，教学结构、题库与项目说明位于 `source/`，页面和实验位于 `assets/`。改正文中的 Python 代码块后重新构建，自动更新 `examples/` 和 `index.html`。公式由 Pandoc 编译为 MathML。开发环境使用 Python 3.14、Pandoc 3.10、Node.js 24。

```sh
python3 build.py
python3 build.py --check
python3 tests/check.py
node tests/labs.cjs
```

可选浏览器测试依赖 Playwright 和 Chromium。已有本地 Chrome 时，可用环境变量 `CHROME_PATH` 指定可执行文件。运行 `node tests/browser.cjs` 以离线检查桌面和手机宽度、全书导航、实验、作答记录和文件下载。
