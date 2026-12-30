"""Build a shared, answer-free navigation tree for the reader and GitHub."""
from html import escape
from urllib.parse import quote

PAGES = 'https://alan200107.github.io/quantitative-finance-done-right_zh/#'


def _link(target, title):
    return dict(title=title, target=target)


def _group(title, *children):
    return dict(title=title, children=list(children))


def _section(row):
    return _link('s' + row['id'], row['id'] + ' · ' + row['title'])


def _chapter(c):
    areas = [('quiz', '章前诊断'), ('lab', '数值实验'), ('code', '动手实现与代码下载'),
             ('drill', '变式练习'), ('work', '工作交付与笔记'), ('mock', '模拟面试')]
    return _group(
        c['num'] + ' · ' + c['concept'],
        _link('ch' + c['n'], '岗位任务 · ' + c['title']),
        *(_section(row) for unit in c['units'] for row in unit['rows']),
        _group('练习与交付', *(_link(prefix + c['n'], title) for prefix, title in areas)),
    )


def _topic(part):
    chapters = part['chs']
    label = chapters[0]['num'] + '–' + chapters[-1]['num'] + ' · ' + part['title']
    return _group(label, *map(_chapter, chapters))


def _workshop(w):
    slug = w['slug']
    items = [_link(slug, '实作导读')]
    items.extend(_link(u['id'], f"{i} · {u['title']}") for i, u in enumerate(w['units'], 1))
    if slug == 'panel':
        items.append(_link('versions', '迟到旧版对照 · 选做'))
    if slug == 'factors':
        items.append(_link('data', '复跑真实行业与因子数据'))
    return _group(w['title'], *items)


def tree(parts, guide):
    """Use the same chapter, question and workshop IDs as assets/site.js."""
    groups = {part['id']: part for part in parts}
    math = guide['foundation']
    return _group(
        'Quant 求职实战',
        _group('入门与学习路线',
               _link('setup', '环境、空白包与首次运行'),
               _link('diagnosis', '数学诊断与免修'),
               _link('roles', '按目标岗位调整顺序'),
               _link('fast', '第一周快速路线'),
               _link('quick', '四笔机会 · 独立小交付'),
               _link('screen', '首次独立编程模拟'),
               _link('lunch', '随机午读与全部 12 节'),
               _link('first', '主线学习顺序'),
               _link('method', '逐章练法与项目安排'),
               _link('hours', '全书学习预算'),
               _link('review', '错题、收藏、笔记与记录备份')),
        _group('数学基础',
               _link('ch0', '第 0 章 · 本章导读'),
               *(_group(u['id'] + ' · ' + u['title'], *map(_section, u['rows']))
                 for u in math['units']),
               _group('经典课后题', _link('drill0', '课后题总览'),
                      *(_link(f'math{i}', f"{i} · {q['title']}")
                        for i, q in enumerate(math['extra'], 1)))),
        _group('量化研究', *(_topic(groups[k]) for k in ('research', 'evidence', 'portfolio'))),
        _group('量化机器学习', *map(_chapter, groups['ml']['chs'])),
        _group('独立编程实作', _link('tasks', '全部实作'),
               *map(_workshop, guide['steps'].values())),
        _group('项目与面试',
               _link('sample', '复核周报 · 第 4 章练习'),
               _link('A', '项目 A · 复核一条选股信号'),
               _link('audit', '项目 A · 评审清单'),
               _link('C', '项目 C · 检验模型的可靠性'),
               _link('B', '项目 B · 回放做市商的订单流（选读）'),
               _group('概率白板题', _link('board', '白板题总览'),
                      *(_link(f'board{i}', q['title']) for i, q in enumerate(guide['board'], 4))),
               _link('interview', '项目汇报与追问')),
        _group('交易与定价 · 选读',
               *(_chapter(c) for k in ('trading', 'pricing') for c in groups[k]['chs'])),
    )


def markdown(root):
    """Keep nested details flush left so GitHub does not render them as code."""
    lines = [f"# {root['title']} · 导图目录", '', f'[打开动态导图 ↗]({PAGES}map)', '']

    def emit(node):
        title = escape(node['title'], quote=False)
        if 'target' in node:
            label = title.replace('[', '&#91;').replace(']', '&#93;')
            lines.append(f"- [{label}]({PAGES}{quote(node['target'])})")
            return
        if lines[-1]:
            lines.append('')
        lines.extend(['<details>', f'<summary><strong>{title}</strong></summary>', ''])
        for child in node['children']:
            emit(child)
        if lines[-1]:
            lines.append('')
        lines.extend(['</details>', ''])

    for branch in root['children']:
        emit(branch)
    return '\n'.join(lines)
def preview(root):
    """README preview of the same default open branches as a large screen."""
    width, height = 1312, 422
    nodes, edges = [], []
    palette = ['#515574', '#3e4857', '#344843', '#344357']

    def draw(node, x, y, w, depth, parent=None, opened=False):
        if parent:
            a, b = parent
            mid = (a+x)/2
            stroke = ['#a6b1ff', '#a1c9d9', '#9cd4c3'][depth-1]
            edges.append(f'<path d="M{a} {b} C{mid} {b} {mid} {y} {x} {y}" stroke="{stroke}"/>')
        h = 42 if depth else 58
        end = x+w+20
        nodes.append(f'<g transform="translate({x} {y})" fill="{palette[depth]}">'
                     f'<rect width="{w}" height="{h}" y="{-h//2}" rx="9" stroke="#ffffff" stroke-opacity=".16"/>'
                     f'<text x="{w/2}" y="{6 if depth else 8}" fill="#f7f8fb" font-size="{16 if depth else 22}">'
                     f'{escape(node["title"])}</text>'
                     f'<circle cx="{w+20}" r="12"/>'
                     f'<path transform="translate({w+20} 0) scale({-1 if opened else 1} 1)" '
                     'd="M-2 -4L2 0L-2 4" fill="none" stroke="white" stroke-width="1.8"/></g>')
        return end, y

    start = draw(root, 22, 211, 210, 0, opened=True)
    for i, branch in enumerate(root['children']):
        hub = draw(branch, 302, 49+i*54, 170, 1, start, i == 2)
        if i == 2:
            for j, topic in enumerate(branch['children']):
                sub = draw(topic, 548, 157+j*60, 286, 2, hub, j == 0)
                if j == 0:
                    for k, ch in enumerate(topic['children']):
                        draw(ch, 910, 97+k*60, 350, 3, sub)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            'font-family="PingFang SC, Microsoft YaHei, sans-serif" text-anchor="middle" font-weight="550">\n'
            '<title>Quant 求职实战 · 全书思维导图</title>\n'
            '<rect width="100%" height="100%" rx="16" fill="#20242b"/>\n'
            '<g fill="none" stroke-width="1.7">\n'+'\n'.join(edges)+'\n</g>\n'+'\n'.join(nodes)+'\n</svg>\n')
