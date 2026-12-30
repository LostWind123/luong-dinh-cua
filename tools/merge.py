"""Merge three OCR passes into clean, structured pages.
usage: merge.py <work_dir> <out.json>
work_dir: img/p-NNN.jpg  vi/*.jsonl (Apple Vision)  tb/NNN.txt (tesseract best)  tf/NNN.tsv (tesseract fast)
out: {page: [{k: kind, t: text, y: top, full: last line reaches the right margin}]}"""
import json, math, re, sys, unicodedata
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from difflib import SequenceMatcher
from pathlib import Path
from statistics import median
import numpy as np
from PIL import Image

W = Path(sys.argv[1])
NFC = lambda s: unicodedata.normalize('NFC', s)
bare = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('đ', 'd')) if c.isalnum())
core = lambda s: s.strip('.,;:!?()[]"\'“”‘’*-–…').lower()

def rows(items):
    """Group boxes (x, y, w, h, text) into visual lines."""
    out = []
    for it in sorted(items, key=lambda i: i[1] + i[3] / 2):
        c = it[1] + it[3] / 2
        for r in reversed(out[-3:]):
            if abs(r['c'] - c) < 17 and all(it[0] >= o[0] + o[2] - 25 or it[0] + it[2] <= o[0] + 25 for o in r['i']):
                r['i'].append(it); r['c'] = sum(o[1] + o[3] / 2 for o in r['i']) / len(r['i']); break
        else: out.append(dict(c=c, i=[it]))
    for r in out: r['i'].sort()
    return sorted(out, key=lambda r: r['c'])

def tess(path):
    out = []
    for l in path.read_text().splitlines()[1:]:
        f = l.split('\t')
        if f[0] == '5' and f[11].strip() and float(f[10]) > 15 and int(f[9]) < 110:
            out.append((*map(int, f[6:10]), NFC(f[11].strip())))
    return out

def align(base, other):
    """For each base token: the matching token of `other`, or None."""
    m, ex = [None] * len(base), {}
    sm = SequenceMatcher(None, [bare(t) or t for t in base], [bare(t) or t for t in other], autojunk=False)
    for tag, a, b, c, d in sm.get_opcodes():
        if tag == 'equal' or (tag == 'replace' and b - a == d - c):
            for k in range(b - a): m[a + k] = other[c + k]
        elif tag != 'insert': ex[a, b] = other[c:d]
        else: ex[a, a] = other[c:d]
    return m, ex

def raw_page(p):
    im = np.asarray(Image.open(W / f'img/p-{p-1:03d}.jpg').convert('L'))
    a, b = NFC((W / f'tb/{p-1:03d}.txt').read_text()).split(), tess(W / f'tf/{p-1:03d}.tsv')
    lines = []
    tb = rows(b)
    for r in rows([(l['x'], l['y'], l['w'], l['h'], NFC(l['t'])) for l in VI[p]]):
        x0, x1 = r['i'][0][0], max(i[0] + i[2] for i in r['i'])
        toks = [t for i in r['i'] for t in i[4].split()]
        def near(rs):
            c = [q for q in rs if abs(q['c'] - r['c']) < 20]
            q = min(c, key=lambda q: abs(q['c'] - r['c'])) if c else None
            return [i for i in q['i'] if x0 - 25 < i[0] + i[2] / 2 < x1 + 25] if q else []
        wb = near(tb)
        # stroke weight per word: ink area against outline length
        wt = []
        for x, y, w, h, t in wb:
            g = im[y:y + h, x:x + w] < 130
            e = (g[:, 1:] != g[:, :-1]).sum() + (g[1:] != g[:-1]).sum()
            wt.append((t, round(2 * g.sum() / e, 2) if e else 0))
        lines.append(dict(x0=x0, x1=x1, y=min(i[1] for i in r['i']), c=r['c'], v=toks, a=[], b=[i[4] for i in wb], wt=wt))
    # the "best" pass has no boxes: hand its words to lines by matching the whole page's text
    flat = [(bare(t) or t, l) for l in lines for t in l['v']]
    for tag, i, j, m, n in SequenceMatcher(None, [f[0] for f in flat], [bare(t) or t for t in a], autojunk=False).get_opcodes():
        for q in range(m, n):
            if tag == 'insert':
                if n - m > 2: continue
                k = max(0, i - 1)
            else: k = i + (q - m) * (j - i) // (n - m)
            if flat: flat[k][1]['a'].append(a[q])
    # footnote rule: a lone thin horizontal stroke, 180-340 px long, near the left margin
    rules = []
    dark = im[700:, :] < 150
    for y in np.where((dark[:, 250:800].sum(1) > 150))[0]:
        xs = np.where(dark[y, 250:1400])[0]
        runs = np.split(xs, np.where(np.diff(xs) > 3)[0] + 1)
        best = max(runs, key=len)
        if 180 <= len(best) <= 340 and len(xs) - len(best) < 60: rules.append(int(y) + 700)
    return p, lines, rules

def vote(lines_by_page):
    uni, bi = Counter(), Counter()
    for lines in lines_by_page.values():
        for l in lines:
            for s in (l['v'], l['a'], l['b']):
                c = [core(t) for t in s]
                uni.update(c); bi.update(zip(c, c[1:]))
    log = []
    for p, lines in lines_by_page.items():
        for l in lines:
            v, (ma, ea), (mb, eb) = l['v'], align(l['v'], l['a']), align(l['v'], l['b'])
            out, i, l['ins'] = [], 0, set()
            while i <= len(v):
                seg = next((k for k in ea if k[0] == i and eb.get(k) == ea[k]), None)
                if seg and (seg[1] > i or not seg[0] in l['ins']):   # both tesseract passes agree on a different split
                    alt, cur = ea[seg], v[seg[0]:seg[1]]
                    l['ins'].add(seg[0])
                    known = lambda ws: sum(math.log10(1 + uni[core(w)]) for w in ws) / max(1, len(ws))
                    if (cur and known(alt) >= known(cur) - .3) or (not cur and all(uni[core(w)] > 8 and len(core(w)) > 1 for w in alt)):
                        out += alt; i = seg[1]
                        if seg[1] > seg[0]: continue
                if i == len(v): break
                cand = Counter(t for t in (v[i], ma[i], mb[i]) if t)
                if len(cand) == 1: out.append(v[i])
                else:
                    prv = core(out[-1]) if out else ''
                    nxt = core(v[i + 1]) if i + 1 < len(v) else ''
                    # numbers: Tesseract confuses 3/8, 2/9 and 5/õ in the same way twice, so Vision decides (I/1 excepted)
                    if any(ch.isdigit() for t in cand for ch in t) and not (ma[i] == mb[i] and re.match(r'I\b', ma[i] or '')):
                        out.append(v[i]); i += 1; continue
                    def score(t):
                        c = core(t)
                        return (cand[t] + .15 * (t == v[i]) + .35 * math.log10(1 + uni[c])
                                + .5 * math.log10(1 + bi[prv, c]) + .5 * math.log10(1 + bi[c, nxt]))
                    best = max(cand, key=score)
                    if cand.most_common(1)[0][1] == 1 and len(cand) == 3: log.append((p, best, dict(cand)))
                    out.append(best)
                i += 1
            l['t'] = out
            l['alts'] = [x for x in zip(v, ma, mb)]
    return log

HEAD = re.compile(r'^(luongdinhcuanhanonghocvi|phani+motso|phani+bacsi|mucluc|loinhaxuatban)')
NOTE = re.compile(r'^(\d{1,2}[.,]|\*|\(\*\))')
def structure(p, lines, rules, weight):
    L0 = [l for l in lines if l['t'] and not re.fullmatch(r'[\W_]*', ' '.join(l['t']))]
    body = []
    for l in L0:
        s = bare(' '.join(l['t']))
        if l['c'] < 260 and (re.fullmatch(r'\d{0,3}', s) or HEAD.match(re.sub(r'^\d+|\d+$', '', s))): continue
        if l['x1'] - l['x0'] < 45 and (l['x0'] < 300 or l['x0'] > 1380): continue
        body.append(l)
    wide = [l for l in body if l['x1'] - l['x0'] > 780]
    if not wide: L, R = 365, 1322
    else: L, R = median(sorted(l['x0'] for l in wide)[:max(1, len(wide) * 2 // 3)]), median(l['x1'] for l in wide)
    # the lowest rule whose next line starts like a note; table borders fail this test
    after = lambda y: next((' '.join(l['t']) for l in body if l['c'] > y), '')
    rule = next((y for y in reversed(rules) if NOTE.match(after(y))), None)
    out, prev = [], None
    for l in body:
        t = ' '.join(l['t'])
        note = bool(rule and l['c'] > rule)
        ws = [w for _, w in l['wt'] if w]
        bold = bool(ws) and median(ws) > weight * 1.17
        lx, rx = l['x0'] - L, R - l['x1']
        caps = sum(c.isupper() for c in t) > .6 * sum(c.isalpha() for c in t) and sum(c.isalpha() for c in t) > 3
        cen = lx > 75 and rx > 40 and abs(lx - rx) < 70
        if caps and not note and prev and prev['k'] == 'h' and l['c'] - prev['c'] < 75 and not re.match(r'^(ThS|TS|PGS|GS|NGUYỄN|TRẦN|LÊ|PHẠM)', t): kind, new = 'h', False
        elif note:
            kind, new = 'n', bool(re.match(r'^(\d{1,2}[.,]|\*|\(\*\))', t)) or not (prev and prev['k'] == 'n')
        elif cen and (caps or bold): kind, new = ('h' if caps else 's'), True
        elif lx > 180 and rx < 40 and rx > -40 and (caps or lx > 300): kind, new = 'r', True
        elif caps and len(t) > 24 and (re.match(r'^[IVX]+\. ', t) or not prev or prev['rx'] > 60): kind, new = 'h', True
        elif cen and lx > 150: kind, new = 'm', True
        else:
            kind = 'b' if bold and not caps else ('h' if caps and bold and lx > 20 else 'p')
            new = lx > 28 or prev is None or prev['k'] not in 'pb' or (prev['k'] != kind and prev['rx'] > 60) or prev['rx'] > 150
            if not new: kind = prev['k']
        if not new or (kind in 'hs' and prev and prev['k'] == kind and l['c'] - prev['c'] < 75):
            prev['t'] += ' ' + t; prev['L'].append(l)
        else:
            prev = dict(k=kind, t=t, y=l['y'], L=[l], ind=lx > 28); out.append(prev)
        prev['c'], prev['rx'] = l['c'], rx
    for o in out:
        o['full'] = o.pop('rx') < 25
        ls = o.pop('L'); o.pop('c')
        o['w'] = [(t, round(w / weight, 2)) for l in ls for t, w in l['wt']] if o['k'] in 'pb' else []
        o['alts'] = [a for l in ls for a in l['alts']]
        o['n'] = len(ls)
    return out

VI = {}
for f in sorted((W / 'vi').glob('*.jsonl')):
    for l in f.read_text().splitlines():
        d = json.loads(l); VI[int(d['f'][-7:-4]) + 1] = d['l']

if __name__ == '__main__':
    pages = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [p for p in range(4, 575) if (W / f'tb/{p-1:03d}.txt').exists() and (W / f'tf/{p-1:03d}.tsv').exists()]
    with ProcessPoolExecutor(6) as ex: raw = list(ex.map(raw_page, pages, chunksize=8))
    by = {p: l for p, l, _ in raw}
    log = vote(by)
    out = {}
    for p, lines, rules in raw:
        ws = [w for l in lines for _, w in l['wt'] if w]
        out[p] = structure(p, lines, rules, median(ws) if ws else 1)
    Path(sys.argv[2]).write_text(json.dumps(out, ensure_ascii=False))
    print(len(out), 'pages;', len(log), 'three-way disagreements;', sum(len(o['t'].split()) for v in out.values() for o in v), 'words')
