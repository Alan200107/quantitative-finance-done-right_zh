"""项目 A · 行业月收益归因。填完四个函数后运行 python practice/factors.py。"""
import numpy as np
import pandas as pd


def design(data: pd.DataFrame, names: tuple[str, ...]):
    """返回浮点数组 X (n,p)、y (n,)。X 先放常数，再按 names 顺序放因子。"""
    # 提示：data[list(names)].to_numpy(dtype=float)，np.column_stack。
    # industry 是总收益，mkt_rf 已是超额收益。全程用小数。
    raise NotImplementedError("1. 构造 X、y")


def ols(X, y):
    """返回 beta (p,)、resid (n,)、常规协方差矩阵 (p,p)。"""
    n, p = X.shape
    # 用 np.linalg.lstsq 求系数与秩。n <= p 或秩不足时抛出 ValueError。
    # 提示：resid 要逐月计算。用 @ 做矩阵乘法，.T 转置。
    raise NotImplementedError("2. 拟合 OLS，估计常规协方差")


def hac_cov(X, resid, lag):
    """返回 Bartlett 权重的 HAC 协方差矩阵 (p,p)，不做小样本修正。"""
    n, p = X.shape
    if not isinstance(lag, (int, np.integer)) or not 0 <= lag < n:
        raise ValueError("lag 必须是 0 到 n-1 的整数")
    # 提示：resid[:, None] 把残差变成 (n,1)。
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
