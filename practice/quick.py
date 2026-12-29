"""四笔机会的决策回放。全为教学模拟，只用 Python 标准库。

先在纸上预测截止 5 和 7 的结果，再补两个函数。
从仓库或解压根目录运行 python practice/check_quick.py。
"""

# 证券、版本号、公开时刻、系统收到时刻、预测胜率（整数百分数）。
# 各版都是完整快照。顺序不可靠，预先收到的版本须等到公开。
ROWS = [
    ("C1", 2, 2, 3, 55),
    ("B2", 2, 4, 6, 45),
    ("D4", 2, 5, 4, 75),
    ("A0", 1, 2, 5, 90),
    ("D4", 1, 2, 3, 60),
    ("B2", 1, 1, 2, 70),
    ("C1", 1, 1, 4, 90),
]

# 固定的机会名单及事后毛收益（bp）。两次回放的机会和价格相同。
OPPORTUNITIES = [("B2", 10), ("D4", -4), ("C1", 8), ("A0", -6)]


def visible(rows, cutoff):
    """返回 {证券: (版本号, 胜率百分数)}。

    公开与收到时刻都必须严格早于 cutoff。每只证券取可见版本中
    版本号最大的一个，无可见版本就不写入。每只证券的版本号唯一。
    """
    raise NotImplementedError("先补 visible，恢复决策时能看见的版本")


def evaluate(opportunities, snapshot, fee_bp=1):
    """返回 (成交证券列表, 每个机会的平均净收益 bp)。snapshot 由 visible 给出。

    机会列表非空。按输入顺序，胜率至少 60% 才等额做多，缺信号或
    未入选记零。只对成交收取买、卖各 fee_bp。事后毛收益仅用于记账。
    结果以全部机会为分母，不舍入。
    """
    raise NotImplementedError("再补 evaluate，把未成交机会一起计入")


if __name__ == "__main__":
    print("证券 版本 公开 收到 预测胜率(%)")
    for row in ROWS:
        print(*row)
    print("证券 事后毛收益(bp)")
    for opportunity in OPPORTUNITIES:
        print(*opportunity)
