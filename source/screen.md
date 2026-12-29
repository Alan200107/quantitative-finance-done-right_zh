**计时前。** 解压空白包到新目录，只开 `practice/quick.py`。保留题面和标准库，关闭搜索、补全助手、旧代码和答案。先读输入，遮住毛收益。用手机倒计时 40 分钟。已看过实现就标为复测。

**本场把截止 5 改为 6，另测截止 7。** 完整快照乱序到达。公开和收到都严格早于截止，取同股最高可见版本。胜率至少 60% 才买，缺信号跳过。买卖各付 1 bp，按全部机会平均。成交按输入顺序返回。

| 分钟 | 到点留下的证据 |
|---|---|
| 0–5 | 纸上写两份可见版本与成交名单。再看毛收益，算两个净额。 |
| 5–15 | 一遍扫描写 `visible`，保存两次输出。倒序输入再测，确认同刻公开和同刻收到都不能提前用。 |
| 15–25 | 写 `evaluate`，用手算数字作断言。试空信号和单边费率降至 0.25 bp，先预测再验。 |
| 25–35 | 只将 B2 第二版改为 95%。断言早期不变、后期确有响应。故意放宽收到时间的边界，记录首个失败，修复再跑。 |
| 35–40 | 运行 `python practice/check_quick.py`。录音讲清时间、额外空间、费用分母和迟到旧版。40 分钟封存代码，未完成也停。 |

交付物是一份代码、自己的断言、一次失败与修复记录、60 秒录音。下方提示只在自测失败后使用。看提示后仍可完成练习，成绩标为辅助完成。

<details class="hint"><summary>已记录首个失败，查看提示 1</summary>

把 C1 的版本号与收到时刻分成两列。哪一列决定它能否参加比较，哪一列决定保留谁？

<details class="hint"><summary>改过仍失败，查看提示 2</summary>

用截止 6 单查 B2。把第二版的收到时刻写在不等式左边。再看 A0 是没有信号、没入选，还是已经成交。

<details class="hint"><summary>仍对不上，查看提示 3</summary>

分开打印每笔毛收益、两边费用和跳过时的零。核对名单后，用成交占比乘每笔成交平均净额复算。

</details>
</details>
</details>

<details class="grading"><summary>已封卷 · 核对独立测试和自评分表</summary>

从解压根目录打开 Python，运行下列核对。对照封卷前自己的断言，事后补写的测试不计分。

```python
from practice.quick import ROWS, OPPORTUNITIES, visible, evaluate

def replay(rows, t, fee=1):
    return evaluate(OPPORTUNITIES, visible(rows, t), fee)

assert visible(ROWS[::-1], 6) == visible(ROWS, 6)
assert visible(ROWS, 5)["D4"] == (1, 60)
assert visible(ROWS, 6)["B2"] == (1, 70)
assert replay(ROWS, 6) == (["B2", "D4", "A0"], -1.5)
assert replay(ROWS, 7) == (["D4", "A0"], -3.5)
assert replay(ROWS, 6, .25) == (["B2", "D4", "A0"], -.375)
assert replay(ROWS, 7, .25) == (["D4", "A0"], -2.75)
changed = [(a,v,p,r,95 if (a,v)==("B2",2) else x)
           for a,v,p,r,x in ROWS]
assert visible(changed, 6) == visible(ROWS, 6)
assert replay(changed, 6) == replay(ROWS, 6)
assert replay(changed, 7) == (["B2", "D4", "A0"], -1.5)
assert evaluate(OPPORTUNITIES, {}) == ([], 0)
```

截止 6，净额为 $(8-6-8)/4$。截止 7，B2 第二版才生效。降费每笔成交节省 1.5 bp，两次分别成交三笔和两笔。用字典处理 $n$ 条快照、$m$ 个机会和 $k$ 只可见证券，平均时间 $O(n+m)$，额外空间 $O(k)$，另计成交列表。若新版只含增量，不能直接丢弃旧版。

**后两列每格有证据得 1 分，空缺得 0 分。** 闭卷限时内总分至少 7/8，且正确性、时间隔离各得 2 分才通过。超时、看过提示或旧实现均单独记录。

| 维度与回查 | 第 1 分 | 第 2 分 |
|---|---|---|
| [正确性](#quick) | 两份名单、净额全对 | 变费与空信号均通过 |
| [时间隔离](#versions) | 两个同刻边界与乱序通过 | 早期不变且后期变化 |
| [调试](#panel3) | 自写断言抓住故意的错误 | 留下失败输入和修复后输出 |
| [解释](#coding1) | 说明时间和空间复杂度 | 解释分母与迟到旧版 |

按失分项回查，不重复计时。完成[四笔机会](#quick)就跳过等价的版本扫描题。后续[滚动均值](#coding2)和[多批误停](#coding3)仍要自己写。带上第一次失败记录参加[项目答辩](#interview)。

</details>

**计时只算一次。** 从快速任务的纸稿、版本扫描、核账、扰动和验收中分别扣 5、10、10、10、5 分钟。剩下 140 分钟用于原截止 5 的核对、补齐测试、打分和复盘。
