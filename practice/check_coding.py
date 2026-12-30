"""三个独立公开验收。检查器用直接枚举和模拟交叉验证。"""
import argparse
import math
from random import Random

if not __debug__:
    raise SystemExit("验收需要断言，请取消 -O 或 PYTHONOPTIMIZE 后重试")

cli = argparse.ArgumentParser()
cli.add_argument("--reference", action="store_true")
cli.add_argument("--task", choices=("1","2","3"))
args = cli.parse_args()
if args.reference:
    try:
        from answers import coding as student
    except ImportError:
        cli.error("请在含 practice/answers/coding.py 的参考包中运行 --reference")
else:
    import coding as student

def check():
    if args.task in (None, "1"):
        rows = [("A",2,3,1,7),("A",4,6,2,9),("B",5,3,1,6),("C",8,9,1,0),
                ("C",7,8,2,3)]  # 旧版更晚收到，截止 10 时仍须保留新版。
        for t in range(2,11):
            oracle = {}
            for a in "ABC":
                options = [(v,x) for asset,p,r,v,x in rows if asset==a and max(p,r)<t]
                if options:
                    oracle[a] = max(options)[1]
            assert student.revisions(rows,t)==student.revisions(rows[::-1],t)==oracle,t
        print("1 通过 · 两个截止时点、无记录、乱序")
    if args.task in (None, "2"):
        xs = [3,-2,7,5,12,1,0]
        for w in (1,3,8):
            direct = [None if t<w else sum(xs[t-w:t])/w for t in range(len(xs))]
            assert student.trailing_mean(xs,w)==direct,w
            assert student.trailing_mean(xs[:-1]+[999],w)==direct
        print("2 通过 · 不含当前值、边界窗口")
    if args.task in (None, "3"):
        assert student.false_stop(0.,5)==(1.,1.)
        assert student.false_stop(1.,5)==(0.,0.)
        # 罕见误停。按首次触发批次相加，绕开接近 1 的两个数相减。
        rare, five = student.false_stop(.999, 5)
        assert math.isclose(rare, 1.66304733453274e-22, rel_tol=1e-10)
        assert math.isclose(five, sum(rare*(1-rare)**j for j in range(5)), rel_tol=1e-10), \
            "极小概率被舍入成零，试按首次触发的批次分别求概率再相加"
        rng = Random(11)
        q,any_stop = student.false_stop(.8,5)
        trials = 12000
        sim = sum(any(sum(rng.random()<.8 for _ in range(20))<=11
                      for _ in range(5)) for _ in range(trials))/trials
        assert math.isclose(q,.0099817863207243,abs_tol=1e-10)
        assert math.isclose(any_stop,.04892246694289104,abs_tol=1e-10)
        assert abs(sim-any_stop)<.01
        print(f"3 通过 · 五批理论值 {any_stop:.3%}，独立模拟 {sim:.3%}")

try:
    check()
except NotImplementedError as err:
    raise SystemExit(f"待实现 · practice/coding.py · {err}") from None
