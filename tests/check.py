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

def read(path):
    return (root/path).read_text(encoding='utf-8')

def exercises(text, count, name):
    items=re.split(r'^### +',text,flags=re.M)[1:]
    assert len(items)==count,name
    for item in items:
        assert re.findall(r'^\*\*(提示|解答)\*\*',item,re.M)==['提示','解答'],item.splitlines()[0]
        body,hint,answer=re.split(r'^\*\*(?:提示|解答)\*\*',item,flags=re.M)
        assert all(part.strip() for part in (body.partition('\n')[2],hint,answer)),name

def check_book(work):
    catalog=json.loads(read('source/outline.json'))
    chapters=[c for p in catalog for c in p['chs']]
    expected=[f'R{i}' for i in range(1,9)]+['M1','M2','T1','T2','D1']
    assert [c['n'] for c in chapters]==expected

    primer,tasks=read('chapters/00.md').split('\n## 经典课后题\n')
    basics=re.findall(r'^### (\S+) ',primer,re.M)
    assert basics==[f'0.{u}.{i}' for u in range(1,6) for i in (1,2)]
    exercises(tasks,10,'数学基础')
    exercises(read('source/board.md'),3,'白板题')

    sections={'0':basics}
    names=set()
    keys=set()
    for c in chapters:
        n=c['n']
        prefix=n[1:] if n.startswith('R') else n
        assert c['num']==prefix.zfill(2) and c['base'] in basics,n
        stem='core'+c['num'] if n.startswith('R') else n
        names.add(stem)
        raw=read(f'chapters/{stem}.md')
        assert re.findall(r'^## (.+)$',raw,re.M)==['实战复盘','动手实现','变式练习','面试追问'],n
        lessons,job,code,extra,mock=re.split(r'^## .+$',raw,flags=re.M)
        assert job.strip() and mock.strip(),n
        ids=re.findall(r'^### (\S+) ',lessons,re.M)
        assert ids==[f'{prefix}.{j}' for j in range(1,6)],(n,ids)
        sections[n]=ids
        exercises(extra,2,n)
        assert len(c['quiz'])==3,n
        for q in c['quiz']:
            assert q['key'] not in keys and q['q'].strip() and q['ex'].strip(),n
            keys.add(q['key'])
            assert len(set(q['opts']))==len(q['opts'])==3 and q['correct'] in range(3),n
        program=f'examples/{stem}.py'
        script,=re.findall(r'^`{3}python\s*\n(.*?)\n`{3}$',code,re.M|re.S)
        assert read(program)==script.strip()+'\n' and re.search(r'^\s*assert ',script,re.M),program
        run(work,program)

    for folder,pattern,stems in [('examples','*.py',names),('chapters','*.md',names|{'00'})]:
        found={p.stem for p in (root/folder).glob(pattern)}
        assert found==stems,(folder,sorted(found^stems))
    links=re.findall(r'\]\(([^)]+)\.md\)',primer)
    assert links and set(links)<=names,links
    current={item for ids in sections.values() for item in ids}
    assert len(sections)==14 and len(current)==75
    page=read('index.html')
    _,guide,_=json.JSONDecoder().raw_decode(page.split('const [parts,guide,files]=',1)[1])[0]
    hours=guide['durations']
    summary=read('source/hours.md')
    budget={k:float(a) for k,a in re.findall(r'^\| \[[^]]+\]\(#(\w+)\) \| ([\d.]+) \|',summary,re.M)}
    assert len(budget)==16 and all(hours[k]==v>0 for k,v in budget.items())
    assert hours['0']==budget['diagnosis'] and sum(hours[i] for i in expected[:8])==budget['research']
    assert hours['M1']+hours['M2']==budget['ml']
    assert hours['A']==hours['pair']+hours['factors']+hours['data']==14.5
    assert hours['C']==hours['monitor']==7 and hours['train']==3
    total=sum(budget.values())
    assert total==79 and total+2.5+sum(hours[i] for i in ('T1','T2','B','D1'))==95
    for path in ('source/hours.md','assets/site.js','assets/template.html','README.md'):
        assert f'{total:g} 小时' in read(path) and '50–76' not in read(path),path
    steps=guide['steps']
    assert list(steps)==['basics','panel','execution','pair','factors','train','monitor','coding']
    for slug,lab in steps.items():
        assert [u['id'] for u in lab['units']]==[slug+str(i) for i in range(1,4)]
        assert lab['solution'] and ('reference' in lab)==(slug!='execution')
    print('主线 79 小时，含选读 95 小时，8 组独立任务 / 24 节')
    blocks=[int(m) for row in re.findall(r'^\| ([\d +]+) \|',read('source/fast.md'),re.M)
            for m in row.split('+')]
    mini=[int(m) for row in re.findall(r'^\*\*([\d +]+) 分钟 ·',read('practice/quick.md'),re.M)
          for m in row.split('+')]
    assert all(15<=v<=30 for v in blocks+mini)
    assert sum(blocks)==540 and sum(mini)==180
    lunch=re.findall(r'^\d+\. \[([^]]+)\]\(#s([^)]+)\)　先修.+？$',read('source/lunch.md'),re.M)
    assert len(lunch)==len({uid for _,uid in lunch})==12
    corpus='\n'.join(f.read_text() for f in (root/'chapters').glob('*.md'))
    for title,uid in lunch:
        assert uid in current and f'### {uid} {title}\n' in corpus,(title,uid)
    print('快速路线',len(blocks),'段 + 小交付',len(mini),'段，合计 720 分钟，12 个午读标题与原节一致')
    intervals=[tuple(map(int,x)) for x in re.findall(r'^\| (\d+)–(\d+) \|',read('source/screen.md'),re.M)]
    assert intervals[0][0]==0 and intervals[-1][1]==40
    assert all(5<=b-a<=10 for a,b in intervals)
    assert all(b==c for (_,b),(c,_) in zip(intervals,intervals[1:]))
    assert 140+intervals[-1][1]==sum(mini)
    route=read('source/first.md')
    assert re.findall(r'\]\(#ch(R\d+)\)',route)==expected[:8]
    for page in (root/'source').glob('*.md'):
        text=read(page)
        for ref in re.findall(r'\]\(#ch([^)]+)\)',text):
            assert ref in sections,(page,ref)
        for ref in re.findall(r'\]\(#s([MTD]?\d[^)]*)\)',text):
            assert ref in current,(page,ref)
    print('14 章、75 个小节、39 道诊断、36 道章节练习、3 道白板题、13 份 Python 示例通过')

    # 旧版每章有三个单元、每单元两节。每个位置都必须有可用的新去向。
    legacy=json.loads(read('source/legacy.json'))
    assert set(legacy)=={str(n) for n in range(1,29)}
    special={'4':'board4','5':'board5','6':'board6','24':'audit'}
    for old,target in legacy.items():
        if old in special:
            assert target==special[old],old
            continue
        n,mapping=target
        assert n in expected and re.fullmatch(r'[1-5]{6}',mapping),(old,target)
    assert read('source/audit.md').strip()
    for c in chapters:
        for q in c['quiz']:
            old,position=q['key'].split('-')
            assert position in ('0','1','2') and legacy[old][0]==c['n'],q['key']
    print('旧版 28 章、168 个小节的迁移目标完整')

def validate(work):
    check_book(work)
    file='examples/core04.py'
    assert '4.9200' in run(work,file)
    assert '1.0000' in run(work,file,'--window','1')
    assert '[8.43, 4.96, -1.29, 18.15]' in run(work,'examples/core04.py',str(root/'projects/audit/daily_pnl.csv'))
    original=read('projects/audit/daily_pnl.csv').splitlines()
    bad=work/'bad.csv'
    for lines in (original[:-1],original+[original[-1]],original[:10]+original[9:],
                  original[:1]+['1,nan']+original[2:]):
        bad.write_text('\\n'.join(lines),encoding='utf-8')
        try:
            run(work,file,str(bad))
        except subprocess.CalledProcessError as err:
            assert 'ValueError' in err.stderr
        else:
            raise AssertionError('接受了不完整或无效的周报')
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
    run(work,'projects/A.py','--check')
    run(work,'projects/A.py','--dev')
    dev=work/'results_A_dev'
    assert not (dev/'decision.md').exists()
    assert max(int(r['day']) for r in table(dev/'market.csv'))==319
    assert max(int(r['exit']) for r in table(dev/'daily_ic.csv'))==319
    assert (dev/'data_contract.md').is_file()
    daily=table(work/'results_A/daily_ic.csv')
    assert [int(r['signal_day']) for r in daily if r['split']=='purged']==list(range(314,320))
    assert not (work/'results_A/shuffle.csv').exists()
    for name in ['daily_ic.csv','ledger.csv','positions.csv']:
        assert table(dev/name)==[r for r in table(work/'results_A'/name) if r['split']=='dev']
    first,*_,last=[r for r in table(dev/'ledger.csv') if r['rule']=='sector']
    assert round(float(first['end_nav']),2)==984243.34
    assert round(float(last['end_cash']),2)==997957.33
    led=table(work/'results_A/ledger.csv')
    out=[r for r in led if r['split']=='test' and r['rule']=='sector']
    assert len(out)==63 and round(statistics.mean(float(r['net_bp']) for r in out),2)==-14.55
    assert len(led)==244 and {r['rule'] for r in led}=={'sector','global'}
    def series(rule):
        rows=[r for r in led if r['rule']==rule and r['split']=='test']
        paired={(int(r['entry']),int(r['exit'])):float(r['net_bp']) for r in rows}
        assert len(rows)==len(paired)==63
        assert sorted(paired)==[(d,d+5) for d in range(321,632,5)]
        return paired
    sector,market=series('sector'),series('global')
    assert round(statistics.mean(v-market[d] for d,v in sector.items()),2)==8.24
    for r in led:
        assert math.isclose(float(r['gross_bp'])-float(r['trading_bp'])-float(r['borrow_bp']),
                            float(r['net_bp']),abs_tol=1e-7)
        assert abs(float(r['target_net']))<1e-10
        if r['rule']!='global':
            assert all(abs(float(r['sector_'+s]))<1e-10 for s in 'ABCD')
    days={int(r['signal_day']):r for r in table(dev/'daily_ic.csv')}
    assert days[64]['n']=='19' and days[65]['n']=='20'
    assert round(float(days[65]['mean_sector_ic']),3)==-0.175
    assert round(float(days[65]['rank_ic']),3)==0.271
    book={r['event']:r for r in table(work/'results_B/ledger.csv')
          if r['scenario']=='base' and r['policy']=='fixed'}
    assert int(book['66']['equity'])-int(book['65']['equity'])==49
    assert int(book['67']['equity'])-int(book['66']['equity'])==-40
    assert int(book['close']['cash'])==int(book['2000']['equity'])-66==-9406
    audit=table(work/'results_B/summary.csv')
    assert len(audit)==4 and len(table(work/'results_B/ledger.csv'))==8004
    summary={r['policy']:r for r in audit}
    assert set(summary)=={'fixed','wide','skew','skew_tight'}
    assert [int(summary[k]['max_drawdown']) for k in ('skew','skew_tight')]==[10642,9916]
    assert int(summary['skew_tight']['net'])-int(summary['skew']['net'])==572
    last,close=book['2000'],book['close']
    assert int(last['cash'])+int(last['inventory'])*int(close['fill_price'])-int(close['fee'])==-9406
    other=work/'other'
    other.mkdir()
    run(other,'projects/B.py','--seed','2033')
    drawdowns={r['policy']:int(r['max_drawdown']) for r in table(other/'results_B/summary.csv')}
    assert [drawdowns[k] for k in ('skew','skew_tight')]==[7473,7942]
    for r in audit:
        assert int(r['gross_markout'])+int(r['old_inventory_pnl'])-int(r['trading_fees'])-int(r['close_cost'])==int(r['net'])
        assert int(r['max_abs_inventory'])<=int(r['limit'])
    assert '240 0.011' in run(work,'examples/M1.py')
    assert '1012 1016 0.3958 -1.95' in run(work,'examples/M2.py')
    pred=table(work/'results_C/predictions.csv')
    net=[int(r['monitored'])*float(r['net_bp']) for r in pred]
    assert len(pred)==240 and sum(net)/len(pred)==0.125
    assert sum(x for x,r in zip(net,pred) if r['day']!='1011')/len(pred)==0.1375
    metric=table(work/'results_C/metrics.csv')
    assert len(metric)==11 and len(table(work/'results_C/reliability.csv'))==2
    assert {r['model'] for r in metric}=={'additive','interaction','tree'}
    assert sum(int(r['monitored']) for r in pred)==82
    assert min(int(r['day']) for r in pred if int(r['paused']))==1016
    assert [(r['asset'],float(r['net_bp'])) for r in pred if r['day']=='1011'
            and int(r['monitored'])]==[('B',-6),('C',3)]
    for r in metric:
        if r['bp_per_trade']:
            assert math.isclose(float(r['bp_per_trade'])*float(r['coverage']),
                                float(r['bp_per_opportunity']),abs_tol=1e-8)
    print('模拟周报、A 行业敞口与交易费用、B 库存与现金、C 覆盖率与净损益通过')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('请勿关闭 Python 断言')
    with tempfile.TemporaryDirectory() as folder:
        validate(Path(folder))
