"""项目 A · 参考实现。运行 python practice/answers/factors.py [月收益 CSV]。"""
import numpy as np
import pandas as pd


def design(data: pd.DataFrame, names: tuple[str, ...]):
    factors = data[list(names)].to_numpy(dtype=float)
    X = np.column_stack((np.ones(len(data)), factors))
    y = (data["industry"] - data["rf"]).to_numpy(dtype=float)
    return X, y


def ols(X, y):
    n, p = X.shape
    beta, _, rank, _ = np.linalg.lstsq(X, y, rcond=None)
    if n <= p or rank < p:
        raise ValueError("自由度不足或因子共线")
    resid = y - X @ beta
    sigma2 = (resid @ resid) / (n - p)
    return beta, resid, sigma2 * np.linalg.inv(X.T @ X)


def hac_cov(X, resid, lag):
    n, p = X.shape
    if not isinstance(lag, (int, np.integer)) or not 0 <= lag < n:
        raise ValueError("lag 必须是 0 到 n-1 的整数")
    scores = X * resid[:, None]
    middle = scores.T @ scores
    for k in range(1, lag + 1):
        cross = scores[k:].T @ scores[:-k]
        middle += (1 - k / (lag + 1)) * (cross + cross.T)
    bread = np.linalg.inv(X.T @ X)
    return bread @ middle @ bread.T


def attribute(X, beta):
    return X.mean(axis=0) * beta


if __name__ == "__main__":
    import sys
    from pathlib import Path

    if Path(__file__).parent.name == "answers":
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from factor_data import report
    report(design, ols, hac_cov, attribute)
