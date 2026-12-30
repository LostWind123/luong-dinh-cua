"""Crop every picture out of the page scans and export AVIF + WebP at two widths.
usage: images.py <scan_dir> <out_dir>   (scan_dir holds p-000.jpg … from `pdfimages -all`)"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps

SCANS, OUT = Path(sys.argv[1]), Path(sys.argv[2])
# page: (width the boxes were measured at, [approximate boxes], rotation in degrees)
BOXES = {
    6: (640, [(144, 222, 504, 480)]), 7: (640, [(147, 204, 510, 510)]),
    65: (950, [(98, 232, 882, 474)], -0.89),
    531: (500, [(99, 132, 383, 348)]), 532: (500, [(105, 35, 280, 279), (105, 303, 387, 491)]),
    533: (500, [(102, 38, 272, 281), (106, 347, 388, 477)]), 534: (500, [(109, 146, 391, 343)]),
    535: (500, [(108, 40, 391, 246), (111, 291, 392, 483)]), 536: (500, [(107, 154, 388, 334)]),
    537: (500, [(109, 84, 391, 433)]), 538: (500, [(108, 169, 390, 352)]),
    539: (500, [(108, 75, 389, 239), (110, 279, 390, 443)]), 540: (500, [(109, 44, 390, 232), (108, 270, 277, 508)]),
    541: (500, [(114, 38, 395, 227), (115, 285, 395, 481)]), 542: (500, [(103, 139, 384, 343)]),
    543: (500, [(112, 41, 393, 232), (113, 259, 393, 444)]), 544: (500, [(105, 44, 386, 218), (106, 259, 386, 449)]),
    545: (500, [(111, 43, 262, 276), (111, 281, 391, 468)]), 546: (500, [(107, 46, 387, 262), (236, 296, 388, 511)]),
    547: (600, [(136, 188, 473, 397)]), 548: (600, [(125, 57, 462, 304), (126, 371, 462, 587)]),
    549: (600, [(129, 118, 466, 536)]), 550: (600, [(127, 185, 465, 438)]),
    568: (600, [(122, 118, 468, 503)]),
}
LINE_ART = {65, 531, 568}

def tighten(im, box, pad):
    """Snap a hand-measured box to the real picture edge, looking `pad` px either side."""
    a = np.asarray(im.convert('L')) < 235
    x0, y0, x1, y1 = box
    def edge(lo, hi, step, frac):
        for v in range(lo, hi, step):
            if frac(v) > .35: return v
        return (lo + hi) // 2
    col = lambda x: a[y0 + pad:y1 - pad, x].mean()
    row = lambda y: a[y, x0 + pad:x1 - pad].mean()
    return (edge(x0 - pad, x0 + pad, 1, col), edge(y0 - pad, y0 + pad, 1, row),
            edge(x1 + pad, x1 - pad, -1, col) + 1, edge(y1 + pad, y1 - pad, -1, row) + 1)

def export(im, name):
    widths = sorted({min(480, im.width), im.width})
    for w in widths:
        if (OUT / f'{name}-{w}.webp').exists(): continue      # delete the file to re-export it
        r = im if w == im.width else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        r.save(OUT / f'{name}-{w}.avif', quality=52, speed=3)
        r.save(OUT / f'{name}-{w}.webp', quality=70, method=6)
    return name, dict(w=im.width, h=im.height, s=widths)

def page(p):
    im = Image.open(SCANS / f'p-{p-1:03d}.jpg')
    if p == 1:
        return [export(im.crop((6, 6, im.width - 8, im.height - 10)), 'cover')]
    base, boxes, *rot = BOXES[p]
    im = im.convert('L')
    if rot: im = im.rotate(rot[0], Image.BICUBIC, fillcolor=255)
    k = im.width / base
    out = []
    for i, b in enumerate(boxes):
        box = tuple(round(v * k) for v in b)
        if p not in LINE_ART: box = tighten(im, box, 14)
        out.append(export(ImageOps.autocontrast(im.crop(box), cutoff=(.5, .5)), f'{p}{"ab"[i]}'))
    return out

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(8) as ex:
        meta = dict(x for r in ex.map(page, [1, *BOXES]) for x in r)
    (OUT.parent / 'images.json').write_text(json.dumps(meta))
    print(len(meta), 'pictures')
