"""在全新临时工作目录内运行本书代码，交叉核对结果。"""
import csv
import json
import math
from pathlib import Path
import re
import statistics
import subprocess
import sys
import tempfile
from random import Random

root=Path(__file__).resolve().parents[1]
def run(work,path,*args):
    result=subprocess.run([sys.executable,str(root/path),*args],cwd=work,check=True,
                          capture_output=True,text=True,timeout=45)
    return result.stdout

def table(file):
    with file.open(encoding="utf-8",newline="") as stream:
        return list(csv.DictReader(stream))

def validate(work):
    programs=sorted((root/'examples').glob('*.py'))
    assert len(programs)==28
    for program in programs:
        run(work,program)
    print('28 个章节示例全部通过')
    file='projects/audit/参考实现.py'
    assert '4.9200' in run(work,file)
    assert '1.0000' in run(work,file,'--window','1')
    rng=Random(42)
    for row in table(root/'projects/audit/daily_pnl.csv'):
        assert math.isclose(float(row['pnl_bp']),rng.gauss(1,10),abs_tol=6e-9)
    assert len(table(root/'projects/audit/daily_pnl.csv'))==104
    for name in ['A','B','C']:
        run(work,'projects/'+name+'.py')
        report=(work/('results_'+name)/'decision.md').read_text(encoding='utf-8')
        reference=(root/('source/result'+name+'.md')).read_text(encoding='utf-8')
        for line in report.splitlines():
            if line.strip():
                assert line in reference,(name,line)
    led=table(work/'results_A/ledger.csv')
    out=[r for r in led if r['split']=='test' and r['rule']=='sector']
    assert len(out)==63 and round(statistics.mean(float(r['net_bp']) for r in out),2)==-14.55
    for r in led:
        assert math.isclose(float(r['gross_bp'])-float(r['trading_bp'])-float(r['borrow_bp']),
                            float(r['net_bp']),abs_tol=1e-7)
        assert abs(float(r['target_net']))<1e-10
        if r['rule']!='global':
            assert all(abs(float(r['sector_'+s]))<1e-10 for s in 'ABCD')
    audit=table(work/'results_B/summary.csv')
    assert len(audit)==12
    for r in audit:
        assert int(r['gross_markout'])+int(r['old_inventory_pnl'])-int(r['trading_fees'])-int(r['close_cost'])==int(r['net'])
        assert int(r['max_abs_inventory'])<=int(r['limit'])
    metric=table(work/'results_C/metrics.csv')
    for r in metric:
        if r['bp_per_trade']:
            assert math.isclose(float(r['bp_per_trade'])*float(r['coverage']),
                                float(r['bp_per_opportunity']),abs_tol=1e-8)
    print('模拟周报、A 行业敞口与交易费用、B 库存与现金、C 覆盖率与净损益通过')
    catalog=json.loads((root/'source/outline.json').read_text(encoding='utf-8'))
    chapters=[c for p in catalog for c in p["chs"]]
    assert [c["n"] for c in chapters]==list(range(1,29))
    rows=[r for c in chapters for u in c["units"] for r in u["rows"]]
    old_ids={f'{n}.{u}.{r}' for n in range(1,29) for u in range(1,4) for r in (1,2)}
    current=[r["id"] for r in rows]
    aliases=[a for r in rows for a in r.get('merged',[])]
    assert len(current)==len(set(current)) and len(aliases)==len(set(aliases))
    assert set(current).isdisjoint(aliases) and set(current+aliases)==old_ids
    assert all(a.rsplit('.',1)[0]==r["id"].rsplit('.',1)[0] for r in rows for a in r.get("merged",[]))
    for c in chapters:
        ids=re.findall(r'^### (\d+\.\d+\.\d+) ',(root/f'chapters/{c["num"]}.md').read_text(encoding='utf-8'),re.M)
        assert ids==[r['id'] for u in c["units"] for r in u["rows"]]
    primer=(root/'chapters/00.md').read_text(encoding='utf-8')
    current+=re.findall(r'^### (0\.\d\.\d) ',primer,flags=re.M)
    assert len(current)==len(set(current))==156
    assert primer.count('**提示**')==primer.count('**解答**')==10
    assert all((root/'chapters'/name).is_file() for name in re.findall(r'\]\((\d\d\.md)\)',primer))
    first=(root/'source/first.md').read_text(encoding='utf-8')
    stars=[r['id'] for r in rows if r['star']]
    assert len(stars)==12 and all(f'(#s{i})' in first for i in stars)
    assert f'{len(current)} 个小节' in (root/'README.md').read_text(encoding='utf-8')
    print(f'{len(current)} 个小节、{len(aliases)} 个旧小节映射、12 个首轮入口与 10 道基础题完整')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('请勿关闭 Python 断言')
    with tempfile.TemporaryDirectory() as folder:
        validate(Path(folder))
