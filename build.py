"""生成单文件教材。运行 python3 build.py，或加 --check 验证版本。"""
from pathlib import Path
from urllib.parse import unquote
import base64
import io
import zipfile
import json
import re
import subprocess
import sys
import mindmap

ROOT=Path(__file__).resolve().parent
def read(f):
    return (ROOT/f).read_text(encoding='utf-8')
def output(f, s):
    if '--check' in sys.argv:
        if read(f)!=s:
            raise ValueError('需要重新生成 '+f)
    else:
        (ROOT/f).write_text(s,encoding='utf-8')
def dump(obj):
    return json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
def binary(path):
    return base64.b64encode((ROOT/path).read_bytes()).decode()
COURSE_LINKS = {
    "https://alan200107.github.io/LLM-done-right_zh/#unit-25-read-3",
    "https://alan200107.github.io/LLM-done-right_zh/projects/fast.html",
    "https://alan200107.github.io/operations-research-done-right_zh/#ch05-s12",
    "https://alan200107.github.io/operations-research-done-right_zh/#cA-s11",
}

def links(m):
    path=unquote(m[1])
    if path in COURSE_LINKS:
        return m[0]+' target="_blank" rel="noopener noreferrer"'
    if path.startswith('#') or path=='https://mba.tuck.dartmouth.edu/pages/faculty/Ken.French/data_library.html':
        return m[0]
    if path in ('../examples/core04.py','../projects/audit/任务单.md','../projects/audit/daily_pnl.csv'):
        f=path[3:]
        return 'href="data:application/octet-stream;base64,'+binary(f)+'" download="'+Path(f).name+'"'
    raise ValueError(path)

chunks=[]
def md(s):
    chunks.append(s.strip())
    return '%%FRAG'+str(len(chunks)-1)+'%%'
def render():
    # 用 MathML 保留公式的可复制原文，离线阅读无需加载脚本或字体。
    src='\n\n--QUANTFRAGMENTEND--\n\n'.join(chunks)
    result=subprocess.run(['pandoc','-f','markdown-smart-auto_identifiers+tex_math_dollars','-t','html5','--mathml','--syntax-highlighting=none','--wrap=none'],input=src,text=True,capture_output=True,check=True)
    if result.stderr:
        raise ValueError(result.stderr[:4000])
    blocks=result.stdout.split('<p>--QUANTFRAGMENTEND--</p>')
    assert len(blocks)==len(chunks),(len(chunks),len(blocks))
    def format_block(block):
        block=re.sub(r'<colgroup>.*?</colgroup>','',block.strip(),flags=re.S)
        block=re.sub('href="([^"]+)"',links,block)
        block=block.replace('<table','<div class="scrolltable" tabindex="0"><table').replace('</table>','</table></div>')
        return block
    return [format_block(b) for b in blocks]

def exercise(text):
    title,body=text.strip().split('\n',1)
    q,hint,ans=re.split(r'(?m)^\*\*(?:提示|解答)\*\*[ \t　]*',body,maxsplit=2)
    return {'title':title,'q':md(q),'hint':md(hint),'ans':md(ans)}

def foundation():
    # 第 0 章按概念分组，使用独立的经典课后题。
    raw=read('chapters/00.md')
    def chapter_link(m):
        dest = 'R' + str(int(m[1][4:])) if m[1].startswith('core') else m[1]
        return f'](#ch{dest})'
    raw=re.sub(r'\]\((core\d\d|[MTD]\d)\.md\)',chapter_link,raw)
    text,tasks=raw.split('\n## 经典课后题\n')
    intro,*sections=re.split(r'^## ',text,flags=re.M)
    title,opening=intro.split('\n',1)
    data=dict(n='0',num='0',title=title.split('　',1)[1],role='intro',
              concept='收益与复利、概率、统计、线性代数、微积分与优化',
              opening=md(opening),units=[],quiz=[])
    for i,section in enumerate(sections,1):
        heading,*items=re.split(r'^### ',section,flags=re.M)
        number,label=heading.strip().split(' ',1)
        assert number==f'0.{i}'
        unit=dict(id=number,title=label,rows=[])
        for j,item in enumerate(items,1):
            heading,body=item.strip().split('\n',1)
            code,name=heading.split(' ',1)
            assert code==f'{number}.{j}'
            unit['rows'].append(dict(id=code,title=name,question=name,tag='基础',body=md(body)))
        data['units'].append(unit)
    tasks=re.sub(r'\b0\.\d\.\d\b',r'[\g<0>](#s\g<0>)',tasks)
    data['extra']=[exercise(q) for q in re.split(r'^### ',tasks,flags=re.M)[1:]]
    assert len(data['units'])==5 and all(len(u['rows'])==2 for u in data['units'])
    assert len(data['extra'])==10
    return data

def workload():
    """章首用时取自两张必学表，项目阶段只计一次。"""
    def table(name):
        return {k:float(v) for k,v in re.findall(
            r'^\| \[[^]]+\]\(#(\w+)\) \| ([\d.]+) \|',read(f'source/{name}.md'),re.M)}
    hours=table('hours')
    assert len(hours)==16 and sum(hours.values())==79
    chapters={k[2:]:v for k,v in table('method').items()}
    for key,group in [('R','research'),('M','ml')]:
        assert sum(v for k,v in chapters.items() if k.startswith(key))==hours[group]
    return {**hours,**chapters,'0':hours['diagnosis'],'T1':2.75,'T2':3,'D1':3.25,
            'A':hours['pair']+hours['factors']+hours['data'],'B':4.5,'C':hours['monitor']}

def workshops():
    """只把明确列出的教学脚本打包，不遍历本地数据或个人作业。"""
    titles={'basics':'Python 表格预热','panel':'时间戳面板与泄漏',
            'execution':'成交与未成交成本','pair':'A · 配对核账与回撤',
            'factors':'A · OLS、HAC 与归因','train':'逐折训练与同成本比较',
            'monitor':'C · 校准、漂移与误停','coding':'现场编程三题'}
    blank=['requirements.txt','practice/cases.py','practice/factor_data.py','practice/fetch_french.py']
    blank.extend(['practice/quick.py','practice/check_quick.py'])
    answers=['practice/answers/quick.py']
    steps={}
    for slug,title in titles.items():
        intro,*sections=re.split(r'^### +',read(f'practice/{slug}.md'),flags=re.M)
        assert not intro.strip() and len(sections)==3,slug
        units=[]
        for i,section in enumerate(sections,1):
            heading,body=section.split('\n',1)
            units.append(dict(id=slug+str(i),title=heading,body=md(body)))
        steps[slug]=dict(slug=slug,title=title,units=units,solution=md(read(f'practice/answers/{slug}.md')))
        if slug!='execution':
            blank.extend([f'practice/{slug}.py',f'practice/check_{slug}.py'])
            answers.append(f'practice/answers/{slug}.py')
            steps[slug]['reference']=md('```python\n'+read(answers[-1])+'\n```')
    def archive(paths):
        buffer=io.BytesIO()
        with zipfile.ZipFile(buffer,'w') as z:
            for path in paths:
                info=zipfile.ZipInfo(path)
                info.create_system=3
                info.external_attr=0o100644<<16
                z.writestr(info,(ROOT/path).read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
        return base64.b64encode(buffer.getvalue()).decode()
    return steps,dict(blank=archive(blank),reference=archive(blank+answers))

def build():
    parts=json.loads(read('source/outline.json'))
    for part in parts:
        for ch in part['chs']:
            n=ch['n']
            filename='core'+ch['num'] if n.startswith('R') else n
            ch['role']=n[0]
            raw=read(f'chapters/{filename}.md')
            sections=re.split(r'^## (?:实战复盘|动手实现|变式练习|面试追问)\s*$',raw,flags=re.M)
            assert len(sections)==5,n
            main,job,code,extra,mock=sections
            lessons=re.split(r'^### +',main.strip(),flags=re.M)[1:]
            prefix=str(int(n[1:])) if n.startswith('R') else n
            rows=[]
            for i,lesson in enumerate(lessons,1):
                title,body=lesson.split('\n',1)
                number,name=title.split(' ',1)
                assert number==f'{prefix}.{i}',(n,title)
                rows.append(dict(id=number,title=name,question=name,body=md(body)))
            assert rows and len(ch['quiz'])==3
            ch['units']=[dict(rows=rows)]
            for key in ('q','why'):
                ch[key]=md(ch[key])
            ch.update(job=md(job),code=md(code),mock=md(mock))
            ch['extra']=[exercise(x) for x in re.split(r'^### +',extra,flags=re.M)[1:]]
            assert len(ch['extra'])==2,n
            scripts=re.findall(r'\x60{3}python\s*\n(.*?)\n\x60{3}',code,re.S)
            assert len(scripts)==1,(n,len(scripts))
            output(f'examples/{filename}.py',scripts[0].strip()+'\n')
            ch['script']=binary(f'examples/{filename}.py')
            ch['filename']=filename+'.py'
    guide={file.stem:md(file.read_text(encoding='utf-8')) for file in sorted((ROOT/'source').glob('*.md')) if file.stem!='board'}
    guide['durations']=workload()
    guide['steps'],guide['packs']=workshops()
    prompt,task=read('practice/quick.md').split('<!-- task -->')
    guide['quick']=dict(prompt=md(prompt),task=md(task),solution=md(read('practice/answers/quick.md')),
                        reference=md('```python\n'+read('practice/answers/quick.py')+'\n```'))
    guide['foundation']=foundation()
    guide['legacy']=json.loads(read('source/legacy.json'))
    guide['board']=[exercise(x) for x in re.split(r'^### +',read('source/board.md'),flags=re.M)[1:]]
    assert len(guide['board'])==3
    meta=json.loads(read('source/map.json'))
    guide['map']=mindmap.tree(parts,guide,meta)
    cards={}
    for path in sorted((ROOT/'source/review').glob('*.json')):
        for key,card in json.loads(read(path)).items():
            if key in cards or set(card)!={'formula','intuition','example'} or not all(
                    isinstance(v,str) and v.strip() and '\n' not in v for v in card.values()):
                raise ValueError(f'重复或无效的复习卡 {path.name} {key}')
            cards[key]=card
    if cards.keys()!=meta['topics'].keys():
        raise ValueError(f"复习卡与小节不符 {sorted(cards.keys() ^ meta['topics'].keys())}")
    # Match the existing hash IDs. Keep reviews out of progress and answer-blind search.
    cards={('s'+k if '.' in k else k):v for k,v in cards.items()}
    guide['cards']={k:dict(c,formula=md('$$'+c['formula']+'$$')) for k,c in cards.items()}
    output('assets/map-preview.svg',mindmap.preview(guide['map']))
    # 忽略学习者另存的脚本，只嵌入三份公开基准。
    projects={name:binary('projects/'+name) for name in ('A.py','B.py','C.py')}
    blocks=render()
    for key,card in cards.items():
        fragment=guide['cards'][key]['formula'].removeprefix('%%FRAG').removesuffix('%%')
        card['formula']=mindmap.inline_formula(blocks[int(fragment)])
    output('MINDMAP.md',mindmap.markdown(guide['map'],cards))
    book=re.sub(r'%%FRAG(\d+)%%',lambda m:dump(blocks[int(m[1])])[1:-1],dump([parts,guide,projects]))
    page=read('assets/template.html').replace('/*STYLE*/',read('assets/site.css')+'\n'+read('assets/map.css')).replace('/*CONTENT*/',book)
    page=page.replace('/*SCRIPTS*/','\n'.join(read('assets/'+f+'.js') for f in ('labs','map','site')))
    assert '%%FRAG' not in page
    output('index.html',page)
    print(f'第 0 章 + 8 章研究主线 + 5 章岗位专题 · {len(blocks)} 个排版片段 · {len(page.encode())} 字节')
if __name__=='__main__':
    build()
