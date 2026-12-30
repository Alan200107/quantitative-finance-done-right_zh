"""在全新临时工作目录内运行本书代码，交叉核对结果。"""
import csv
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
import json
import math
from pathlib import Path
import re
import statistics
import subprocess
import sys
import tempfile
from random import Random
from runpy import run_path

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
    directory=read('MINDMAP.md')
    assert directory.count('**核心公式**')==directory.count('**应用例子**')==len(guide['cards'])==99
    assert '$$' not in directory and 'log(p / (1−p))' in directory
    for key,card in guide['cards'].items():
        assert '<math display="block"' in card['formula'] and '#'+key+')' in directory,key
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

def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError((fn.__name__, args))

def research_checks(work):
    """用手造短表查窗口、排名、分母与选型。无需读取任何留出数据。"""
    with redirect_stdout(StringIO()):
        def example(name):
            return run_path(str(root/'examples'/f'{name}.py'))
        net, split, cross, search = map(example, ('core01', 'core02', 'core03', 'core05'))
    assert net['audit'](set(), 1) == (0, None, 0)
    assert math.isclose(net['before'], 19.44) and math.isclose(net['after'], 16.2)
    # 不改变最初训练集，让扩展窗胜出。重训时若误删开头 20 条，将得到 66/94。
    known = split['ready']
    y = {d: -1 if 81 <= d <= 94 else 1 for d in known}
    assert [split['mature'](t)[-1] for t in (200, 201, 241, 271)] == [93, 94, 114, 129]
    p = split['pred']
    chosen = min(p, key=lambda k: sum((p[k]-y[d])**2 for d in split['val']))
    assert chosen == 'all' and split['predict'](y, known, chosen) == 86/114
    assert split['predict'](y, known, 20) == 1

    for rank in (cross['ic'], run_path(str(root/'projects/A.py'))['rank_ic']):
        assert rank([], []) is None and rank([1, 1], [1, 2]) is None
        assert math.isclose(rank([1, 1, 3], [1, 2, 3]), math.sqrt(.75))
        reject(rank, [1, math.nan, 3], [1, 2, 3])
        reject(rank, [1, 2], [None, 3])
        reject(rank, [1], [2, 3])
    reject(cross['evaluate'], 'AA', [1, 2], [0, 10], [0, 0])
    reject(cross['evaluate'], 'AB', [1, 2], [0, 10], [0])
    reject(cross['evaluate'], 'AB', [3, 1], [40, -10], [None, None])
    reject(search['contest'], math.nan)
    reject(search['contest'], .5, 0)

    # 完全相关时每轮最大值就是公共冲击。101 轮应有 96 轮不超过该分位。
    rng = Random(12)
    common = [rng.gauss(0, 1) for _ in range(101*101)][::101]
    cutoff = search['contest'](1, repeats=101)[2]
    assert sum(v <= cutoff for v in common) == 96

    # 只复用项目 C 日历，手填标签和概率，检查 240 行总数掩盖重复证券的情况。
    sample = work/'mock_calendar'
    folder = sample/'results_C'
    folder.mkdir(parents=True)
    file = folder/'predictions.csv'
    data = [f'{day},{asset},1,0.5,1' for day in range(811, 1107, 5) for asset in 'ABCD']
    header = 'day,asset,win,additive,tree\n'
    file.write_text(header + '\n'.join(data))
    assert '240 -0.25' in run(sample, 'examples/M1.py')
    for bad in (data[0], '811,B,1,nan,1', '811,B,2,0.5,1'):
        file.write_text(header + '\n'.join([data[0], bad] + data[2:]))
        try:
            run(sample, 'examples/M1.py')
        except subprocess.CalledProcessError as e:
            assert 'ValueError' in e.stderr
        else:
            raise AssertionError(bad)
    # 同样的 240 行，固定概率、全部未命中。第十个信号日 856，第 862 日成熟。
    header = 'day,asset,maturity,interaction,top_half,win,net_bp\n'
    data = [f'{d},{a},{d+6},0.8,{int(a in "AB")},0,-6'
            for d in range(811, 1107, 5) for a in 'ABCD']
    file.write_text(header + '\n'.join(reversed(data)))
    assert '862 866 0.8 -6' in run(sample, 'examples/M2.py')
    for bad in (data[0], '812,B,818,0.8,1,0,-6', '811,B,816,0.8,1,0,-6',
                '811,B,817,0.8,1,0,3', '811,B,817,0.7,1,0,-6', '811,B,817,nan,1,0,-6'):
        file.write_text(header + '\n'.join([data[0], bad] + data[2:]))
        try:
            run(sample, 'examples/M2.py')
        except subprocess.CalledProcessError as e:
            assert 'ValueError' in e.stderr
        else:
            raise AssertionError(bad)
    print('空仓分母、扩展窗重训、并列与缺失、经验分位和 M1/M2 机会表通过')

def math_checks():
    """用短表检查教材边界，独立于项目的选型与留出结果。"""
    with redirect_stdout(StringIO()):
        def example(name):
            return run_path(str(root/'examples'/f'{name}.py'))
        audit = example('core04')['audit']
        prices = example('core06')
        allocate = example('core07')['allocation']
        report = example('core08')['report']
        alarm = example('M2')['alarm']
    project = run_path(str(root/'projects/C.py'))

    # 每天单独加 1 bp，直接测滚动均值对这一天的响应。
    days = [float(r['pnl_bp']) for r in table(root/'projects/audit/daily_pnl.csv')]
    totals, naive, se = audit(days, 5)
    influence = [statistics.mean(audit([int(i == j) for i in range(104)], 5)[0])
                 for j in range(104)]
    assert math.isclose(se, 10*math.hypot(*influence))
    assert math.isclose((se/naive)**2, 4.92)
    assert [round(statistics.mean(totals)+z*se, 2) for z in (-1.96, 1.96)] == [-1.29, 18.15]

    # 等概率的四条未来路径，入场推迟一期，平仓日不变。
    paths = [(6+e, .75*(6+e)+f) for e, f in product((-2, 2), (-1, 1))]
    assert statistics.mean(8-y-2 for _, y in paths) == 1.5
    assert statistics.mean(x-y-2 for x, y in paths) == -0.5
    for t, forecast, _, _ in prices['rows']:
        altered = prices['s'][:t]+[1000]
        assert prices['evaluate'](altered)[-1][1] == forecast

    # 枚举整百分点权重。另测上限恰好可行、完全相关和真不可行。
    for cap in range(101):
        w, sd = allocate(1, 4, 0, cap/100)
        assert w <= cap/100
        assert math.isclose(sd, min(math.hypot(i, 2*(100-i))/100 for i in range(cap+1)))
    assert allocate(1, 4, 0, .3, .7)[0] == .3
    assert allocate(1, .01, .1) == (0, .1)
    for args in [(1, 4, 0, .3, .69999999), (1, .01, .10000001), (1, 4, math.nan)]:
        try:
            allocate(*args)
        except ValueError:
            continue
        raise AssertionError(args)
    dd, sr = report([100, 80])
    assert math.isclose(dd, .2) and sr is None
    assert report([100, 0]) == (1, None)
    assert report([100, 110, 121, 133.1]) == (0, None)
    assert report([100, 110, 121, 133.100001])[1] is not None

    # 表中两组逐笔评分，再检查同覆盖率下的筛选收益。
    records = [dict(p=p, win=int(i<k), net_bp=3 if i<k else -6, top_half=int(p > 2/3))
               for p, k in [(.9, 40), (.6, 20)] for i in range(50)]
    assert math.isclose(project['brier'](records[:50], 'p'), .17)
    assert math.isclose(project['brier'](records[50:], 'p'), .28)
    for rule, net in [('all', -.6), ('random_half', -.3), ('top_half', .6)]:
        assert project['policy_stats'](records, rule)['bp_per_opportunity'] == net

    # 实际赢 k 笔，整批预报 k+5 笔恰好过线。只测试平均净额为负的 0–13 胜。
    for k in range(14):
        for offset, trigger in [(0, True), (-1e-8, False)]:
            p = (k+5)/20 + offset
            assert alarm(p, k/20, 9*k/20-6, 1012, 1016) == trigger
            rows = []
            for d, t in enumerate(range(961, 1017, 5)):
                for i, asset in enumerate('ABCD'):
                    win = int(i < 2 and 2*d+i < k)
                    rows.append(dict(day=t, asset=asset, maturity=t+6, p=p, win=win,
                                     net_bp=3 if win else -6))
            _, alerts = project['replay'](rows, 'p')
            assert [a[:2] for a in alerts] == ([(1016, 1012)] if trigger else [])
    print('重叠区间、入场与预测时点、仓位上限、零波动、Brier、覆盖率及 28 组停机边界通过')

def application_checks():
    """手造报价和短账本，不生成行情或读取留出期。"""
    with redirect_stdout(StringIO()):
        price = run_path(str(root/'examples/D1.py'))['price']
        queue = run_path(str(root/'examples/T1.py'))
        report = run_path(str(root/'examples/core08.py'))['report']
    # 两个十进制边界都必须拒绝，向内一小步仍可复制。
    reject(price, 20, 10, 100, 120, 110, 1.1)
    reject(price, 20, 0, 100, 120, -1)
    reject(price, 13, 0, 100, 113, 90, 1.13)
    for r in (1.10000001, 1.12999999):
        assert math.isclose(price(13, 10, 100, 113, 110, r)[0], 100-100/r)
    prob = queue['probability']
    reject(queue['buy'], -1, 10002)
    reject(queue['buy'], 100, math.nan)
    reject(prob, -1)
    reject(prob, 2, -1)
    assert prob(2, 2, 0) == 0
    # 独立对照 scipy.stats.poisson.sf，示例本身只用标准库。
    for n, mu, expected in [(0, 1e-18, 1e-18), (10, .14, 8.92366718612136e-18),
                            (745, 745, .490257594868945)]:
        assert math.isclose(prob(n, mu), expected, rel_tol=1e-11)
    a = run_path(str(root/'projects/A.py'))
    panel, positions = a['panel'](a['synthetic'](32)), []
    base = a['simulate'](panel, [20, 25], positions=positions)
    flat = next(r[1] for r in positions if r[0] == 25 and r[7] and not r[8])
    held = next(r[1] for r in positions if r[0] == 25 and r[8])
    del panel[31, flat]
    assert a['simulate'](panel, [20, 25]) == base
    del panel[31, held]
    reject(a['simulate'], panel, [20, 25])
    reject(a['interval'], [])
    reject(a['weights'], {'A1': math.nan}, True)
    for peak, at in [(100, 85), (1, .85), (100.2, 85.17), (1e6, 850000)]:
        for end in (at-.01, at, at+.01):
            dd = a['drawdown']([dict(initial_nav=peak, end_nav=end)])
            assert dd == report([peak, end])[0]
            assert (dd > a['DRAWDOWN_LIMIT']) == (end < at)

    b = run_path(str(root/'projects/B.py'))
    event, replay, skew = b['Event'], b['replay'], b['POLICIES'][2]
    reject(replay, [], skew)
    c = run_path(str(root/'projects/C.py'))
    c['check_timing']()
    model = c['replay']
    for names, p in [('AABC', .5), ('ABCD', math.nan), ('ABCD', 1.1)]:
        reject(model, [dict(day=1, asset=name, forecast=p) for name in names], 'forecast')
    # 四股多头，每股赚 10 至 13 厘，扣费后共 42 厘。第五笔只差一个浮点间距。
    long = [event(i, -1, .8, 0) for i in range(1, 5)]
    for u, dq, net in [(.945, 0, 158), (math.nextafter(.945, 0), -1, 134)]:
        result, rows = replay(long+[event(5, 1, 0, u)], skew)
        assert rows[4]['p_fill'] == .945 and rows[4]['dq'] == dq
        assert rows[-1]['inventory'] == 0 and rows[-1]['cash'] == result['net'] == net
    reject(replay, long+long[-1:], skew)
    reject(replay, [event(1, 0, .1, 0)], skew)
    reject(replay, [event(1, 1, .1, -.1)], skew)
    print('期权双边界、排队尾概率、回撤触线、逐笔成交及清仓通过')

def validate(work):
    check_book(work)
    research_checks(work)
    math_checks()
    application_checks()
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
        if sys.argv[1:] == ['--dev']:
            check_book(Path(folder))
            research_checks(Path(folder))
            math_checks()
            application_checks()
            for seed in ('2027', '2033'):
                run(Path(folder), 'projects/B.py', '--seed', seed)
            print('开发验收通过，未生成 A、C 留出期结果')
        elif sys.argv[1:]:
            raise SystemExit('用法 python tests/check.py [--dev]')
        else:
            validate(Path(folder))
