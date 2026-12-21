"""Book of Proof 노트(tex)를 블로그 글(_posts/*.md)로 바꾼다.

사용법:  python tools/tex2post.py 원본.tex 설정.yml 결과.md

tex 쪽 명령(\\stepl, \\whr, notetab, algbox ...)은 노트의 프리앰블에서 쓰는 것이고,
결과의 모양은 assets/css/math-note.css 가 정한다.
설정 파일에는 글 머리말(front), 첫머리와 끝에 붙일 글(intro, outro),
그림(figures: tikzpicture 순서대로 넣을 SVG 파일), 고칠 문구(replace),
다른 글로 거는 링크(links: 문구와 마크다운), \\sent 문장의 모양(sent)을 적는다.
"""
import re
import sys
from pathlib import Path

import yaml

src, conf, dst = map(Path, sys.argv[1:4])
cfg = yaml.safe_load(conf.read_text(encoding='utf-8'))
raw = src.read_text(encoding='utf-8')
raw = re.sub(r'(?<!\\)%.*', '', raw)
pre, body = raw.split(r'\begin{document}')
body = body.split(r'\end{document}')[0]

for old, new in cfg.get('replace', []):
    assert body.count(old) == 1, ('고칠 문구가 한 번 나와야 합니다', old, body.count(old))
    body = body.replace(old, new)


def group(s, i):
    """s[i] == '{' 인 묶음의 속 내용과 묶음 다음 위치."""
    assert s[i] == '{', s[i - 20:i + 20]
    d, j = 0, i
    while True:
        if s[j] == '\\':
            j += 2
            continue
        d += {'{': 1, '}': -1}.get(s[j], 0)
        j += 1
        if d == 0:
            return s[i + 1:j - 1], j


def command(s, name, n, fn):
    """인자가 n개인 명령 \\name 을 fn(인자들) 의 결과로 바꾼다."""
    pat, out, i = re.compile(r'\\' + name + r'(?![a-zA-Z])'), [], 0
    while m := pat.search(s, i):
        out.append(s[i:m.start()])
        j, args = m.end(), []
        for _ in range(n):
            while s[j].isspace():
                j += 1
            if s[j] == '{':
                a, j = group(s, j)
            else:  # \set0, \set\es 처럼 중괄호 없는 인자
                a = re.match(r'\\[a-zA-Z]+|.', s[j:], re.S)[0]
                j += len(a)
            args.append(a)
        s, i = s[:m.start()] + fn(*args) + s[j:], m.start()
    return ''.join(out) + s[i:]


def environment(s, name, fn, args=0):
    pat = re.compile(r'\\begin\{' + name + r'\}(.*?)\\end\{' + name + r'\}', re.S)

    def sub(m):
        t, got, j = m[1], [], 0
        if t.startswith('['):
            j = t.index(']') + 1
        for _ in range(args):
            a, j = group(t, j)
            got.append(a)
        return '\n\n' + fn(*got, t[j:].strip()) + '\n\n'
    return pat.sub(sub, s)


# ── 수식 ────────────────────────────────────────────────────
# 노트에서만 쓰는 인자 없는 약칭 (\\near, \\all ...). 글에 쓰는 것은 아래 "글자"에서 따로 바꾼다.
local = {m[1]: group(pre, m.end())[0] for m in re.finditer(r'\\newcommand\{\\(\w+)\}(?=\{)', pre)
         if m[1] not in ('rd', 'idea', 'keep')}
BOLD = {'R': r'\mathbb{R}', 'N': r'\mathbb{N}', 'Z': r'\mathbb{Z}', 'Q': r'\mathbb{Q}', 'es': r'\varnothing',
        'eps': r'\varepsilon', 'nt': r'{}\mathord{\sim\mkern3mu}'}  # 앞의 {} 가 없으면 \land 와 붙고, 간격이 밖에 있으면 ∼ 뒤에서 줄이 갈라진다.


def colored(t):
    """{\\color{Coral}...} 를 화면 밝기에 따라 색이 바뀌는 \\class 로 바꾼다."""
    while m := re.search(r'\{\\color\{(\w+)\}', t):
        a, j = group(t, m.start())
        t = t[:m.start()] + r'\class{mn-' + m[1].lower() + '}{' + a[len(m[0]) - 1:] + '}' + t[j:]
    return t


def math(t):
    for k, v in local.items():
        t = command(t, k, 0, lambda v=v: v)
    t = colored(t)
    t = command(t, 'set', 1, lambda a: r'\{' + a + r'\}')
    for k, v in BOLD.items():
        t = command(t, k, 0, lambda v=v: v)
    # kramdown 은 | 를 표의 칸막이로 읽는다.
    t = re.sub(r'\\\|(.+?)\\\|', r'\\lVert \1\\rVert ', t)
    t = re.sub(r'\|([^|]+)\|', r'\\lvert \1\\rvert ', t)
    assert '|' not in t and '{{' not in t and '{%' not in t, t
    return re.sub(r'\s+', ' ', t).strip()


store = []


def keep(t):
    store.append(t)
    return f'\x01{len(store) - 1}\x02'


def truth(m):
    """진리표(ttable)에서 수식 칸(C)에 $ 를 붙인다."""
    spec, j = group(m[1], 0)
    cols, out = [c for c in spec if c.isalpha()], []
    for row in re.split(r'\\\\', m[1][j:]):
        row = row.replace(r'\hline', '').strip()
        if row:
            head = re.match(r'(\\rowcolor\{\w+\})?\s*', row)[0]
            cells = [c.strip() for c in row[len(head):].split('&')]
            assert len(cells) == len(cols), row
            cells = [f'${c}$' if k == 'C' else re.sub(r'\\text\{([^{}]*)\}', r'\1', c) for k, c in zip(cols, cells)]
            out.append(head + ' & '.join(cells))
    return '\\begin{ttable}' + '\\\\\n'.join(out) + '\\end{ttable}'


body = re.sub(r'\{\\footnotesize\s*(\\begin\{ttable\}.*?\\end\{ttable\})\}', r'\1', body, flags=re.S)
body = re.sub(r'\\begin\{ttable\}(.*?)\\end\{ttable\}', truth, body, flags=re.S)
body = environment(body, 'align\\*', lambda t: keep('$$\n' + math(r'\begin{aligned}' + t + r'\end{aligned}') + '\n$$'))
body = re.sub(r'(?<!\\)\\\[(.*?)\\\]', lambda m: '\n\n' + keep('$$\n' + math(m[1]) + '\n$$') + '\n\n', body, flags=re.S)
figs = iter(cfg.get('figures', []))
body = environment(body, 'tikzpicture', lambda t: keep(
    '<div class="mn-fig">\n' + (conf.parent / next(figs)).read_text(encoding='utf-8').strip() + '\n</div>'))
assert next(figs, None) is None, '남은 그림이 있습니다'
body = re.sub(r'\$([^$]+)\$', lambda m: keep('$$' + math(m[1]) + '$$'), body)
for old, new in cfg.get('links', []):
    assert old in body, ('링크를 걸 문구가 없습니다', old)
    body = body.replace(old, keep(new))


# ── 글자 ────────────────────────────────────────────────────
def span(cls):
    return lambda t='': f'<span class="mn-{cls}">{t}</span>'


def bracket(cls):
    return lambda t: f'<span class="mn-{cls}">&#91;{t}&#93;</span>'


def tag(t):
    return '' if not t.strip() else f' <span class="mn-ref">{t}</span>'


def added(t):
    return span('hole')(t.replace('[', '&#91;').replace(']', '&#93;'))


def bold(t):
    t = re.sub(r'\\color\{\w+\}', '', t).strip()
    return f'**{t}**' if t else ''


def partlabs(m):
    """\\partlab{a}, \\partlab{b} ... 를 (a), (b) 목록으로 묶는다."""
    items = re.split(r'\\partlab\{(\w)\}', m[0])[1:]
    assert ''.join(items[::2]) == 'abcdefgh'[:len(items) // 2], items[::2]
    return '\n\n' + '\n'.join('1. ' + re.sub(r'\s+', ' ', x).strip() for x in items[1::2]) + '\n{: .mn-alpha }\n\n'


COLOR = {'Coral': 'goal', 'Accent': 'hyp', 'InkSoft': 'mut'}

s = body
s = re.sub(r'\{\\color\{SkyEdge\}\\rule\{\\linewidth\}\{[^{}]*\}\}', '', s)
# 끝에 작은 글씨로 붙인 답과 덧붙이는 말
s = re.sub(r'\{\\small\\noindent\s*(\\textbf\{답\.\})?(.*?)\\par\}',
           lambda m: ('\n\n\x06\n\n' if m[1] else '\n\n\x07') + (m[1] or '') + m[2] + ('\n\n\x08\n\n' if m[1] else '\n\n'), s, flags=re.S)
s = re.sub(r'(?:\\partlab\{\w\}(?:(?!\n\s*\n|\\partlab|\\end\{|\\par(?![a-z])).)*)+', partlabs, s, flags=re.S)
s = re.sub(r'\{\\footnotesize\\color\{Coral\}\[\\ \]\}', lambda m: bracket('why')('&nbsp;'), s)
s = re.sub(r'(?<!\\)\\ ', ' ', s)
s = re.sub(r'\{\\color\{Accent\}(\x01\d+\x02)\}', lambda m: span('qed')('■'), s)
s = re.sub(r'\{\\footnotesize(?:\\color\{\w+\})?\s*([^{}]*)\}', r'<small>\1</small>', s)
for name, n, fn in [
    ('thispagestyle', 1, lambda a: ''), ('bopbanner', 3, lambda a, b, c: ''), ('markboth', 2, lambda a, b: ''),
    ('orig', 1, lambda a: ''), ('bopneed', 1, lambda a: ''), ('hspace\\*', 1, lambda a: '\x03'),
    ('setlength', 2, lambda a, b: ''), ('renewcommand', 2, lambda a, b: ''), ('arrayrulecolor', 1, lambda a: ''),
    ('clearpage', 0, lambda: ''), ('noindent', 0, lambda: ''), ('small', 0, lambda: ''),
    ('hole', 1, lambda t: bracket('hole')(re.sub(r'^\s+|\s+$', '&nbsp;', t))), ('added', 1, added), ('whr', 1, tag),
    ('used', 1, lambda t: ' ' + bracket('why')(t)), ('sn', 1, lambda t: span('sn')(f'({t})')),
    ('hyp', 1, lambda t: span('hyp')('가정 ' + t)), ('goal', 1, lambda t: span('goal')('목표 ' + t)),
    ('doubt', 1, lambda t: span('goal')(t)), ('textcolor', 2, lambda c, t: span(COLOR[c])(t)),
    ('rul', 1, lambda t: f' <span class="mn-ref mn-rule">&#91;{t}&#93;</span>'), ('qedh', 0, lambda: ' ' + span('qed')('■')),
    ('rd', 0, lambda: ' <span class="mn-ref mn-read">읽기</span>'), ('idea', 0, lambda: ' <span class="mn-ref mn-red">**발상**</span>'),
    ('propn', 2, lambda n, t: f'\n\n{span("st")("명제 " + n)} {t}\n\n'), ('bopprop', 1, lambda t: f'\n\n{span("st")("명제")} {t}\n\n'),
    ('wbad', 1, lambda t: f'\n\n\x03{span("no")("✕")} {t}\n\n'), ('wgood', 1, lambda t: f'\n\n\x03{span("ok")("✓")} {t}\n\n'),
    ('wgap', 0, lambda: ''), ('vspace', 1, lambda a: ''), ('addvspace', 1, lambda a: ''), ('nobreak', 0, lambda: ''),
    ('raggedright', 0, lambda: ''), ('quad', 0, lambda: '&emsp;'),
    ('stepl', 2, lambda n, t: f'\n\n\x04\n\n{span("sn")(f"({n})")} {t}\n\n\x05\n\n'),
    ('textbf', 1, bold), ('emph', 1, lambda t: '**증명.**' if t == '증명.' else f'*{t}*'),
    ('pfl', 0, lambda: '\n\n'), ('pf', 0, lambda: '\n\n**증명.** '), ('qedb', 0, lambda: ' ' + span('qed')('■')),
    ('newline', 0, lambda: '<br>'), ('medskip', 0, lambda: '\n\n'), ('par', 0, lambda: '\n\n'),
    ('til', 1, lambda a: '~'), ('enspace', 0, lambda: ' '),
    ('algt', 3, lambda k, e, t: f'\n\n**{k}** <small>{e}</small> {t}\n\n'),
    ('sent', 1, lambda t: f'\n\n{t}\n{{: .{cfg.get("sent", "mn-sent")} }}\n\n'),
    ('pp', 1, span('pp')), ('st', 1, span('st')), ('term', 2, lambda t, e: f'**{t}**({e})'),
    ('worktitle', 1, lambda t: f'<cite>{t}</cite>'), ('dots', 0, lambda: '…'),
    ('figcap', 1, lambda t: f'\n\n{t}\n{{: .mn-figcap }}\n\n'),
]:
    s = command(s, name, n, fn)
s = s.replace('``', '“').replace("''", '”').replace('…{}', '…').replace('--', '–')
# 잇달아 나오는 증명 단계는 한 덩어리로 묶는다.
s = re.sub(r'\x05\s*\x04', '', s)
s = s.replace('\x04', '<div class="mn-steps" markdown="1">').replace('\x05', '</div>')


# ── 덩어리 ──────────────────────────────────────────────────
def box(cls, cap=None):
    def fn(t):
        head = f'{cap}\n{{: .mn-cap }}\n\n' if cap else ''
        return f'<div class="mn-box mn-{cls}" markdown="1">\n\n{head}{t}\n\n</div>'
    return fn


def rows(t):
    t = t.replace(r'\hline', '')
    for i, r in enumerate(re.split(r'\\\\', t)):
        if r.strip():
            # 색을 준 첫 줄은 표의 머리이고, 그 밖의 줄은 눈에 띄게 칠한 줄이다.
            hd, mark = r'\rowcolor' in r and i == 0, r'\rowcolor' in r and i > 0
            r = re.sub(r'\\rowcolor\{\w+\}', '', r)
            m = re.search(r'\\multicolumn\{(\d)\}', r)
            if m:
                r = command(r, 'multicolumn', 3, lambda a, b, c: c + '&' * (int(a) - 1))
            cells = [re.sub(r'\s+', ' ', c).strip() for c in re.split(r'&(?!#|nbsp;|emsp;)', r)]
            # 색칠한 칸
            cells = [re.sub(r'^\\cellcolor\{(Sky|Peach)\w*[^}]*\}(.*)$', lambda m: span('cell mn-cell-' + m[1].lower())(m[2].strip()), c)
                     for c in cells]
            if mark:  # 색칠한 줄
                cells[0] = span('mark')(cells[0])
            yield hd, cells


def table(t):
    out = []
    for hd, c in rows(t):
        if hd:
            c = [re.sub(r'^\*\*(.*)\*\*$', r'\1', x) for x in c]
        out.append('| ' + ' | '.join(c) + ' |')
        if hd:
            out.append('|' + ' --- |' * len(c))
    return '\n'.join(out)


def listing(mark):
    def fn(t):
        items = [re.sub(r'\s+', ' ', x).strip() for x in t.split(r'\item')[1:]]
        # 수식 하나뿐인 항목은 kramdown 이 한 줄 수식으로 읽으므로 앞에 이음표를 둔다.
        items = [re.sub(r'^\x01\d+\x02$', '\u2060\\g<0>', x) for x in items]
        return '\n'.join(f'{mark} {x}' for x in items)
    return fn


s = environment(s, 'notetab', lambda spec, t: table(t), 1)
s = environment(s, 'tabular', lambda spec, t: table(t), 1)
s = environment(s, 'ttable', lambda t: f'<div class="mn-tt" markdown="1">\n\n{table(t)}\n\n</div>')
s = re.sub(r'\\(begin|end)\{center\}', '\n\n', s)
s = environment(s, 'itemize', listing('-'))
s = re.sub(r'\\begin\{multicols\}\{\d\}|\\end\{multicols\}', '\n\n', s)
# (a), (b) 로 매기는 목록
s = re.sub(r'\\begin\{enumerate\}\[label=\(\\alph\*\)[^\]]*\](.*?)\\end\{enumerate\}',
           lambda m: '\n\n' + listing('1.')(m[1]) + '\n{: .mn-alpha }\n\n', s, flags=re.S)
s = environment(s, 'enumerate', listing('1.'))
s = environment(s, 'tcolorbox', box('plain'))
s = environment(s, 'askbox', box('prop', '물음'))
s = environment(s, 'propbox', box('prop', cfg.get('propcap', '명제')))
s = environment(s, 'refbox', box('prop', cfg.get('refcap')))
s = environment(s, 'bopfactu', box('prop'))
s = environment(s, 'algbox', box('alg', '현대대수학의 말'))
s = environment(s, 'ledger', lambda cap, t: box('plain mn-ledger', cap)(t), 1)
s = environment(s, 'pfframe', box('plain mn-sk'))
s = environment(s, 'keybox', box('key'))
s = s.replace('\x06', '<div class="mn-ans" markdown="1">').replace('\x08', '</div>')

nsec, npara = 0, 0


def heading(m):
    global nsec, npara
    if m[1] == 'section':
        nsec, npara = nsec + 1, 0
        return f'\n\n## {nsec}. {m[2]} {{#s{nsec}}}\n\n'
    npara += 1
    title = m[2] if m[1] else f'감 잡기 {m[3]}: {m[4].rstrip(".")}'
    return f'\n\n### {title} {{#s{nsec}-{npara}}}\n\n'


s = re.sub(r'\\(section|para)\{([^{}]*)\}|\\ask\{([^{}]*)\}\{([^{}]*)\}', heading, s)

# ── 문단 정리 ───────────────────────────────────────────────
total, out = nsec, []
for p in re.split(r'\n\s*\n', s):
    p = p.strip()
    if not p:
        continue
    if not re.match(r'(\||- |1\. |<div|</div)', p) and not re.search(r'\n\{: ', p):
        p = re.sub(r'\s+', ' ', p)
    if '\x03' in p:
        p = p.replace('\x03', '').strip() + '\n{: .mn-in }'
    if '\x07' in p:
        p = p.replace('\x07', '').strip() + '\n{: .mn-note }'
    if not p.startswith('#'):
        # "8절" 은 이 글의 절, "8.2절" 은 원서의 절
        p = re.sub(r'(?<![\d.\-])(\d{1,2})절', lambda m: f'[{m[0]}](#s{m[1]})' if int(m[1]) <= total else m[0], p)
    out.append(re.sub(r'[ \t]{2,}', ' ', p))
s = '\n\n'.join(out)
while '\x01' in s:
    s = re.sub(r'\x01(\d+)\x02', lambda m: store[int(m[1])], s)

# 수식과 바로 뒤의 조사·문장 부호가 다른 줄로 갈라지지 않게 보이지 않는 이음표(U+2060)를 넣는다.
s = re.sub(r'(\$\$[^$\n]+\$\$)(?=[가-힣,.)”])', '\\1\u2060', s)
# 여는 따옴표·괄호 뒤에서는 이음표가 듣지 않아서 한 덩어리로 묶는다.
s = re.sub(r'[“(]\$\$[^$\n]+\$\$', r'<span class="mn-nb">\g<0></span>', s)

# 바꾸지 못한 tex 명령이 남아 있으면 멈춘다.
left = re.sub(r'\$\$.*?\$\$|\\\(.*?\\\)', '', s, flags=re.S)
assert not re.search(r'\\[a-zA-Z]+|[\x00-\x08]', left), re.findall(r'.{20}\\[a-zA-Z]+.{20}', left)[:5]
assert '{{' not in s and '{%' not in s

text = f"---\n{cfg['front']}---\n\n{cfg['intro'].strip()}\n\n{s}\n\n{cfg['outro'].strip()}\n"
dst.write_text(text, encoding='utf-8', newline='\n')
print(dst.name, '절', total, '수식', s.count('$$') // 2, '표', len(re.findall(r'^\|(?: --- \|)+$', s, re.M)))
