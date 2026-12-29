"""项目 A · 参考实现。运行 python practice/answers/factors.py [月收益 CSV]。"""
import numpy as np
import pandas as pd


def design(data: pd.DataFrame, names: tuple[str, ...]):
    factors = data[list(names)].to_numpy(dtype=float)
    X = np.column_stack((np.ones(len(data)), factors))
    y = (data["industry"] - data["rf"]).to_numpy(dtype=float)
    return X, y


def _basis(X):
    """列缩放后的薄 SVD。返回原设计的左逆 P 和列空间正交基 U。"""
    X = np.asarray(X, dtype=float)
    n, p = X.shape
    if n <= p or not p or not np.isfinite(X).all():
        raise ValueError("需要有限的设计矩阵和正残差自由度")
    scale = np.max(np.abs(X), axis=0)
    if np.any(scale == 0):
        raise ValueError("设计矩阵含全零列")
    U, s, Vt = np.linalg.svd(X / scale, full_matrices=False)
    if s[-1] <= np.finfo(float).eps * max(n, p) * s[0]:
        raise ValueError("列缩放后数值秩不足，不能分别估计这些暴露")
    P = ((Vt.T / s) @ U.T) / scale[:, None]
    return P, U


def ols(X, y):
    n, p = X.shape
    P, U = _basis(X)
    beta = P @ y
    # 先投影，避免重新相加两个很大而异号的因子贡献。
    resid = y - U @ (U.T @ y)
    sigma2 = (resid @ resid) / (n - p)
    return beta, resid, sigma2 * (P @ P.T)


def hac_cov(X, resid, lag):
    n, p = X.shape
    if not isinstance(lag, (int, np.integer)) or not 0 <= lag < n:
        raise ValueError("lag 必须是 0 到 n-1 的整数")
    P, _ = _basis(X)
    influence = P.T * resid[:, None]
    # 两端补零的窗口和。相隔 k 个月的两行在 lag+1-k 个窗口中同时出现。
    sums = np.zeros((n + lag, p))
    for offset in range(lag + 1):
        sums[offset:offset+n] += influence
    return (sums.T @ sums) / (lag + 1)


def attribute(X, beta):
    return X.mean(axis=0) * beta


if __name__ == "__main__":
    import sys
    from pathlib import Path

    if Path(__file__).parent.name == "answers":
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from factor_data import report
    report(design, ols, hac_cov, attribute)
