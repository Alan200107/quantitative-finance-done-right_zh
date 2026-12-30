# Quant 求职实战

**[在线阅读](https://alan200107.github.io/quantitative-finance-done-right_zh/)** · **[全书思维导图](https://alan200107.github.io/quantitative-finance-done-right_zh/#map)** · [学习顺序](https://alan200107.github.io/quantitative-finance-done-right_zh/#first) · [逐项学时](https://alan200107.github.io/quantitative-finance-done-right_zh/#hours) · [环境和空白包](https://alan200107.github.io/quantitative-finance-done-right_zh/#setup) · [数学诊断](https://alan200107.github.io/quantitative-finance-done-right_zh/#diagnosis)

面向 Quantitative Researcher 与 Quant ML Researcher。先写下预判，拿空白任务自己实现，再用另一种算法或纸笔验算。最后合上代码，用一分钟讲清楚结论、反例和还缺的证据。教材的答案与 AI 生成参考实现分别折叠。

[![Quant 求职实战思维导图，点击打开交互版](assets/map-preview.svg)](https://alan200107.github.io/quantitative-finance-done-right_zh/#map)

点击上图，从总标题沿分支逐层展开。再点同一个箭头收起。点击正文或实作概念，就能在导图中查看核心公式、直观理解与算例。用卡片底部的左右箭头连续复习同组概念，点「读原文」查看推导与练习。点 × 或按 Esc 收起。按概念查找时也可用教材搜索。手机可拖动、双指缩放。也可以在 GitHub [逐级展开文字版导图](MINDMAP.md)。

**[第一周 12 小时](https://alan200107.github.io/quantitative-finance-done-right_zh/#fast)** · **[40 分钟闭卷模拟与自评](https://alan200107.github.io/quantitative-finance-done-right_zh/#screen)** · **[四笔机会的小交付](https://alan200107.github.io/quantitative-finance-done-right_zh/#quick)** · **[随机午读](https://alan200107.github.io/quantitative-finance-done-right_zh/#lunch)**

- 只有几分钟，抽取一个原有短例，先口算再看正文。12 节均有先修提示，收藏和已读沿用原地址。
- 有 15–30 分钟，做快速路线中的一个动作。9 小时分段练习覆盖概率、时点、配对、回归和时序。
- 有电脑，用 3 小时完成[小交付](practice/quick.md)。其中 40 分钟用于一次闭卷尝试，按正确性、时间隔离、调试和解释自评。用余下 140 分钟补测与复盘。从 [11 行输入与两个空白函数](practice/quick.py)开始，运行 `python practice/check_quick.py` 验收。只需标准库。把预测、费用账本和未来扰动的失败记录留在本地。

快速路线计入 79 小时。通过跨书小测后，仅免重复的配对或优化推导。小交付代替现场编程第一题，并复用第 1、2 章与纠错时间。按预算衔接还剩约 67 小时，必须完成实际面板、逐折训练与监控。

## 主线约 79 小时

按已经会写基本 Python、首次独立做量化研究估算。包括 Python 补习、安装、调试、两份简报、错题和复跑。以下预算未经学员实测。数学需要全面补习或初次学 Python 时，可能超过 80 小时。

| 必学 | 小时 | 怎样算完成 |
|---|---:|---|
| [环境](https://alan200107.github.io/quantitative-finance-done-right_zh/#setup)、[数学诊断](https://alan200107.github.io/quantitative-finance-done-right_zh/#diagnosis)、[Python 补习](https://alan200107.github.io/quantitative-finance-done-right_zh/#basics) | 4.5 | 各 1.5 小时。四道题按错因回查第 0 章，写三段表格处理代码 |
| [研究 1–8](https://alan200107.github.io/quantitative-finance-done-right_zh/#method) | 28 | 含第 4 章周报、手算、交互实验与章末练习 |
| [时点面板](https://alan200107.github.io/quantitative-finance-done-right_zh/#panel)与[执行成本](https://alan200107.github.io/quantitative-finance-done-right_zh/#execution) | 4 | 3 小时做财报版本、延迟行情和未来扰动，1 小时算未成交成本 |
| [A 的模拟账本](https://alan200107.github.io/quantitative-finance-done-right_zh/#pair) | 10 | 按日历对齐 63 期、净差、换手和回撤，做断档反例 |
| [A 的月度归因](https://alan200107.github.io/quantitative-finance-done-right_zh/#factors) | 4.5 | OLS、HAC 与收益分解 4 小时，[真实月表](https://alan200107.github.io/quantitative-finance-done-right_zh/#data)取数与核对 0.5 小时 |
| M1、[逐折训练](https://alan200107.github.io/quantitative-finance-done-right_zh/#train)、M2 | 8.5 | 分别 2.5、3、3 小时。控制成本与覆盖率，分开报告开发和留出结果 |
| [C 的模型监控](https://alan200107.github.io/quantitative-finance-done-right_zh/#monitor) | 7 | 校准、标签成熟、首次可停日、误停和漏报损失 |
| [白板](https://alan200107.github.io/quantitative-finance-done-right_zh/#board)、[现场编程](https://alan200107.github.io/quantitative-finance-done-right_zh/#coding)、[答辩](https://alan200107.github.io/quantitative-finance-done-right_zh/#interview)、[复现](https://alan200107.github.io/quantitative-finance-done-right_zh/#review) | 12.5 | 分别 1.5、3、3、5 小时，最后在干净目录重跑 |

**选读另计 16 小时。** 补完[第 0 章](chapters/00.md)另加 2.5 小时，T1 排队 2.75 小时，T2 做市 3 小时，B 回放 4.5 小时，D1 期权 3.25 小时。必学和选读全做约 **95 小时**。同一案例的网页、Markdown 和脚本只学一次。

## 从空白文件开始

手机下载或[离线保存单文件 HTML](https://github.com/Alan200107/quantitative-finance-done-right_zh/raw/refs/heads/main/index.html)，读题并写预判。换到电脑后下载一次[空白包](https://alan200107.github.io/quantitative-finance-done-right_zh/#setup)或使用本仓库。Python 练习需另装依赖。解压后从含 `requirements.txt` 的目录运行。

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python practice/check_basics.py
```

第一次运行会提示「待实现」并以非零状态退出。只改 `practice/` 下对应的学生文件。首次安装需要联网或本地安装包，已有依赖时直接激活原环境。下表命令在同时含 `practice/` 和 `requirements.txt` 的目录逐项运行。参考包另解压，切到它的根目录，在同一检查命令末尾加 `--reference`。不加参数仍检查学生文件。

| 入口 | 运行方法 |
|---|---|
| [前 20 分钟](https://alan200107.github.io/quantitative-finance-done-right_zh/#diagnosis) | 先算回本、选盒，下一段再做复制样本和组合约束。无需电脑 |
| [闭卷模拟](https://alan200107.github.io/quantitative-finance-done-right_zh/#screen)与[四笔机会](https://alan200107.github.io/quantitative-finance-done-right_zh/#quick) | 只需标准库。写 `practice/quick.py`，运行 `python practice/check_quick.py`。封卷后按网页另存并运行 `python screen_check.py`。余下 140 分钟沿用原文件 |
| [面板](https://alan200107.github.io/quantitative-finance-done-right_zh/#panel) | `python practice/check_panel.py`。乱序变式另加 `--versions`。接开发行情时按网页另存 `A.py`，练习包内没有项目脚本 |
| [归因](https://alan200107.github.io/quantitative-finance-done-right_zh/#factors) | `python practice/check_factors.py`。默认用合成月表，离线可做 |
| [训练](https://alan200107.github.io/quantitative-finance-done-right_zh/#train) | `python practice/check_train.py`。先看开发期，冻结方案后才加 `--test` |
| [监控](https://alan200107.github.io/quantitative-finance-done-right_zh/#monitor) | `python practice/check_monitor.py`。使用冻结预报，单独计算校准、暂停日与误停损失 |

| 任务 | 可复用 | 自己完成 |
|---|---|---|
| [面板](practice/panel.md) | A 的开发行情、带时戳的小表 | 严格向后匹配、分组 shift 和滚动窗、泄漏测试 |
| [A 账本](practice/pair.md) | A 的生成器与分块区间函数 | 按交易日配对、核费、算回撤与基准差，给出是否通过的判断 |
| [A 归因](practice/factors.md) | [合成月表](practice/factor_data.py)和[取数脚本](practice/fetch_french.py) | 自写矩阵、回归、HAC 协方差及分项归因，用独立实现核对 |
| [实际训练](practice/train.md) | 模拟机会、折叠日期和打分接口 | 逻辑回归、交互项与浅树逐折重训，同费率评估，先锁定再加 `--test` |
| [C 监控](practice/monitor.md) | 冻结预报和配对场景 | 按成熟日校准、回放停机、复算损失，说明决策边界 |
| [现场编程](practice/coding.md) | 函数签名和测试 | 版本选择、滚动均值和多批误停概率 |

[真实数据练习](https://alan200107.github.io/quantitative-finance-done-right_zh/#data)仅使用 [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/Ken.French/data_library.html) 的美国五行业和三因子月表，在本地做学术式分析。先阅读来源的使用条件。运行 `python practice/fetch_french.py` 生成 2010–2024 年月表与版本记录。请勿再分发数据。网络受限可按说明载入本地 ZIP，或只完成合成样本并明确记录缺项。项目 A 的五日模拟交易与真实行业月度归因分开评估。

## 先试一份工作

> 同事用 104 个交易日算出 100 笔滚动五日损益，认为平均收益的区间下限高于零，打算申请模拟跟踪。请在 45 分钟内复核这份周报。

领取[任务单](projects/audit/任务单.md)和[模拟数据](projects/audit/daily_pnl.csv)，独立写下判断。再对照[第 4 章](chapters/core04.md)和[参考实现](examples/core04.py)，查清哪一天的损益被算了几次。

## 研究主线

每章围绕一项工作，提供手算、Python 示例、可调参数的实验、诊断题、两道变式和面试追问。阅读器分别记录 75 个正文小节与 24 个实作小节。

| 章节 | 能交给同事复核的结果 | 对应旧章 |
|---|---|---|
| [01 交易决策](chapters/core01.md) | 逐笔净额，以及只做部分机会和全部空仓的对照 | 1、3 |
| [02 数据与时间切分](chapters/core02.md) | 历史版本查询、滚动切分和时间泄漏测试 | 17、18 |
| [03 行业内选股](chapters/core03.md) | 同一张四股表上的排名、回归和持仓 | 13、19 |
| [04 模型比较与统计误差](chapters/core04.md) | 同日差值和修正重叠后的区间 | 10、11 |
| [05 多次尝试与盲测](chapters/core05.md) | 试验记录和事前冻结的评估方案 | 12、24 的盲测部分 |
| [06 价差与波动](chapters/core06.md) | 逐期预测和参数失效检查 | 15、16 |
| [07 分散化与仓位](chapters/core07.md) | 风险贡献、持仓限制及换手 | 8、20 |
| [08 成本与回撤](chapters/core08.md) | 可从成交记录还原的净值与回撤 | 22、23 |

原 4、5、6 章浓缩为[三道概率白板题](source/board.md)。原 24 章的对账与答辩放入[项目 A 评审清单](source/audit.md)和[项目追问](source/interview.md)。

## 岗位专题

| 方向 | 内容与交付 | 对应旧章 |
|---|---|---|
| 量化机器学习 | [M1 基准与交互](chapters/M1.md) · [M2 校准与回退](chapters/M2.md) → 项目 C | 14、25 → M1，9、26 → M2 |
| 选读 · 交易与做市 | [T1 订单簿与排队](chapters/T1.md) · [T2 成交信息与库存](chapters/T2.md) → 项目 B | 7、21 → T1，2、27 → T2 |
| 选读 · 衍生品定价 | [D1 期权复制](chapters/D1.md) → 核对支付表与报价 | 28 |

## 阅读记录

在同一浏览器中点「继续学习」回到上次阅读位置。按 `/` 或 `⌘ K`、`Ctrl K` 搜索。左右方向键在当前路线中翻章。[我的复习](https://alan200107.github.io/quantitative-finance-done-right_zh/#review)可导出带时间的 Markdown，含续读位置、勾选、错题、收藏、草稿与计划。网页、离线 HTML 和其他设备的记录各自独立。换设备前分别导出并保留各份，文件可查阅，不能自动导入进度。若另一标签页更新了记录，先导出本页再刷新。

当前 75 个正文小节沿用原地址。早期 28 章按[原章号与小节映射](source/legacy.json)自动跳转，每串六位数字依次表示原六节的目标节号。例如 `#s2.1.2` 转至 `#sT2.1`，`#sT2.4` 保持原位。进度首次从 `quantzh.reader.2` 或更早的 `.1` 复制到 `.3`，旧记录不改写。合并章节的笔记按原章号拼接，复习取最早日期，答题记录只迁移新版保留的题目。旧版记录仍保留在原浏览器中。[查阅上一版完整目录与源码](https://github.com/Alan200107/quantitative-finance-done-right_zh/tree/997f42dd4ef61527fe839fa41cc741f44638f9f1)。

旧记录没有教材版本。[我的复习](https://alan200107.github.io/quantitative-finance-done-right_zh/#review)会把已勾选且题面或验收要求有变的小节单列为「旧版已读 · 待复测」。在原小节末尾确认后再计入已读。已用新版验过的可直接确认。代码示例更新和乱序选做题仅供回查。笔记、自评分、收藏、诊断答案和复习日期保留。

## 三个项目的基准脚本

| 项目 | 交付与复核 |
|---|---|
| [A · 选股信号](projects/A.py) | 从模拟行情重建 20 日动量，比较控制行业前后的排序、净收益与不确定性。复核现金、仓位漂移、费用和负对照。[默认结果](source/resultA.md) |
| [B · 做市回放（选读）](projects/B.py) | 在相同外部事件下比较四种报价方案。检查逆向选择、库存峰值、最终平仓和逐笔现金守恒。[默认结果](source/resultB.md) |
| [C · 模型可靠性](projects/C.py) | 在独立的模拟面板上做时序切分、特征消融、同覆盖率比较，并在标签成熟后触发回退。[默认结果](source/resultC.md) |

项目与章节示例使用 Python 3.10 及以上版本的标准库。以下命令从仓库根目录执行。项目写入当前目录下的 `results_A`、`results_B`、`results_C`，再次运行会更新同名输出。先自己算一次，再用各自的 `decision.md` 对照。

```sh
python3 examples/core01.py
python3 examples/core04.py projects/audit/daily_pnl.csv
python3 projects/A.py --dev  # 仅生成开发期数据，写入 results_A_dev/
python3 projects/A.py        # 锁定方案后查看测试期结果
python3 projects/C.py        # 在训练练习第 3 节锁定候选后再生成，供 M1、M2 与 C 复用
python3 projects/B.py        # 在 T2 首次生成，供 B 复用
```

上述三个脚本使用模拟数据。C.py 是单次切分基准，四折训练后重拟合的概率不同。读过旧答案后再次运行属于复现。两版结果都无法证明实盘有效。笔记、进度与复习时间仅在当前浏览器本地保存。浏览器可能限制本地文件的存储，重要记录请及时导出。个人报告不应加入公开仓库。

## 构建和测试

独立练习、检查器和参考解位于 `practice/`。正文位于 `chapters/`，教学结构、题库与项目说明位于 `source/`，页面和实验位于 `assets/`。改正文中的 Python 代码块后重新构建，自动更新 `examples/` 和 `index.html`。`build.py` 与 `mindmap.py` 按原小节编号匹配 `source/map.json` 的概念和 `source/review/` 中的 99 张复习卡，同步生成网页导图和 `MINDMAP.md`。公式由 Pandoc 编译为 MathML。开发环境使用 Python 3.14、Pandoc 3.10、Node.js 24。

```sh
python3 build.py
python3 build.py --check
python3 tests/check.py --dev
node tests/labs.cjs
.venv/bin/python tests/practice.py --dev  # 从网页解包，检查八组学生入口与参考入口
```

两条 Python 验收命令加 `--dev` 时只用开发数据和自造反例。去掉它们的 `--dev` 会生成 A、C 的模拟留出期结果，仅用于锁定方案后的完整复现。

可选浏览器测试依赖 Playwright 和 Chromium。已有本地 Chrome 时，可用环境变量 `CHROME_PATH` 指定可执行文件。运行 `node tests/browser.cjs` 以离线检查桌面和手机宽度、全书导航、实验、作答记录和文件下载。运行 `node tests/map.cjs` 检查思维导图的分支和跳转。
