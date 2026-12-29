"""项目 A · 行业月收益归因。完成四项检查后运行 python practice/factors.py。"""
import numpy as np
import pandas as pd


def design(data: pd.DataFrame, names: tuple[str, ...]):
    """返回浮点数组 X (n,p)、y (n,)。X 先放常数，再按 names 顺序放因子。"""
    # 提示：data[list(names)].to_numpy(dtype=float)，np.column_stack。
    # industry 是总收益，mkt_rf 已是超额收益。全程用小数。
    raise NotImplementedError("1. 构造 X、y")


def _basis(X):
    """OLS 和 HAC 共用。返回原 X 的左逆 P (p,n) 与正交基 U (n,p)。"""
    # 按列最大绝对值缩放，再用 np.linalg.svd(..., full_matrices=False)。
    # n <= p、非有限数、全零列或缩放后数值秩不足都抛 ValueError。
    # 秩阈值为 np.finfo(float).eps * max(n, p) * 最大奇异值。
    # 恢复原单位时将左逆的每行除以对应列的尺度。禁止对 X.T @ X 直接求逆。
    raise NotImplementedError("2a. 为两次计算准备稳定的左逆与正交基")


def ols(X, y):
    """返回 beta (p,)、resid (n,)、常规协方差矩阵 (p,p)。"""
    n, p = X.shape
    P, U = _basis(X)
    # 用 P 求系数、用 U 投影求残差，用 P @ P.T 构造常规协方差。
    raise NotImplementedError("2b. 拟合 OLS，估计常规协方差")


def hac_cov(X, resid, lag):
    """返回 Bartlett 权重的 HAC 协方差矩阵 (p,p)，不做小样本修正。"""
    n, p = X.shape
    if not isinstance(lag, (int, np.integer)) or not 0 <= lag < n:
        raise ValueError("lag 必须是 0 到 n-1 的整数")
    P, _ = _basis(X)
    # 在 P.T * resid[:, None] 上算各阶交叉乘积，勿再左右乘逆矩阵。
    # 单算零阶项，再让 k 从 1 到 lag，配对第 k 行起和倒数第 k 行之前的记录。
    raise NotImplementedError("3. 在同一组残差上计算 HAC")


def attribute(X, beta):
    """返回 (p,) 数组，第一项为月截距，其余为各因子对月均超额收益的贡献。"""
    # 提示：区分按列求均值、逐元素乘法和矩阵乘法。不要在此处四舍五入。
    raise NotImplementedError("4. 分解样本均值")


if __name__ == "__main__":
    from factor_data import report
    try:
        report(design, ols, hac_cov, attribute)
    except NotImplementedError as exc:
        raise SystemExit(f"待实现 · {exc}（编辑 practice/factors.py 后重试）") from None
