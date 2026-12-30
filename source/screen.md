**计时前。** 在新目录解压空白包。终端停在能看到 `practice/` 的目录，编辑器只开 `practice/quick.py`。保留题面和标准库，关闭搜索、补全助手、旧代码和答案。先遮住毛收益，倒计时 40 分钟。看过实现就标为复测。

**本场把截止 5 改为 6，另测截止 7。** 完整快照乱序到达。公开和收到都严格早于截止，取同股最高可见版本。胜率至少 60% 才买，缺信号跳过。买卖各付 1 bp，按全部机会平均。成交按输入顺序返回。

| 分钟 | 到点留下的证据 |
|---|---|
| 0–5 | 分别写下截止 6 和 7 的可见版本与成交名单。再看毛收益，各算一次按全部机会平均的净收益。 |
| 5–15 | 一遍扫描写 `visible`，保存两次完整快照，倒序再测。用截止 5 的 D4 测同刻公开，用截止 6 的 B2 测同刻收到。 |
| 15–25 | 写 `evaluate`，用手算数字作断言。试空信号和单边费率降至 0.25 bp，先预测再验。 |
| 25–35 | 在副本里只将 B2 第二版改为 95%。断言早期不变、后期确有响应。故意放宽收到时间的边界，记录首个失败，修复再跑。 |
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

把下列代码存为与 `practice/` 同级的 `screen_check.py`，在该目录运行 `python screen_check.py`。它检查自己写的函数。对照封卷前的断言，事后补写的测试不计分。

```python
from practice.quick import ROWS, OPPORTUNITIES, visible, evaluate

if not __debug__:
    raise SystemExit("验收需要断言，请取消 -O 或 PYTHONOPTIMIZE 后重试")

def replay(rows, t, fee=1):
    return evaluate(OPPORTUNITIES, visible(rows, t), fee)

six = {"A0": (1, 90), "B2": (1, 70), "C1": (2, 55), "D4": (2, 75)}
for order in (ROWS, ROWS[::-1]):
    assert visible(order, 6) == six
    assert visible(order, 7) == {**six, "B2": (2, 45)}
assert visible(ROWS, 5)["D4"] == (1, 60)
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
print("封卷核对通过。调试记录和口述仍需自评。")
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
