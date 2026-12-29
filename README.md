# Quant 求职实战

**[手机与桌面在线阅读](https://alan200107.github.io/quantitative-finance-done-right_zh/)**　·　[从数学基础开始](https://alan200107.github.io/quantitative-finance-done-right_zh/#ch0)　·　[按岗位查找重点](https://alan200107.github.io/quantitative-finance-done-right_zh/#roles)　·　[全书用时](https://alan200107.github.io/quantitative-finance-done-right_zh/#hours)

全书预计 **75 小时**，另留 5 小时给难题和调试。包含[第 0 章数学基础](chapters/00.md)、8 章量化研究、5 章岗位专题，以及全部练习、周报和三个模拟项目。

手机浏览器可以将首页添加到主屏幕。也可以[下载单文件 HTML](https://github.com/Alan200107/quantitative-finance-done-right_zh/raw/refs/heads/main/index.html)，保存后用现代浏览器离线打开。正文、公式、交互实验、数据与参考代码都在文件里。

## 学完全书需要多久

| 内容 | 预计用时 | 学到什么程度 |
|---|---:|---|
| 数学基础 | 5 h | 10 个例子和 10 道经典题 |
| 8 章研究主线 | 24 h | 手算、建模、实现与回测 |
| 5 章岗位专题 | 15 h | 包含 ML、交易做市与期权复制 |
| 周报与三个项目 | 24 h | 周报 2 h，选股 10 h，做市 6 h，模型可靠性 6 h |
| 白板题、面试、复习 | 7 h | 概率题 2 h，项目汇报 2 h，错题和仓库复现 3 h |

按已会基本 Python 估算。13 章实战内容平均每章 3 小时，已计入所有推导、39 道诊断题、13 个交互实验、13 份代码、26 道变式和 13 组面试追问。可在[阅读器](https://alan200107.github.io/quantitative-finance-done-right_zh/#method)查看练法。

网页版、Markdown 和独立示例里的相同内容只学一次。项目用现成的模拟程序，读懂代码、运行、独立核算关键数字并写出判断。若要另写一套完整回测框架，请另计开发时间。

## 先试一份工作

> 同事用 104 个交易日算出 100 笔滚动五日损益，认为平均收益的区间下限高于零，打算申请模拟跟踪。请在 45 分钟内复核这份周报。

领取[任务单](projects/audit/任务单.md)和[模拟数据](projects/audit/daily_pnl.csv)，独立写下判断。再对照[第 4 章](chapters/core04.md)和[参考实现](projects/audit/参考实现.py)，查清哪一天的损益被算了几次。

## 研究主线

每章围绕一项工作，提供手算、Python 示例、可调参数的实验、诊断题、两道变式和面试追问。阅读器统计全书 75 个小节的进度。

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
| 交易与做市 | [T1 订单簿与排队](chapters/T1.md) · [T2 成交信息与库存](chapters/T2.md) → 项目 B | 7、21 → T1，2、27 → T2 |
| 衍生品定价 | [D1 期权复制](chapters/D1.md) → 核对支付表与报价 | 28 |

## 阅读记录

在同一浏览器中点「继续学习」回到上次阅读位置。按 `/` 或 `⌘ K`、`Ctrl K` 搜索。左右方向键在当前路线中翻章。「我的复习」可以导出错题、收藏、交付草稿与计划。

旧网页版章号与小节书签会转到相应主题。合并章节的笔记按原章号拼接，复习取最早日期，答题记录只迁移新版保留的题目。旧版记录仍保留在原浏览器中。[查阅上一版完整目录与源码](https://github.com/Alan200107/quantitative-finance-done-right_zh/tree/997f42dd4ef61527fe839fa41cc741f44638f9f1)。

## 三个作品集项目

| 项目 | 交付与复核 |
|---|---|
| [A · 选股信号](projects/A.py) | 从模拟行情重建 20 日动量，比较控制行业前后的排序、净收益与不确定性。复核现金、仓位漂移、费用和负对照。[默认结果](source/resultA.md) |
| [B · 做市回放](projects/B.py) | 在相同外部事件下比较四种报价方案。检查逆向选择、库存峰值、最终平仓和逐笔现金守恒。[默认结果](source/resultB.md) |
| [C · 模型可靠性](projects/C.py) | 在独立的模拟面板上做时序切分、特征消融、同覆盖率比较，并在标签成熟后触发回退。[默认结果](source/resultC.md) |

项目与章节示例使用 Python 3.10 及以上版本的标准库。以下命令从仓库根目录执行。项目写入当前目录下的 `results_A`、`results_B`、`results_C`，再次运行会更新同名输出。可从各自的 `decision.md` 开始检查。

```sh
python3 examples/core01.py
python3 projects/audit/参考实现.py
python3 projects/A.py --dev  # 仅生成开发期数据，写入 results_A_dev/
python3 projects/A.py        # 锁定方案后查看测试期结果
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
