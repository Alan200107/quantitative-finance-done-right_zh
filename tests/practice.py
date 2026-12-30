"""从 index.html 解出练习包，离线验收空白、填完后的学生文件和独立参考入口。"""
import ast
import csv
import hashlib
from html import unescape
from base64 import b64decode
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
TASKS = ("quick", "basics", "panel", "factors", "pair", "train", "monitor", "coding")
EXTRA = {
    "panel": ("--market", "results_A_dev/market.csv"),
    "pair": ("--ledger", "results_A/ledger.csv"),
    "train": ("--test",),
}
EXPECTED = {
    "quick": ("两条时间边界", "双边费用", "修改未来版本"),
    "basics": ("点积",), "panel": ("5955",), "factors": ("4/4",),
    "pair": ("63 期", "-14.55", "+8.24"), "coding": ("4.892%",),
    "train": ("开发期锁定 tree", "0.18917898", "0.27121419", "-0.26250"),
    "monitor": ("首次暂停 1016", "稳定误停 54", "检出 956", "窗内漏报 6"),
}


def unpack(encoded, folder, reference):
    # 严格清单排除本机下载的真实数据、项目输出、缓存、重名文件以及误包的答案。
    expected = ["requirements.txt", "practice/cases.py", "practice/factor_data.py",
                "practice/fetch_french.py"]
    for name in TASKS:
        expected.extend([f"practice/{name}.py", f"practice/check_{name}.py"])
        if reference:
            expected.append(f"practice/answers/{name}.py")
    with ZipFile(BytesIO(b64decode(encoded, validate=True))) as pack:
        assert sorted(pack.namelist()) == sorted(expected), pack.namelist()
        for name in expected:
            assert pack.read(name) == (ROOT/name).read_bytes(), f"下载包与源码不一致 {name}"
        pack.extractall(folder)
    print(folder.name, len(expected), "个文件与源码一致，未打包本地数据")


def run(folder, *args, missing=False, rejects=None):
    # 忽略外部 PYTHONPATH，禁用 .pyc，避免复用仓库代码或替换前的缓存。
    result = subprocess.run([sys.executable, "-B", "-E", "-s", "-X", "utf8", *args], cwd=folder,
                            text=True, capture_output=True, timeout=90)
    detail = f"{args}\n{result.stdout}\n{result.stderr}"
    if rejects:
        assert result.returncode != 0 and rejects in result.stderr, detail
    elif missing:
        hints = ("NotImplementedError", "待实现", "先实现")
        assert result.returncode == 1 and any(x in result.stderr for x in hints), detail
    else:
        assert result.returncode == 0, detail
    return result.stdout


def fill(student, solution):
    # 只在临时目录填入同签名函数和依赖，保留空白包的样本、读表和命令入口。
    code = ast.parse(student.read_bytes())
    answer = ast.parse(solution.read_bytes())
    funcs = {n.name: n for n in answer.body if isinstance(n, ast.FunctionDef)}
    for i, node in enumerate(code.body):
        if isinstance(node, ast.FunctionDef) and node.name in funcs:
            correct = funcs.pop(node.name)
            assert "NotImplementedError" in ast.unparse(node), (student, node.name)
            assert ast.unparse(node.args) == ast.unparse(correct.args), (student, node.name)
            code.body[i] = correct
    assert not funcs, (student, funcs.keys())
    code.body[:0] = [n for n in answer.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.Assign))]
    student.write_text(ast.unparse(code), encoding="utf-8")


def monthly_data(folder):
    """用自造的两份压缩表走离线入口。验证月表选择、百分数转换及错误处理。"""
    months = [f"{y}{m:02}" for y in range(2010, 2025) for m in range(1, 13)]
    def make_zip(name, body):
        with ZipFile(folder/name, "w") as archive:
            archive.writestr("sample.csv", body)
    industry = ("Average Value Weighted Returns -- Monthly\n,Cnsmr,Manuf,HiTec,Hlth,Other\n"
                + "".join(f"{month},1,0,2,1,1\n" for month in months)
                + "\nAverage Equal Weighted Returns -- Monthly\n,Cnsmr,Manuf,HiTec,Hlth,Other\n"
                + "".join(f"{month},1,0,9,1,1\n" for month in months))
    factors = ",Mkt-RF,SMB,HML,RF\n" + "".join(f"{month},3,-1,4,0.1\n" for month in months)
    key = "5_Industry_Portfolios_CSV.zip"
    make_zip(key, industry)
    make_zip("F-F_Research_Data_Factors_CSV.zip", factors)
    run(folder, "practice/fetch_french.py", "--local", ".")
    output = folder/"practice/data/industry.csv"
    raw = output.read_bytes()
    with output.open(encoding="utf-8") as f:
        rows = list(csv.reader(f))
    assert len(rows) == 181 and rows[-1][0] == "2024-12"
    assert rows[1] == ["2010-01", "0.02", "0.001", "0.03", "-0.01", "0.04"]
    meta = json.loads(output.with_name("sources.json").read_text())
    assert meta["csv_sha256"] == hashlib.sha256(raw).hexdigest()
    for bad in (industry.replace("HiTec", "Tech", 1), industry.replace("Value", "Equal", 1),
                industry.replace("201002", "201001"), industry.replace("201002", "200912"),
                industry.replace("2,1,1\n", "-99.99,1,1\n", 1)):
        make_zip(key, bad)
        r = subprocess.run([sys.executable, "practice/fetch_french.py", "--local", "."],
                           cwd=folder, text=True, capture_output=True, timeout=10)
        assert r.returncode and "ValueError" in r.stderr and output.read_bytes() == raw
    print("离线月表取数、单位、校验值与拒绝错表、重复月、缺月、缺失值通过")


def check_starters(student, reference, screen, dev=False):
    checks = unescape(screen.split('<pre class="python"><code>')[1].split('</code>')[0])
    (student/"screen_check.py").write_text(checks, encoding="utf-8")
    for name in TASKS:
        path = f"practice/check_{name}.py"
        if dev and name == "monitor":
            run(student, "-c", MOCK_MONITOR + "\nimport monitor\ncheck_path(monitor)", missing=True)
        else:
            run(student, path, missing=True)
        run(student, path, "--reference", rejects="参考")
        if name in ("basics", "coding", "factors", "train", "monitor"):
            run(student, "-O", path, rejects="PYTHONOPTIMIZE")
    run(student, "practice/check_panel.py", "--versions", missing=True)
    run(student, "screen_check.py", missing=True)
    run(student, "-O", "screen_check.py", rejects="PYTHONOPTIMIZE")
    print("八个空白入口、面板选做、误用参考包和关闭断言均拒绝通过")

    for name in TASKS:
        fill(student/f"practice/{name}.py", reference/f"practice/answers/{name}.py")
    run(student, "screen_check.py")
    # 忽略 D4 的升级不会改变成交名单，两个入口仍须发现错误。
    broken = """import runpy,sys
import practice.quick as q
sys.modules['quick'] = q
visible = q.visible
q.visible = lambda rows, t: visible([r for r in rows if r[:2] != ('D4', 2)], t)
"""
    for path, reason in [("screen_check.py", "AssertionError"), ("practice/check_quick.py", "D4")]:
        run(student, "-c", broken + f"runpy.run_path('{path}', run_name='__main__')", rejects=reason)
    # 即使其余函数已独立写好，公共左逆函数仍须亲自验收。
    run(student, "-c", """import runpy, sys
sys.path.insert(0, 'practice')
import factors
def missing(X):
    raise NotImplementedError("缺少公共左逆")
factors._basis = missing
runpy.run_path('practice/check_factors.py', run_name='__main__')
""", rejects="缺少公共左逆")
    print("封卷核对通过，能拒绝错版快照和漏写的归因函数")


MOCK_MONITOR = """
import sys
sys.path.insert(0, 'practice')
import cases, pandas as pd
# 仅用同样的日历，所有结果手造。入选者全输，第一批成熟后暂停。
cases.paper = lambda: pd.DataFrame([
    dict(day=d, asset=a, maturity=d+6, p=.84 if a in 'AB' else .4,
         chosen=a in 'AB', win=int(a in 'CD'))
    for d in cases.TEST for a in 'ABCD'])
from check_monitor import check_path
"""


def mock_ledger(folder):
    # 两本零净收益账。期内收益率不变的入金和均值不变的错列换手都应拒绝。
    rows = [dict(rule=r, split="test", entry=t, exit=t+5, initial_nav=1e6, end_nav=1e6,
                 gross_bp=1.5, trading_bp=1.5, borrow_bp=0, net_bp=0, turnover=1)
            for r in ("sector", "global") for t in range(321, 636, 5)]
    def check(data, reason=None):
        with (folder/"mock.csv").open("w", newline="") as file:
            out = csv.DictWriter(file, fieldnames=rows[0])
            out.writeheader()
            out.writerows(data)
        return run(folder, "practice/check_pair.py", "--ledger", "mock.csv", rejects=reason)
    assert "63 期" in check(rows)
    check(rows[:-1]+[dict(rows[-1], initial_nav=1.1e6, end_nav=1.1e6)], "期初净值衔接")
    check([dict(rows[0], turnover=.5), dict(rows[1], turnover=1.5)]+rows[2:], "逐期换手")
    print("手造 63 期账本通过，拒绝中途入金与相互抵消的换手错误")


def validate(work, packs, project, screen, dev=False):
    assert set(packs) == {"blank", "reference"}
    student, reference = work/"blank", work/"reference"
    unpack(packs["blank"], student, False)
    unpack(packs["reference"], reference, True)
    check_starters(student, reference, screen, dev)
    assert project == (ROOT/"projects/A.py").read_bytes()
    for folder in (student, reference):
        (folder/"A.py").write_bytes(project)
        run(folder, "A.py", "--dev")
        assert not (folder/"results_A/ledger.csv").exists()
    for name in TASKS:
        if dev and name == "monitor":
            out = run(student, "-c", MOCK_MONITOR + "\nimport monitor\ncheck_path(monitor)")
            assert "首次暂停 866" in out
            assert out == run(reference, "-c", MOCK_MONITOR + "\nfrom answers import monitor\ncheck_path(monitor)")
            print("手造监控记录、校准、标签成熟与未来扰动通过")
            continue
        if dev and name == "pair":
            mock_ledger(student)
            path = "practice/check_pair.py"
            assert run(student, path) == run(reference, path, "--reference")
            continue
        if name == "pair":
            for folder in (student, reference):
                run(folder, "A.py")
        path = f"practice/check_{name}.py"
        args = EXTRA.get(name, ())
        if name == "train":
            report = run(student, path)
            assert "开发期锁定" in report and "0.27121419" not in report, report
            if dev:
                assert "0.18917898" in report and "0.65625" in report, report
                assert report == run(reference, path, "--reference")
                print("四折开发期训练通过")
                continue
        output = run(student, path, *args)
        assert all(token in output for token in EXPECTED[name]), output
        assert output == run(reference, path, "--reference", *args), name
        print("通过", name, *args)
    variant = run(student, "practice/check_panel.py", "--versions")
    assert variant == run(reference, "practice/check_panel.py", "--reference", "--versions")
    assert "20 个决策键" in variant
    print(variant.strip())
    report = run(student, "practice/factors.py")
    assert "120 个月" in report and report == run(reference, "practice/answers/factors.py")
    monthly_data(student)
    print("学生入口与参考入口结果一致", "未生成 A、C 留出期结果" if dev else "含留出账本与监控试验")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("请勿关闭 Python 断言")
    page = (ROOT/"index.html").read_text(encoding="utf-8")
    _, guide, files = json.JSONDecoder().raw_decode(page.split("const [parts,guide,files]=", 1)[1])[0]
    with TemporaryDirectory() as tmp:
        if sys.argv[1:] not in ([], ["--dev"]):
            raise SystemExit("用法 python tests/practice.py [--dev]")
        validate(Path(tmp), guide["packs"], b64decode(files["A.py"], validate=True),
                 guide["screen"], dev="--dev" in sys.argv)
