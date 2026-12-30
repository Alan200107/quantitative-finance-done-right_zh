"""Build a shared, answer-free navigation tree for the reader and GitHub."""
from html import escape
from urllib.parse import quote
from xml.etree import ElementTree

PAGES = 'https://alan200107.github.io/quantitative-finance-done-right_zh/#'


def _link(target, title, note=None):
    node = dict(title=title, target=target)
    if note:
        node['note'] = note
    return node


def _group(title, *children):
    return dict(title=title, children=list(children))


def _topic(topics, row, step=None):
    key = row['id']
    subject, prompt = topics[key]
    return _link(key if step else 's' + key, f'{step or key} · {subject}', prompt)


def _workshop(guide, topics, slug):
    w = guide['steps'][slug]
    titles = {
        'panel': '时间戳面板与泄漏测试',
        'pair': '五日模拟账本 · 配对与回撤',
        'factors': '独立月度归因 · OLS 与 HAC',
        'train': '先实作 · 四折训练与同成本比较',
        'monitor': '实作 · 校准、漂移与误停',
    }
    items = [_link(slug, '实作导读 · ' + w['title'])]
    items.extend(_topic(topics, u, i) for i, u in enumerate(w['units'], 1))
    if slug == 'panel':
        items.append(_link('versions', '选做 · 旧版晚到的反例', '最后收到与可见最高版本有何不同？'))
    if slug == 'factors':
        items.append(_link('data', 'Fama–French 真实月度数据',
                           '核对版本，与模拟选股账本分开报告'))
    return _group(titles.get(slug, w['title']), *items)


def _chapter(c, meta, workshop):
    n = c['n']
    labels = meta['chapters'][n]
    items = [_link('ch' + n, '岗位任务 · ' + c['title']),
             _link('quiz' + n, '章前诊断 · 3 题')]
    for unit in c['units']:
        for row in unit['rows']:
            items.append(_topic(meta['topics'], row))
            if row['id'] == '4.3':
                items.append(_link('sample', '周报任务 · 复核五日损益区间'))
            if row['id'] == 'M1.3':
                # Lock the walk-forward candidate before looking at the C.py example.
                items.append(workshop('train'))
    areas = [('lab', '实验'), ('code', '代码'), ('drill', '变式'), ('work', '交付')]
    items.append(_group('练习与交付',
                        *(_link(k + n, label + ' · ' + labels[k]) for k, label in areas),
                        _link('mock' + n, '面试 · ' + c['ask'])))
    return _group(c['num'] + ' · ' + labels['title'], *items)


def tree(parts, guide, meta):
    """Use the reader's stable IDs. Fail the build on missing or obsolete labels."""
    chapters = {c['n']: c for part in parts for c in part['chs']}
    math = guide['foundation']
    topics = meta['topics']
    ids = {r['id'] for c in [math, *chapters.values()] for u in c['units'] for r in u['rows']}
    ids.update(u['id'] for w in guide['steps'].values() for u in w['units'])
    for expected, labels in [(ids, topics), (set(chapters), meta['chapters'])]:
        if expected != set(labels):
            raise ValueError(f'请同步 source/map.json 中的编号 {sorted(expected ^ set(labels))}')
    for key, (subject, prompt) in topics.items():
        if not subject.strip() or not prompt.strip():
            raise ValueError(f'导图 {key} 缺少概念或应用提示')

    def workshop(slug):
        return _workshop(guide, topics, slug)

    def chapter(n):
        return _chapter(chapters[n], meta, workshop)

    def research(label, *numbers):
        return _group(label, *(chapter('R' + str(i)) for i in numbers))

    basics = {'0.1': '收益率与复利', '0.2': '概率与条件期望', '0.3': '波动与估计误差',
              '0.4': '线性代数与投影', '0.5': '微积分与约束优化'}
    exercises = ['复利与回本涨幅', '抛硬币的二项分布与条件概率', '用贝叶斯公式判断抽到的盒子',
                 '两个独立均匀变量的最大值', '几何分布与首次正面的等待时间', '零相关能否推出独立',
                 '复制样本对标准误的影响', '平方损失为何选均值', '重复特征与最小范数解', '有仓位上限的最小方差组合']
    whiteboard = ['次序统计量与尾积分', '状态递推与等待时间', '随机游走、首次触界与费用']
    return _group(
        'Quant 求职实战',
        _group('入门与学习路线',
               _link('setup', '环境、空白包与首次运行'),
               _link('diagnosis', '数学诊断与免修'),
               _link('roles', '按目标岗位调整顺序'),
               _link('fast', '第一周快速路线 · 12 小时'),
               _link('quick', '四笔机会 · 版本筛选与扣费'),
               _link('screen', '首次独立编程模拟 · 40 分钟'),
               _link('lunch', '随机午读与全部 12 节'),
               _link('first', '主线学习顺序'),
               _link('method', '逐章练法与项目安排'),
               _link('hours', '全书学习预算 · 主线 79 小时'),
               _link('review', '错题、收藏、笔记与记录备份')),
        _group('数学基础',
               _link('ch0', '第 0 章 · 本章导读'),
               *(_group(u['id'] + ' · ' + basics[u['id']],
                        *(_topic(topics, r) for r in u['rows'])) for u in math['units']),
               _group('经典课后题', _link('drill0', '课后题总览'),
                      *(_link(f'math{i}', f'{i} · {name}')
                        for i, (name, _) in enumerate(zip(exercises, math['extra'], strict=True), 1)))),
        _group('量化研究',
               research('01–03 · 交易决策、数据时点与选股', 1, 2, 3),
               research('04–05 · 抽样误差与多重检验', 4, 5),
               research('06–08 · 时序预测、组合与净值', 6, 7, 8)),
        _group('量化机器学习', chapter('M1'), chapter('M2')),
        _group('数据与执行实作', _link('tasks', '全部 8 组实作与空白包'),
               workshop('basics'), workshop('panel'), workshop('execution')),
        _group('项目与面试',
               _group('A · 选股核账与月度归因',
                      _link('A', '项目 A · 冻结选股规则与比较基准'),
                      workshop('pair'),
                      _link('audit', '评审 · 配对、回撤与行业内打乱得分'),
                      workshop('factors')),
               _group('C · 模型监控与停机损失',
                      _link('C', '项目 C · 区分固定基准和重训模型', '先完成 M1 四折训练与 M2 校准'),
                      workshop('monitor')),
               _link('B', '选读 B · 做市报价与库存上限', '同一订单流回放，限仓对回撤有何影响？'),
               _group('概率白板题', _link('board', '白板题总览'),
                      *(_link(f'board{i}', name, q['title'])
                        for i, (name, q) in enumerate(zip(whiteboard, guide['board'], strict=True), 4))),
               workshop('coding'),
               _link('interview', '项目汇报与追问')),
        _group('交易与定价 · 选读', chapter('T1'), chapter('T2'), chapter('D1')),
    )


def inline_formula(block):
    """GitHub may leave TeX unrendered in nested details. Reuse Pandoc's
    math tree with sub/sup tags, rejecting any unsupported notation.
    """
    root = ElementTree.fromstring(block).find('.//{*}semantics')[0]

    def emit(e):
        tag = e.tag.split('}')[-1]
        if tag in ('mi', 'mo', 'mn', 'mtext'):
            value = e.text
            if value == '*':
                return '∗'
            text = escape(value, quote=False)
            return f' {text} ' if value in ('=', '≤', '≥', '<', '±', '∧', '≠', '⊆') else text
        if tag == 'mspace':
            return ' '
        parts = [emit(c) for c in e]
        if tag in ('mrow', 'mstyle'):
            # Parentheses preserve the argument of log and the factor before a sum.
            for i, child in enumerate(e):
                if not child.tag.endswith('}mfrac'):
                    continue
                if i and parts[i-1].endswith('\u2061'):
                    parts[i] = '(' + parts[i] + ')'
                elif i+1 < len(parts) and parts[i+1].startswith(('∑', '∏')):
                    parts[i] = '(' + parts[i] + ') '
            return ''.join(parts)
        if tag == 'mover':
            return parts[0] + {'‾': '\u0305', '¯': '\u0305', '\u0302': '\u0302'}[parts[1]]
        if tag == 'msqrt':
            return '√(' + ''.join(parts) + ')'
        if tag == 'mfrac':
            return ' / '.join(f'({s})' if c.tag.endswith('}mrow') else s for c, s in zip(e, parts))
        if tag in ('msub', 'munder', 'msup', 'msubsup', 'munderover'):
            out = parts[0]
            if tag != 'msup':
                out += f'<sub>{parts[1]}</sub>'
            if tag not in ('msub', 'munder'):
                out += f'<sup>{parts[-1]}</sup>'
            return out + (' ' if tag.startswith('munder') else '')
        raise ValueError(f'无法转换复习卡公式 {tag}')

    return emit(root).replace('\u2061', '')


def markdown(root, cards):
    """Keep nested details flush left so GitHub does not render them as code."""
    lines = [f"# {root['title']} · 导图目录", '', f'[打开动态导图 ↗]({PAGES}map)', '',
             '展开概念可直接看公式、直觉和算例。需要推导、代码或练习时，再点「读原文」。', '']

    def emit(node):
        title = escape(node['title'], quote=False)
        if 'target' in node:
            label = title.replace('[', '&#91;').replace(']', '&#93;')
            note = '　' + escape(node['note'], quote=False) if 'note' in node else ''
            url = PAGES + quote(node['target'])
            card = cards.get(node['target'])
            if not card:
                lines.append(f"- [{label}]({url}){note}")
                return
            if lines[-1]:
                lines.append('')
            lines.extend(['<details>', f'<summary><strong>{title}</strong>{note}</summary>', '',
                          '**核心公式**　' + card['formula'], '',
                          '**直观理解**　' + escape(card['intuition'], quote=False), '',
                          '**应用例子**　' + escape(card['example'], quote=False), '',
                          f'[读原文 · {label} ↗]({url})', '', '</details>', ''])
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
