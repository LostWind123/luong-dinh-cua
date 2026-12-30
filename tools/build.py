"""Turn merged OCR + content.py into web data (site/data) and plain text (text/).
usage: build.py <merged.json> <images.json> <project_dir>"""
import html, json, re, sys
from pathlib import Path
from content import *

M = {int(k): v for k, v in json.loads(Path(sys.argv[1]).read_text()).items()}
IMG = json.loads(Path(sys.argv[2]).read_text())
ROOT = Path(sys.argv[3]); DATA = ROOT / 'site/data'; TXT = ROOT / 'text'
N, CHUNK = 574, 12
ART = {a[0]: a for a in ARTICLES}
esc = lambda s: html.escape(s, quote=False)
FIRST = {1: 'Bìa', 2: '1', 3: '3', 4: '5', 5: '6', 6: 'Ảnh A', 7: 'Ảnh B', 8: '7'}

def label(p):
    """Printed page number. Two printed pages (388-389) are absent from the scan; photo plates are unnumbered."""
    if p in FIRST: return FIRST[p]
    if p <= 387: return str(p)
    if p <= 530: return str(p + 2)
    if p <= 550: return f'Ảnh {p - 530}'
    return str(p - 18)

TAIL = re.compile(r'^(.*?[^\W\d_][.,;:")”]*?)([\'’‘!?”“"°*¹²³®`´^ˆ»]+|[\'"]?\d{1,2})([.,;:]*)$')
JUNK = re.compile(r'\b[a-zđư]{1,2}\'$')
review = []

def auto_marks(p, blocks):
    """Place footnote marks when the number of odd word endings equals the number of notes."""
    labels = [m[1] for b in blocks if b['k'] == 'n' for m in [re.match(r'^(\d{1,2}|\*)', b['t'])] if m]
    if p in MARKS:
        for before, mark, *last in MARKS[p]:
            hit = [b for b in blocks if b['k'] != 'n' and before in b['t']]
            if not hit: review.append(f'{p}: mark {mark} not placed after {before!r}'); continue
            b = hit[-1 if last else 0]; i = b['t'].rfind(before) if last else b['t'].find(before)
            rest = re.sub(r'^[\'’!?”*°\d]+(?=[\s.,;:)-]|$)', '', b['t'][i + len(before):])
            b['t'] = b['t'][:i] + before + f'\x01{mark}\x02' + rest
        return
    if p in ART and ART[p][3]: labels = labels[1:] if labels and labels[0] in '*1' else labels
    if not labels: return
    cand = []
    for b in blocks:
        if b['k'] == 'n' or b.get('html'): continue
        for tri in b['alts']:
            t = [x or '' for x in tri]
            if len(set(t)) == 1 and not re.search(r'[*¹²³]|[^\W\d_][\'’`]$', t[0]): continue
            hits = [x for x in t if TAIL.match(x) and not JUNK.search(x) and not re.match(r'^[A-Z]+\d+$|^(G8|T8|Th8|PG8)', x)]
            if hits and next((x for x in t if x in b['t'].split()), None):
                cand.append((b, next(x for x in t if x in b['t'].split()), max(hits, key=lambda x: len(TAIL.match(x)[2]))))
    if len(cand) != len(labels):
        review.append(f'{p}: notes {labels}, candidates {[c[1] for c in cand]}'); return
    for lab, (b, chosen, rich) in zip(labels, cand):
        stem, tail, punct = TAIL.match(rich).groups()
        ws = b['t'].split(' ')
        ws[ws.index(chosen)] = f'{stem}{re.sub(r"[ˆ»?!*°]", "", tail[:-1]) if not tail[-1].isdigit() else re.sub(chr(92) + "d", "", tail)}\x01{lab}\x02{punct}'
        b['t'] = ' '.join(ws)

def lead_in(b):
    """Return the bold opening words of a paragraph ('Độ đồng đều của thóc giống:'), or None; True when all bold."""
    w = [x for _, x in b['w'] if x]
    if len(w) < 2: return True if b['k'] == 'b' else None
    if sum(x > 1.08 for x in w) / len(w) > .72 and sum(w) / len(w) > 1.15: return True
    run = best = 0.0; k = 0
    for i, x in enumerate(w):
        run += min(x, 1.6) - 1.13
        if run > best: best, k = run, i + 1
    if k < 2 or sum(w[:k]) / k < 1.2: return None
    toks = b['t'].split()
    for j in sorted(range(max(1, k - 3), min(len(toks), k + 3)), key=lambda j: abs(j - k + 1)):
        if toks[j].endswith(':'): return ' '.join(toks[:j + 1])
    return None

def fig(name, cap, cls=''):
    m = IMG[name]; big = m['s'][-1]
    ss = lambda e: ', '.join(f'img/{name}-{w}.{e} {w}w' for w in m['s'])
    c = f'<figcaption>{esc(cap)}</figcaption>' if cap else ''
    return (f'<figure{cls}><picture><source type=image/avif srcset="{ss("avif")}" sizes="min(92vw,560px)"><img src="img/{name}-{big}.webp" srcset="{ss("webp")}" sizes="min(92vw,560px)" '
            f'width={m["w"]} height={m["h"]} alt="{html.escape(cap or "Ảnh tư liệu")}" decoding=async></picture>{c}</figure>')

def toc_html(p):
    a, b = TOC_PAGES[p]; out = ['<h2>MỤC LỤC</h2>'] if p == 569 else []
    row = lambda q, t, who='', c='': f'<p class="t{c}"><a href="#{label(q)}" data-p={q}>{esc(t)}</a><i>{label(q)}</i>' + (f'<small>{esc(who.replace("; ", ", "))}</small>' if who else '') + '</p>'
    if p == 569: out += [row(4, 'Lời Nhà xuất bản'), row(8, 'Phần I – Một số công trình của Bác sĩ Nông học Lương Định Của', c=' tp')]
    for q, t, who, _ in ARTICLES:
        if q == 89: out.append(row(87, 'Phần II – ' + PART2[2], c=' tp'))
        if a <= q <= b: out.append(row(q, t, who))
    return ''.join(out)

def para(cls, inner): return f'<p{" class=" + cls if cls else ""}>{inner}</p>'
# break a title where the printed one does: after the dash that follows its first phrase
titled = lambda t: re.sub(r'(CỦA|BỘ|NAM|XUÂN|ĐỀU|TRĂNG) - (?!XUÂN|\d)', r'\1 -<br>', esc(t.upper()))
def finish(s): return re.sub(r'\x01(.+?)\x02', r'<sup>\1</sup>', esc(s))

def page(p):
    """-> html"""
    if p == 1: return fig('cover', 'Bìa sách ' + BOOK, ' class=cover').replace(f'<figcaption>Bìa sách {BOOK}</figcaption>', '')
    if p == 2: return '<div class=tt><h1>LƯƠNG<br>ĐỊNH<br>CỦA</h1><p>NHÀ NÔNG HỌC VÌ DÂN, VÌ NƯỚC</p></div>'
    if p == 3: return '<div class="tt full"><p>TỈNH ỦY - ỦY BAN NHÂN DÂN TỈNH SÓC TRĂNG</p><h1>LƯƠNG<br>ĐỊNH<br>CỦA</h1><p>NHÀ NÔNG HỌC VÌ DÂN, VÌ NƯỚC</p><p class=pub>NHÀ XUẤT BẢN CHÍNH TRỊ QUỐC GIA - SỰ THẬT<br>Hà Nội - 2014</p></div>'
    if p in (8, 87):
        _, a, b = PART1 if p == 8 else PART2
        return f'<div class=part><p>{a.upper()}</p><h2>{b.upper()}</h2></div>'
    if p in FIGS: return ''.join(fig(f'{p}{"ab"[i]}', c) for i, c in enumerate(FIGS[p]))
    if p == 65: return '<p class=s>Bảng 4: Tính lịch gieo cấy lúa chiêm</p>' + fig('65a', '', ' class=wide') + '<p>———— : Đường gạch liền biểu thị mạ 50 ngày tuổi.</p><p>- - - - - : Đường gạch gạch biểu thị mạ 55 ngày tuổi.</p>'
    if p == 568: return '<h2>HOA LÚA DÂNG NGƯỜI</h2>' + fig('568a', 'Nhạc và lời: Võ Đảm')
    if p in TOC_PAGES: return toc_html(p)
    if p == 574: return COLOPHON

    blocks = [dict(b) for b in M[p]]
    for b in blocks:
        for bad, good in PATCH.get(p, {}).items(): b['t'] = b['t'].replace(bad, good)
        if p == 17: b['t'] = re.sub(r'\s*(DC\. ?855/2014|обіла де tộm в пога|\bZ\b|RĂ(?= Chúng))\s*', ' ', b['t']).strip()
        for a, r in FIX: b['t'] = re.sub(a, r, b['t'])
    blocks = [b for b in blocks if b['t'] and not (p != 89 and b['k'] == 'h' and 'NHÀ NÔNG HỌC VÌ DÂN, VÌ NƯỚC' in b['t'])]
    for top, bottom, tab in TABLES.get(p, []):
        blocks = [b for b in blocks if not top <= b['y'] + 12 <= bottom]
        at = next((i for i, b in enumerate(blocks) if b['y'] > bottom - 12), len(blocks))
        blocks.insert(at, dict(k='x', html=tab, t='', y=top, full=False, alts=[], w=[], ind=True))
    head = ''
    if p in ART:
        _, title, who, star = ART[p]
        key = re.sub(r'\W', '', who.lower())
        i = 0
        while i < len(blocks) and i < 5 and (blocks[i]['k'] == 'h' or (key and len(blocks[i]['t']) < 60 and re.sub(r'[\W\d]', '', blocks[i]['t'].lower())[-6:] in key + ' ' + re.sub(r'\W', '', who.lower())) or re.fullmatch(r'\(?1920 - 1975\)?', blocks[i]['t'])): i += 1
        blocks = blocks[i:]
        sup = lambda s: f'<sup>{s}</sup>'
        head = f'<h2>{titled(title)}{sup("*") if star == "t" else ""}</h2>'
        for n, a in enumerate(who.split('; ') if who else []):
            head += f'<p class=a>{esc(a)}{sup("*" * (n + 1)) if star == "a" else sup("1") if star == "1" else ""}</p>'
    auto_marks(p, blocks)
    if 564 <= p <= 567:      # sung text: keep the printed line breaks
        out = []
        blocks = [{**b, 't': t} for b in blocks for t in re.split(r' (?=\((?:Nam|Nữ)\):)', b['t'])]
        for b in blocks:
            if out and b['k'] not in 'nx' and (b['t'][0].islower() or b['t'][0] in '.•') and out[-1]['k'] == 'p': out[-1]['t'] += ' ' + b['t']
            else: out.append({**b, 'k': b['k'] if b['k'] in 'n' else 'p', 'w': [], 'ind': True})
        blocks = out
    out, body = [head] if head else [], [b for b in blocks if b['k'] != 'n']
    cont = bool(body) and not head and body[0]['k'] == 'p' and not body[0]['ind']
    first_note = True
    for i, b in enumerate(blocks):
        k = b['k']
        if k == 'x': out.append(b['html']); continue
        t = finish(b['t'])
        if k == 'h': out.append(f'<h3>{t}</h3>')
        elif k == 's': out.append(para('s', t))
        elif k == 'm': out.append(para('m', t))
        elif k == 'r': out.append(para('r', t))
        elif k == 'n': out.append(para('"n f"' if first_note else 'n', t)); first_note = False
        else:
            bold = lead_in(b)
            if bold is True and len(b['t']) < 220: out.append(f'<h4>{t}</h4>'); continue
            if isinstance(bold, str):
                h = finish(bold); t = f'<b>{h}</b>{t[len(h):]}' if t.startswith(h) else t
            c = 'c' if i == 0 and cont else ''
            out.append(para(c, t))
    if p == 387: out.append('<p class=e>[Bản quét gốc thiếu hai trang 388–389; trang kế tiếp là trang 390.]</p>')
    return ''.join(out)

def plain(h):
    h = re.sub(r'<sup>(.+?)</sup>', r'[\1]', h)
    h = re.sub(r'</t[dh]><t[dh]>', '\t', h); h = h.replace('</a><i>', '\t').replace('<small>', '\t')
    h = re.sub(r'(?<=-)<br>', ' ', h); h = re.sub(r'<br>', '\n', h); h = re.sub(r'</(p|h\d|tr|figure|div)>', '\n\n', h).replace('</tr>\n\n', '\n')
    return re.sub(r'\n{3,}', '\n\n', html.unescape(re.sub(r'<[^>]+>', '', h))).strip()

pages = [page(p) for p in range(1, N + 1)]
DATA.mkdir(parents=True, exist_ok=True); (TXT / 'pages').mkdir(parents=True, exist_ok=True)
for c in range(0, N, CHUNK):
    (DATA / f'{c // CHUNK}.json').write_text(json.dumps(pages[c:c + CHUNK], ensure_ascii=False, separators=(',', ':')))

texts = [plain(h) for h in pages]
for p, t in enumerate(texts, 1): (TXT / 'pages' / f'{p:03d}.txt').write_text(t + '\n')
(TXT / 'book.txt').write_text('\n\n'.join(f'===== Trang {label(p)} =====\n\n{t}' for p, t in enumerate(texts, 1)) + '\n')

# index: terms -> pages
flat = [re.sub(r'\s+', ' ', re.sub(r'\[[\d*]+\]', '', t)) for t in texts]
span = [p for p in range(4, 569)]
U = 'A-ZÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚÝĂĐĨŨƠƯẠ-Ỹ'
L = 'a-zàáâãèéêìíòóôõùúýăđĩũơưạ-ỹ'
people = {}
sur = 'Nguyễn|Trần|Lê|Phạm|Hoàng|Huỳnh|Phan|Vũ|Võ|Đặng|Bùi|Đỗ|Hồ|Ngô|Dương|Đào|Đinh|Trịnh|Tạ|Tôn|Nghiêm|Mai|Hà|Thạch|Lương|Đoàn|Trương|Bành|Tố|Cao|Lâm|Châu|Quách|Kha|Doãn'
for p in span:
    if p in (6, 7): continue
    for m in re.finditer(rf'(?<![{U}{L}])(?:{sur})(?: [{U}][{L}]+){{2,3}}(?![{L}])', flat[p - 1]): people.setdefault(m[0], set()).add(p)
keep = {k: v for k, v in people.items() if len(v) >= 3 and k not in PEOPLE_SKIP and not re.search('Hợp|Thành phố|Phương Hồng|Tĩnh|Nội|Bác|Lương Định|Hồ Chí', k)}
index = []
for g, terms in INDEX.items():
    rows = [(t, [p for p in span if re.search(rx or re.escape(t), flat[p - 1])]) for t, rx in terms]
    if g == 'Nhân vật': rows += [(k, sorted(v)) for k, v in keep.items()]
    order = lambda s: [('aăâbcdđeêfghijklmnoôơpqrstuưvwxyz'.find(c)) for c in __import__('unicodedata').normalize('NFC', ''.join(ch for ch in __import__('unicodedata').normalize('NFD', s.lower()) if ch not in '\u0300\u0301\u0303\u0309\u0323'))]
    index.append([g, sorted(([t, ps] for t, ps in rows if ps), key=lambda r: order(r[0]))])
toc = [[4, 'Lời Nhà xuất bản', '']]
for q, t, who, _ in ARTICLES:
    if q == 9: toc.append([8, PART1[2], '', 'Phần I'])
    if q == 89: toc.append([87, PART2[2], '', 'Phần II'])
    toc.append([q, t, who.replace('; ', ', ')] + ([0, SUBS[q]] if q in SUBS else []))
toc += [[568, 'Hoa lúa dâng người (bài hát)', 'Võ Đảm'], [569, 'Mục lục', '']]
i = next(k for k, t in enumerate(toc) if t[0] == 551); toc.insert(i, [531, 'Phụ ảnh tư liệu', ''])
(DATA / 'meta.json').write_text(json.dumps(dict(n=N, chunk=CHUNK, labels=[label(p) for p in range(1, N + 1)], toc=toc), ensure_ascii=False, separators=(',', ':')))
(DATA / 'index.json').write_text(json.dumps(index, ensure_ascii=False, separators=(',', ':')))
print(sum(len(t.split()) for t in texts), 'words;', sum(len(r) for _, r in index), 'index terms')
print('\n'.join(review))

# stamp the service worker so browsers drop their old cache when anything changes
import hashlib
site = ROOT / 'site'; sw = site / 'sw.js'
h = hashlib.sha1(b''.join(f.read_bytes() for f in sorted(site.rglob('*')) if f.is_file() and f != sw and f.name != '.DS_Store')).hexdigest()[:10]
sw.write_text(re.sub(r"const V = '.*?'", f"const V = '{h}'", sw.read_text()))
