"""生成单文件教材。运行 python3 build.py，或加 --check 验证版本。"""
from pathlib import Path
from urllib.parse import unquote
import base64
import html
import json
import random
import re
import subprocess
import sys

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
def links(m):
    path=unquote(m[1])
    if path.startswith('#'):
        return m[0]
    if path.startswith('第11章试做/'):
        f='projects/audit/'+path.split('/')[1]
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
    # 第 0 章按概念回查，不参与岗位题库的随机排列或实验编号。
    raw=read('chapters/00.md')
    raw=re.sub(r'\]\((\d{2})\.md\)',lambda m:f'](#ch{int(m[1])})',raw)
    text,tasks=raw.split('\n## 经典课后题\n')
    intro,*sections=re.split(r'^## ',text,flags=re.M)
    title,opening=intro.split('\n',1)
    data=dict(n=0,num='0',title=title.split('　',1)[1],role='intro',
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

def build():
    parts=json.loads(read('source/outline.json'))
    questions=[s.split('|') for s in read('source/quiz.txt').splitlines() if s.strip()]
    assert len(questions)==84 and all(len(r)==5 for r in questions)
    rng=random.Random(17)
    for part in parts:
        for ch in part['chs']:
            n=ch['n']
            ch['quiz']=[]
            for q,a,b,c,ex in questions[3*n-3:3*n]:
                opts=[a,b,c]
                rng.shuffle(opts)
                ch['quiz'].append({'q':q,'opts':opts,'correct':opts.index(a),'ex':ex})
            raw=read('chapters/'+ch['num']+'.md')
            sections=re.split(r'^## (?:实战复盘|动手实现|变式练习|面试追问)\s*$',raw,flags=re.M)
            assert len(sections)==5,n
            main,job,code,extra,mock=sections
            lessons=re.split(r'^### +',main.strip(),flags=re.M)[1:]
            rows=[r for u in ch['units'] for r in u['rows']]
            assert len(lessons)==len(rows)==6,n
            for r,lesson in zip(rows,lessons):
                title,body=lesson.split('\n',1)
                assert title.startswith(r['id']+' '),(n,title)
                r['question']=title[len(r['id']):].strip()
                r['body']=md(body)
                r['desc']=md(r['desc'])
            ch['q']=md(ch['q'])
            ch['why']=md(ch['why'])
            ch['check']=md(ch['check'])
            ch['job']=md(job)
            ch['code']=md(code)
            ch['mock']=md(mock)
            ch['extra']=[exercise(x) for x in re.split(r'^### +',extra,flags=re.M)[1:]]
            assert len(ch['extra'])==2,n
            scripts=re.findall(r'```python\s*\n(.*?)\n```',code,re.S)
            assert len(scripts)==1,(n,len(scripts))
            output('examples/'+ch['num']+'.py',scripts[0].strip()+'\n')
            ch['script']=binary('examples/'+ch['num']+'.py')
    guide={file.stem:md(file.read_text(encoding='utf-8')) for file in sorted((ROOT/'source').glob('*.md'))}
    guide['foundation']=foundation()
    projects={f.name:binary(f) for f in sorted((ROOT/'projects').glob('*.py'))}
    blocks=render()
    book=re.sub(r'%%FRAG(\d+)%%',lambda m:dump(blocks[int(m[1])])[1:-1],dump([parts,guide,projects]))
    page=read('assets/template.html').replace('/*STYLE*/',read('assets/site.css')).replace('/*CONTENT*/',book)
    page=page.replace('/*SCRIPTS*/',read('assets/labs.js')+'\n'+read('assets/site.js'))
    assert '%%FRAG' not in page
    output('index.html',page)
    print(f'第 0 章 + {len(parts)} 篇 · 共 {1+sum(len(p["chs"]) for p in parts)} 章 · {len(blocks)} 个排版片段 · {len(page.encode())} 字节')
if __name__=='__main__':
    build()
