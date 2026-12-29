"""行业月收益实验的读表与展示。无参数时只用教学模拟，不联网。"""
import argparse
import csv
from pathlib import Path

import numpy as np
import pandas as pd

FACTORS = ("mkt_rf", "smb", "hml")
COLUMNS = ("month", "industry", "rf", *FACTORS)
LAGS = (0, 3, 6)


def synthetic(seed=2026, n=120):
    """模拟稳定的因子暴露，冲击振幅随市场变化，冲击影响跨月延续。"""
    rng = np.random.default_rng(seed)
    rf = rng.uniform(0.001, 0.003, n)
    market = 0.005 + 0.04 * rng.normal(size=n)
    size = 0.002 + 0.20 * market + 0.023 * rng.normal(size=n)
    value = 0.004 - 0.15 * market + 0.025 * rng.normal(size=n)
    shock = (0.004 + 0.15 * np.abs(market)) * rng.normal(size=n)
    error = shock.copy()
    for t in range(1, n):
        error[t] += 0.60 * error[t - 1]
    industry = rf + 1.05 * market + 0.55 * size + 0.85 * value + error
    return pd.DataFrame({
        "month": pd.period_range("2000-01", periods=n, freq="M").astype(str),
        "industry": industry, "rf": rf, "mkt_rf": market, "smb": size, "hml": value,
    })


def load_months(path=None):
    """读一份已按月份对齐的小数收益表。拒绝静默补齐、重排或跳过缺月。"""
    if path is None:
        return synthetic()
    with Path(path).open(encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, strict=True)
        if next(reader, None) != list(COLUMNS):
            raise ValueError("表头应为 " + ",".join(COLUMNS))
        rows = list(reader)
    if not rows or any(len(row) != len(COLUMNS) for row in rows):
        raise ValueError("请检查空表或列数")
    data = pd.DataFrame(rows, columns=COLUMNS)
    if not data.month.str.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])").all():
        raise ValueError("月份应为 YYYY-MM")
    months = pd.PeriodIndex(data.month, freq="M")
    if not np.all(np.diff(months.asi8) == 1):
        raise ValueError("月份必须连续、升序且唯一，缺月会改变 HAC 滞后的含义")
    for col in COLUMNS[1:]:
        data[col] = pd.to_numeric(data[col], errors="raise").astype(float)
    if not np.isfinite(data.iloc[:, 1:].to_numpy()).all():
        raise ValueError("收益必须是有限数，不能留空")
    return data


def _read_input():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path, help="可选的连续月度小数收益表")
    args = parser.parse_args()
    data = load_months(args.csv)
    source = f"本地 CSV {args.csv.name}" if args.csv else "教学模拟，seed=2026"
    print(f"{source} | {data.month.iloc[0]} 至 {data.month.iloc[-1]} | {len(data)} 个月")
    return data


def report(design, ols, hac_cov, attribute):
    """两份实现共用这张评审表。系数无量纲，收益和截距标准误展示为月度 bp。"""
    data = _read_input()
    if len(data) <= max(LAGS):
        raise ValueError("至少需要 7 个月才能演示滞后 6 期，小样本区间只供核算")
    for names in (FACTORS[:1], FACTORS):
        X, y = design(data, names)
        beta, resid, cov = ols(X, y)
        pieces = attribute(X, beta)
        print(f"\n{' + '.join(names)} | 月均超额收益 {y.mean()*1e4:+.2f} bp")
        print("暴露", "  ".join(f"{k}={v:+.4f}" for k, v in zip(names, beta[1:])))
        print("归因 (bp)", "  ".join(f"{k}={v*1e4:+.2f}"
                                     for k, v in zip(("alpha", *names), pieces)))
        size = data.mkt_rf.abs()
        high = (size > size.median()).to_numpy()
        if high.any():
            rms_low = np.sqrt(np.mean(resid[~high]**2))
            rms_high = np.sqrt(np.mean(resid[high]**2))
            print(f"市场绝对超额收益低/高组残差 RMS (bp) {rms_low*1e4:.2f}/{rms_high*1e4:.2f}")
        print(f"残差一阶相关 {pd.Series(resid).autocorr():+.3f}")
        print("协方差       alpha      标准误       近似 95% 区间 (bp/月)")
        estimates = [("常规", cov)]
        for lag in LAGS:
            estimates.append((f"HAC({lag})", hac_cov(X, resid, lag)))
        for label, matrix in estimates:
            a = beta[0] * 1e4
            se = np.sqrt(matrix[0, 0]) * 1e4
            print(f"{label:<8} {a:+8.2f} {se:10.2f}     [{a-1.96*se:+.2f}, {a+1.96*se:+.2f}]")


if __name__ == "__main__":
    print(_read_input().head().to_string(index=False))
