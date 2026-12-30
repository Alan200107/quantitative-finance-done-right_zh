"""先写小表预期，再按题号验收，例如 python practice/check_coding.py --task 2。
四笔机会已验收可跳过题 1，分别用 --task 2 和 --task 3。三题都写完才运行全套。
"""


def revisions(rows, cutoff):
    """输入 (asset, published, received, version, value) 列表。仅两时间都严格
    早于 cutoff 的行可见。每资产取最高可见版本。返回 {asset: value}，无可见版本的资产不写入。
    同一资产版本唯一。期望 O(n) 时间。
    """
    raise NotImplementedError("题 1")


def trailing_mean(values, window):
    """返回等长列表。位置 t 仅用 t 前 window 项。缺完整窗口时填 None。
    输入为有限数，window 为正整数。用 O(n) 时间完成。
    """
    raise NotImplementedError("题 2")


def false_stop(p, batches):
    """稳定胜率 p。每批 20 笔独立，批间独立，命中至多 11 次就停止。
    返回 (单批触发概率, 前 batches 批至少一次触发概率)。
    """
    raise NotImplementedError("题 3")
