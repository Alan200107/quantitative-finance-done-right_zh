"""公开验收。默认检查自己的 factors.py，加 --reference 检查参考实现。"""
import argparse
from pathlib import Path

import numpy as np
from statsmodels.regression.linear_model import OLS

from factor_data import FACTORS, load_months, synthetic

if not __debug__:
    raise SystemExit("验收需要断言，请取消 -O 或 PYTHONOPTIMIZE 后重试")


def close(label, actual, expected):
    if np.shape(actual) != np.shape(expected) or not np.isfinite(actual).all():
        raise AssertionError(f"{label} 需要形状 {np.shape(expected)} 的有限数，收到 {np.shape(actual)}")
    np.testing.assert_allclose(actual, expected, atol=1e-12, rtol=1e-8, err_msg=label)


def rejects(label, func, *args):
    try:
        func(*args)
    except ValueError:
        return
    raise AssertionError(f"{label} 应抛出 ValueError")


def check_conditioning(impl, *, hac):
    """用良态回归和系数变换验算。普通样本仍用 close 的严格容差。"""
    a = np.arange(8.)
    y = np.array([1., 3., 3., 7., 8., 12., 12., 15.])
    h = 1e-9
    X = np.column_stack([np.ones(8), a, a+h*(a % 2)])
    # 从实际浮点输入恢复第三列，保留构造 X 时的舍入。
    Z = np.column_stack([np.ones(8), a, (X[:, 2]-a)/h])
    T = np.array([[1., 0., 0.], [0., 1., -1/h], [0., 0., 1/h]])
    ref = OLS(y, Z).fit()  # Z = X T，故 beta_X = T beta_Z。
    beta, resid, cov = impl.ols(X.copy(), y.copy())

    def near(got, expected):
        assert np.shape(got) == np.shape(expected) and np.isfinite(got).all()
        np.testing.assert_allclose(got, expected, rtol=1e-4, atol=1e-5, err_msg="近共线复算")

    near(beta, T @ ref.params)
    near(resid, ref.resid)
    estimates = {}
    for lag in ((0, 1, 3, 6) if hac else (None,)):
        if lag is None:
            expected, got = ref.cov_params(), cov
        else:
            expected = ref.get_robustcov_results(cov_type="HAC", maxlags=lag,
                                                   use_correction=False).cov_params()
            got = impl.hac_cov(X.copy(), resid.copy(), lag)
        assert (np.diag(got) >= 0).all(), "近共线样本出现负方差，检查是否直接求逆 Gram 矩阵"
        near(got, T @ expected @ T.T)
        estimates[lag] = expected

    # 只改单位。原设计的条件数会大幅改变，换回单位后结果应重合。
    scale = np.array([1., 1e10, 1e-10])
    scaled = Z * scale
    b, e, ordinary = impl.ols(scaled.copy(), y.copy())
    close("单位变换后的系数", scale*b, ref.params)
    close("单位变换后的残差", e, ref.resid)
    for lag, expected in estimates.items():
        other = ordinary if lag is None else impl.hac_cov(scaled.copy(), e.copy(), lag)
        close("还原单位后的协方差", other*np.outer(scale, scale), expected)

    for bad in (np.column_stack([a, a]), np.column_stack([a, a*0]), np.full((8, 2), np.nan), np.eye(8)):
        if hac:
            rejects("HAC 设计无效", impl.hac_cov, bad, ref.resid, 1)
        else:
            rejects("OLS 设计无效", impl.ols, bad, y)
    if hac:
        print(f"近共线验算 · rank={np.linalg.matrix_rank(X)} cond={np.linalg.cond(X):.3g} "
              f"斜率方差 OLS={cov[1,1]:.6g} HAC(3)={impl.hac_cov(X, resid, 3)[1,1]:.6g}")


def check(impl, csv_path=None):
    data = load_months()
    cases = []
    samples = [(data, FACTORS[:1]), (data, FACTORS),
               (synthetic(seed=8, n=37), ("hml", "mkt_rf"))]
    if csv_path is not None:
        local = load_months(csv_path)
        print(f"另验本地 CSV {csv_path.name} · {len(local)} 个月")
        samples.extend([(local, FACTORS[:1]), (local, FACTORS)])
    for frame, names in samples:
        X, y = impl.design(frame.copy(), names)
        close("常数和因子顺序", X, np.vstack([np.ones(len(frame)), *(frame[k] for k in names)]).T)
        close("无风险利率应恰好减一次", y + frame.rf.to_numpy(), frame.industry.to_numpy())
        cases.append((X, y))
    print("通过 1/4 · 超额收益、常数列、因子顺序")

    # 手算题的输入。下方对照值由 statsmodels 独立计算。
    hand_X = np.array([[1., -0.001], [1., -0.001], [1., 0.001], [1., 0.001]])
    hand_y = np.array([-2., -8., 20., 10.]) / 1e4
    P, U = impl._basis(hand_X.copy())
    if np.shape(P) != (2, 4) or np.shape(U) != (4, 2):
        raise AssertionError("_basis 应返回形状 (2, 4) 的左逆和 (4, 2) 的正交基")
    close("左逆", P @ hand_X, np.eye(2))
    close("正交基", U.T @ U, np.eye(2))
    close("列空间投影", U @ U.T, hand_X @ P)
    cases.append((hand_X, hand_y))
    fits = []
    for X, y in cases:
        benchmark = OLS(y, X).fit()
        beta, resid, cov = impl.ols(X.copy(), y.copy())
        close("系数", beta, benchmark.params)
        close("逐月残差", resid, benchmark.resid)
        close("常规协方差", cov, benchmark.cov_params())
        close("残差正交", X.T @ resid, np.zeros(X.shape[1]))
        fits.append((X, y, benchmark, beta, resid))
    check_conditioning(impl, hac=False)
    print("通过 2/4 · OLS、残差正交、常规协方差、共线和自由度")

    for X, y, benchmark, beta, resid in fits:
        for lag in (0, 1, 3, 6):
            if lag >= len(X):
                continue
            robust = benchmark.get_robustcov_results(cov_type="HAC", maxlags=lag,
                                                    kernel="bartlett", use_correction=False)
            close(f"HAC({lag}) 整个矩阵", impl.hac_cov(X.copy(), resid.copy(), lag),
                  robust.cov_params())
            close("协方差设定不改变系数", beta, robust.params)
    for lag in (-1, len(hand_y), 1.5):
        rejects("非法滞后", impl.hac_cov, hand_X, fits[-1][-1], lag)
    check_conditioning(impl, hac=True)
    print("通过 3/4 · Bartlett HAC 矩阵与 statsmodels 一致，系数不变")

    for X, y, _, beta, _ in fits:
        pieces = impl.attribute(X, beta)
        close("贡献合计", np.sum(pieces), y.mean())
        # 逐个把一列置零，测量样本平均拟合值变动，不重新拟合。
        differences = []
        for j in range(len(beta)):
            without = X.copy()
            without[:, j] = 0
            differences.append(np.mean(X @ beta - without @ beta))
        close("各项贡献", pieces, differences)
    print("通过 4/4 · 每项归因与逐列置零对照一致，合计还原月均超额收益")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", action="store_true")
    parser.add_argument("--csv", type=Path, help="另验本地月表的两种回归")
    args = parser.parse_args()
    if args.reference:
        if not Path(__file__).with_name("answers").joinpath("factors.py").is_file():
            parser.error("请先解压含参考的版本，或不加 --reference 验收自己的代码")
        from answers import factors
    else:
        import factors

    try:
        check(factors, args.csv)
    except NotImplementedError as exc:
        raise SystemExit(f"待实现 · {exc}（编辑 practice/factors.py 后重试）") from None
