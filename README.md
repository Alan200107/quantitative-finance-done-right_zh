# Quant 求职实战

**[手机与桌面在线阅读](https://alan200107.github.io/quantitative-finance-done-right_zh/)**　·　[从数学基础开始](https://alan200107.github.io/quantitative-finance-done-right_zh/#ch0)　·　[按岗位查找重点](https://alan200107.github.io/quantitative-finance-done-right_zh/#roles)　·　[全书用时](https://alan200107.github.io/quantitative-finance-done-right_zh/#hours)

预计 **50–76 小时** 学完。包含[第 0 章数学基础](chapters/00.md)、8 章量化研究、5 章岗位专题，以及全部练习、周报和三个模拟项目。

手机浏览器可以将首页添加到主屏幕。也可以[下载单文件 HTML](https://github.com/Alan200107/quantitative-finance-done-right_zh/raw/refs/heads/main/index.html)，保存后用现代浏览器离线打开。正文、公式、交互实验、数据与参考代码都在文件里。

## 学完全书需要多久

按能用 Python 读写表格、学过概率和线性代数、首次接触量化估算。一般进度约 50 小时，需要重读推导和返工时约 76 小时。估计来自[逐章任务分解](https://alan200107.github.io/quantitative-finance-done-right_zh/#hours)，尚无读者计时数据。

| 内容 | 小时 | 怎样算完成 |
|---|---:|---|
| 环境与 14 章 | 32–48 | 含全部例题、推导、39 道诊断、36 道章节练习、13 个实验、13 份代码、章末口述与第 4 章周报 |
| A 选股 | 6.5–10 | 配对 63 个持有期，用两种基准复核同一结论 |
| B 做市 | 3–4.5 | 独立算清仓现金，区分限额和报价的影响 |
| C 模型可靠性 | 2.5–4 | 复算提前暂停漏掉的两笔交易 |
| 白板、面试、复习与复现 | 6–9.5 | 三道白板题、三轮项目追问、简历、订正和干净目录重跑 |

项目共新增 **12–18.5 小时**。沿用章内的开发期账本、做市成交和模型监控记录，连准备工作约 14.75–23 小时。详见[项目用时明细](https://alan200107.github.io/quantitative-finance-done-right_zh/#method)。读懂模拟程序后，自己实现关键计算并核对数字。若需补学 Python 或从零开发三个模拟器，另计时间。

### 这一版省掉了哪些工作

用同一口径回算，[上一版](https://github.com/Alan200107/quantitative-finance-done-right_zh/tree/c54d3d83bd5271b52ce23e64c62621de88c5059e)逐项完成约需 **53–81 小时**。下表估算少做一次手算、编程、排错或整理能节省的时间。已经自行合并过旧版练习的读者，节省的时间会更少。

| 原任务 | 现在做什么 | 估计节省（分钟） |
|---|---|---:|
| 周报与第 4 章分别手算、写程序 | 共用一份七天小表和同一个程序，写三句评审意见 | 30–60 |
| 多章重新制表并单独交报告 | 保留计算结果，用同一份记录练口述和项目面试 | 45–75 |
| A 三套账本、三种分块长度、重复四股手算 | 两套账本、预先固定四期分块。费用翻倍和打乱得分由程序检查 | 60–90 |
| B 三个场景各跑四种策略 | 同一批事件配对比较四种策略，用另一随机种子的反例检查结论 | 30–45 |
| C 核对 34 行指标和 6 行校准 | 保留 11 行指标和 2 行校准，集中查验标签何时可用 | 15–30 |
| **合计** | | **180–300** |

网页、Markdown 与独立 Python 文件中重复的教学内容只学一遍。所有章节和三个项目都计入总量。

## 先试一份工作

> 同事用 104 个交易日算出 100 笔滚动五日损益，认为平均收益的区间下限高于零，打算申请模拟跟踪。请在 45 分钟内复核这份周报。

领取[任务单](projects/audit/任务单.md)和[模拟数据](projects/audit/daily_pnl.csv)，独立写下判断。再对照[第 4 章](chapters/core04.md)和[参考实现](examples/core04.py)，查清哪一天的损益被算了几次。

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

项目与章节示例使用 Python 3.10 及以上版本的标准库。以下命令从仓库根目录执行。项目写入当前目录下的 `results_A`、`results_B`、`results_C`，再次运行会更新同名输出。先自己算一次，再用各自的 `decision.md` 对照。

```sh
python3 examples/core01.py
python3 examples/core04.py projects/audit/daily_pnl.csv
python3 projects/A.py --dev  # 仅生成开发期数据，写入 results_A_dev/
python3 projects/A.py        # 锁定方案后查看测试期结果
python3 projects/C.py        # 在 M1 首次生成，供 M2 与 C 复用
python3 projects/B.py        # 在 T2 首次生成，供 B 复用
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
