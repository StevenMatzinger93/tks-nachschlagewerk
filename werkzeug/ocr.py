"""Texterkennung (OCR) für Text in Bildern: Screenshots, Schemas, Grafiken.

Aufruf:   python werkzeug/ocr.py          (braucht: tesseract mit Sprachen deu+eng, pip install pymupdf)
Ergebnis: quellen/ocr/<dokument>.json     (wird mit ins Repo gelegt; bauen.py liest nur diese Dateien)

Geprüft werden alle Seiten mit Bildern oder Grafiken. Wörter, die schon als echter Text
im PDF stehen, werden nicht doppelt aufgenommen. Bereits verarbeitete PDFs (gleicher Inhalt)
werden übersprungen.
"""
import csv, hashlib, io, json, os, re, subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
import pymupdf as fitz

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = os.path.join(ROOT, 'quellen'); OUT = os.path.join(Q, 'ocr')
DPI = 300; MINCONF = 60


def did(datei): return re.sub(r'[^A-Za-z0-9_-]', '_', os.path.splitext(datei)[0])


def ocr_page(args):
    pdf, pno = args
    doc = fitz.open(pdf); page = doc[pno]
    words = [fitz.Rect(w[:4]) + (-1, -1, 1, 1) for w in page.get_text('words')]
    pm = page.get_pixmap(dpi=DPI)
    with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as f: tmp = f.name
    pm.save(tmp)
    try:
        tsv = subprocess.run(['tesseract', tmp, 'stdout', '-l', 'deu+eng', '--psm', '11', 'tsv'],
                             capture_output=True, text=True, timeout=300).stdout
    finally:
        os.remove(tmp)
    sc = 72 / DPI; groups = {}
    for row in csv.DictReader(io.StringIO(tsv), delimiter='\t', quoting=csv.QUOTE_NONE):
        t = (row.get('text') or '').strip()
        try: conf = float(row['conf'])
        except (KeyError, ValueError, TypeError): continue
        if conf < MINCONF or len(re.findall(r'[A-Za-zÄÖÜäöü0-9]', t)) < 2: continue
        if not re.search(r'[A-Za-zÄÖÜäöü]{2}|\d{2}', t): continue
        r = fitz.Rect(int(row['left']) * sc, int(row['top']) * sc, (int(row['left']) + int(row['width'])) * sc, (int(row['top']) + int(row['height'])) * sc)
        area = r.get_area()
        if area <= 0 or r.height > 40: continue
        if any((r & w).get_area() > 0.25 * area for w in words if r.intersects(w)): continue   # steht schon als Text im PDF
        groups.setdefault(int(row['block_num']), []).append(
            [round(r.x0, 1), round(r.y0, 1), round(r.x1, 1), round(r.y1, 1), t, (int(row['par_num']), int(row['line_num']), r.x0)])
    out = []
    for g in sorted(groups):
        ws = sorted(groups[g], key=lambda w: w[5])
        out.append({'w': [w[:5] for w in ws]})
    # benachbarte Gruppen einer Seite zu einem Bildtext zusammenfassen (gleiche Abbildung)
    if out:
        allw = [w for o in out for w in o['w']]
        out = [{'w': allw}]
    return pno, out


def main():
    cfg = json.load(open(os.path.join(Q, 'dokumente.json'), encoding='utf-8')); os.makedirs(OUT, exist_ok=True)
    for e in cfg['dokumente']:
        pdf = os.path.join(Q, e['datei']); h = hashlib.sha256(open(pdf, 'rb').read()).hexdigest()[:16]
        dst = os.path.join(OUT, did(e['datei']) + '.json')
        if os.path.exists(dst) and json.load(open(dst, encoding='utf-8')).get('hash') == h: continue
        doc = fitz.open(pdf); todo = [(pdf, i) for i, p in enumerate(doc) if p.get_images() or len(p.get_drawings()) > 20]
        pages = {}
        with ProcessPoolExecutor(2) as ex:
            for pno, res in ex.map(ocr_page, todo, chunksize=4):
                if res: pages[str(pno)] = res
        json.dump({'hash': h, 'pages': pages}, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print(e['kuerzel'], len(todo), 'Seiten mit Bildern/Grafiken,', sum(len(w['w']) for p in pages.values() for w in p), 'Wörter erkannt', flush=True)


if __name__ == '__main__':
    main()
