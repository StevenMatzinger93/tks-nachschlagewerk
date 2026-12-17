"""Trägt die Lösungsvorschläge aus aufgaben_content.py in die PDFs ein.

- Aufgabenblätter L10, L16, Wireshark: Hinweis direkt bei jeder Aufgabe + Lösungsseite(n) gleich nach der Aufgabe
- Aufgabenblatt L18: Lösungen im freien Feld unter den Fragen
- Aufgabenblatt L33: Lösung direkt neben jedem Bild
- Lehrheft: Lösungsseite direkt nach jeder praktischen Aufgabe (auf eine vorhandene Leerseite, sonst neu eingefügt)

Wird von eintragen.py aufgerufen (nach den Lern- und Wiederholungsfragen). Braucht: pymupdf, playwright + chromium.
"""
import os, re, sys, tempfile
import pymupdf as fitz

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from aufgaben_content import AUFGABENBLAETTER, PRAXIS
from bloecke import CSS, html_bloecke, text_bloecke, E

ORIG = os.path.join(ROOT, 'quellen', 'original'); OUT = os.path.join(ROOT, 'quellen')
WARN = []
HINWEIS = 'Lösungsvorschlag ergänzt (nicht aus dem Lehrmittel) – vor der Prüfung kurz gegenprüfen.'


# ---------------------------------------------------------------- Seiten aus HTML erzeugen
def seiten(titel, untertitel, bloecke_html, kopf, fuss, rand_links_mm=20):
    """Erzeugt A4-Seiten (pymupdf-Dokument) mit Kopf- und Fusszeile."""
    from playwright.sync_api import sync_playwright
    body = f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>
    @page{{size:A4}}
    body{{font-family:"Liberation Sans",Arial,sans-serif;font-size:9.6pt;line-height:1.38;color:#111;margin:0}}
    h2{{font-size:13.5pt;margin:0 0 2pt;color:#0a389e}}
    .sub{{font-size:8.5pt;color:#666;margin:0 0 8pt;padding-bottom:4pt;border-bottom:1px solid #c9d5ef}}
    .auf h4{{break-after:avoid}}
    {CSS}
    </style></head><body><h2>{E(titel)}</h2><div class="sub">{E(untertitel)}</div>{bloecke_html}</body></html>'''
    tmp = tempfile.NamedTemporaryFile(suffix='.html', delete=False, mode='w', encoding='utf-8'); tmp.write(body); tmp.close()
    pdf = tmp.name[:-5] + '.pdf'
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.goto('file://' + tmp.name)
        pg.pdf(path=pdf, format='A4', print_background=True, display_header_footer=True,
               header_template=f'<div style="font-family:Liberation Sans,Arial;font-size:7.5px;width:100%;padding:0 19mm 0 {rand_links_mm}mm;text-align:right;color:#333">{E(kopf)}</div>',
               footer_template=f'<div style="font-family:Liberation Sans,Arial;font-size:7px;width:100%;padding:0 19mm 0 {rand_links_mm}mm;color:#777">{E(fuss)}</div>',
               margin={'top': '24mm', 'bottom': '20mm', 'left': f'{rand_links_mm}mm', 'right': '19mm'})
        b.close()
    os.remove(tmp.name)
    doc = fitz.open(pdf); os.remove(pdf)
    return doc


def zeilen(page, ymin=40, ymax=800):
    out = []
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans']).strip()
            if t and ymin < l['bbox'][1] < ymax: out.append((l['bbox'], re.sub(r'\s+', ' ', t)))
    return sorted(out, key=lambda x: (x[0][1], x[0][0]))


def marke(page, rect, text, fs=8.5):
    """Kleiner blauer Hinweis rechts neben der Aufgabenüberschrift."""
    from eintragen import FONT, BLUE, clean
    x = rect[2] + 14; y = rect[3] - 2
    w = FONT.text_length(clean(text), fs)
    x = min(x, page.rect.width - 40 - w)
    bg = fitz.Rect(x - 3, rect[1] - 1, x + w + 3, rect[3] + 1)
    page.draw_rect(bg, color=None, fill=(0.91, 0.95, 1.0), overlay=True)
    tw = fitz.TextWriter(page.rect, color=BLUE); tw.append((x, y), clean(text), font=FONT, fontsize=fs); tw.write_text(page)


# ---------------------------------------------------------------- Aufgabenblätter
def aufgabenblaetter():
    from eintragen import draw, height
    for blatt in AUFGABENBLAETTER:
        fn = blatt['datei']; doc = fitz.open(os.path.join(ORIG, fn)); n0 = len(doc)
        # Seite und Zeile jeder Aufgabe finden
        pos = {}
        for a in blatt['aufgaben']:
            for pi in range(len(doc)):
                hit = [z for z in zeilen(doc[pi]) if z[1].startswith(a['anker'])]
                if hit: pos[a['nr']] = (pi, hit[0][0]); break
            else: WARN.append(f'{fn}: Aufgabe {a["nr"]} («{a["anker"]}») nicht gefunden')
        if blatt.get('inline_only'):              # L33: Lösung neben dem Bild
            page = doc[0]; bilder = sorted((page.get_image_bbox(im) for im in page.get_images(full=True)), key=lambda r: r.y0)
            for a in blatt['aufgaben']:
                pi, r = pos[a['nr']]
                bild = [bb for bb in bilder if bb.y0 > r[1]]
                y0 = bild[0].y0 if bild else r[3] + 4; x0 = (bild[0].x1 + 16) if bild else r[0]
                draw(page, fitz.Rect(x0, y0, page.rect.width - 60, 0), a['kurz'], 9)
            print(fn, 'Lösungen neben den Bildern')
        elif blatt.get('kuerzel') == 'AU-L18':     # L18: Lösungen ins freie Feld unter den Fragen
            page = doc[0]; zs = zeilen(page, 40, 780)
            inhalt = [z for z in zs if not re.match(r'^TKS_L18', z[1])]
            y = max(z[0][3] for z in inhalt) + 12; x0, x1 = 70, 530
            text = '\n'.join(f'Lösung {a["nr"]}) {a["titel"]}:\n' + text_bloecke(a['loesung']) for a in blatt['aufgaben'])
            for fs in (8.5, 8, 7.5, 7):
                if height(text, x1 - x0, fs) < 775 - y: break
            draw(page, fitz.Rect(x0, y, x1, 0), text, fs)
            print(fn, 'Lösungen im freien Feld, %.1f pt' % fs)
        else:                                     # Hinweis bei der Aufgabe + Lösungsseiten danach
            letzte = (n0 - 1) if blatt.get('am_ende') else max(p for p, _ in pos.values())
            ziel = letzte + 2                     # Seitennummer (1-basiert) der ersten Lösungsseite
            for a in blatt['aufgaben']:
                pi, r = pos[a['nr']]
                marke(doc[pi], r, f'→ Lösungsvorschlag: Seite {ziel}')
            h = ''
            for a in blatt['aufgaben']:
                h += f'<div class="auf"><h4 style="font-size:11.5pt;color:#111;margin:10pt 0 3pt">Aufgabe {E(a["nr"])}: {E(a["titel"])}</h4>{html_bloecke(a["loesung"])}</div>'
            ls = seiten('Lösungsvorschlag – ' + blatt['titel'], HINWEIS, h,
                        f'Lösungsvorschlag · {blatt["kuerzel"]}', 'TKS Nachschlagewerk · Lösungsvorschlag (ergänzt)')
            doc.insert_pdf(ls, start_at=letzte + 1)
            print(fn, f'Hinweise bei {len(pos)} Aufgaben, {len(ls)} Lösungsseite(n) nach Seite {letzte + 1}')
        try: doc.subset_fonts()
        except Exception: pass
        doc.save(os.path.join(OUT, fn), garbage=4, deflate=True)


# ---------------------------------------------------------------- Lehrheft: praktische Aufgaben
def ist_leer(page):
    return not zeilen(page, 60, 795) and not page.get_images()


def erste_zeile(page):
    zs = zeilen(page, 60, 795); return zs[0][1] if zs else ''


def kopfzeile(page):
    zs = [z for z in zeilen(page, 0, 60)]; return zs[0][1] if zs else ''


def lehrheft_praxis():
    path = os.path.join(OUT, 'LH_Lehrheft_TKS.pdf'); doc = fitz.open(path)
    texte = [p.get_text() for p in doc]
    plan = []
    for pr in PRAXIS:
        start = next((i for i in range(16, len(doc)) if re.search(r'^\s*' + re.escape(pr['num']) + r'\s+Praktische', texte[i], re.M)), None)
        nxt = next((i for i in range(start + 1, len(doc)) if re.search(r'^\s*' + pr['naechster'], texte[i], re.M)), None) if start else None
        if start is None or nxt is None: WARN.append(f'LH {pr["num"]}: Abschnitt nicht gefunden'); continue
        plan.append((pr, start, nxt))
    for pr, start, nxt in sorted(plan, key=lambda x: -x[2]):   # von hinten, damit die Indizes stimmen
        vor = nxt - 1
        leer = ist_leer(doc[vor])
        if leer: kopf = kopfzeile(doc[vor])
        else:   # eingefügte Seite: Seitenzahl der Vorseite mit «a», z. B. 156a
            m = re.search(r'\|\s*(\d+)\s*$', kopfzeile(doc[vor]))
            kopf = 'Technische Kommunikationssysteme | Lehrheft | Lösungsvorschlag ' + pr['num'] + (f' | {m.group(1)}a' if m else '')
        h = html_bloecke(pr['loesung'])
        ls = seiten(f'Lösungsvorschlag {pr["num"]} – {pr["titel"]}', HINWEIS, h, kopf,
                    'TKS Nachschlagewerk · Lösungsvorschlag zur praktischen Aufgabe (ergänzt)', rand_links_mm=48)
        if leer:
            doc.insert_pdf(ls, start_at=vor); doc.delete_page(vor + len(ls))
            if len(ls) > 1: WARN.append(f'LH {pr["num"]}: Lösung braucht {len(ls)} Seiten, Leerseite ersetzt + {len(ls)-1} eingefügt')
            print(f'LH {pr["num"]}: Leerseite (Index {vor}) ersetzt, {len(ls)} Seite(n)')
        else:
            doc.insert_pdf(ls, start_at=nxt)
            print(f'LH {pr["num"]}: {len(ls)} Seite(n) vor Index {nxt} eingefügt')
    try: doc.subset_fonts()
    except Exception: pass
    doc.save(path + '.tmp', garbage=4, deflate=True); doc.close(); os.replace(path + '.tmp', path)


def warnungen():
    print('\nWARNUNGEN Aufgaben:' if WARN else '\nAufgaben: keine Warnungen.'); [print(' -', x) for x in WARN]


if __name__ == '__main__':
    aufgabenblaetter(); lehrheft_praxis(); warnungen()
