"""Trägt die Lösungen direkt in die PDFs ein (an der Stelle der Frage).

Originale:   quellen/original/*.pdf   (unverändert, nicht im Nachschlagewerk)
Ergebnis:    quellen/*.pdf            (mit blau eingetragenen Lösungen)

Aufruf:      python loesungsheft/eintragen.py      (braucht: pip install pymupdf, Schrift Liberation Sans)

Lehrheft:    Lösungen stehen unter jeder Lernfrage. Reicht der Platz nicht, wird der Rest der Seite
             nach unten geschoben (falls nötig auf die folgende leere Seite).
Wiederholungsfragen: Lösungen stehen im freien Feld unter jeder Frage.
Die Texte kommen aus loes_content.py (gleiche Quelle wie das Lösungsheft).
Danach: Aufgabenblätter, Wireshark-Lernaufgabe und praktische Aufgaben (aufgaben_eintragen.py,
Inhalt aus aufgaben_content.py). Immer das ganze Skript laufen lassen: es startet bei den Originalen.
"""
import os, re, sys
import pymupdf as fitz

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from loes_content import TEIL_A, TEIL_B, LH, WF, ERG

ORIG = os.path.join(ROOT, 'quellen', 'original'); OUT = os.path.join(ROOT, 'quellen')
FONTFILE = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
FONT = fitz.Font(fontfile=FONTFILE)
BLUE = (0.04, 0.22, 0.62); BG = (0.91, 0.95, 1.0)
REPL = {'→': '->', '➜': '->', '≈': 'ca.', '−': '-', '⁶': '^6', '›': '>', '­': ''}
WARN = []


def clean(t):
    for a, b in REPL.items():
        if not FONT.has_glyph(ord(a)): t = t.replace(a, b)
    return ''.join(c if (c in '\n' or FONT.has_glyph(ord(c))) else '?' for c in t)


def wrap(text, width, fs):
    lines = []
    for para in clean(text).split('\n'):
        cur = ''
        for w in para.split(' '):
            t = (cur + ' ' + w) if cur else w
            if FONT.text_length(t, fs) <= width or not cur: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
    return lines


def height(text, width, fs): return len(wrap(text, width - 6, fs)) * fs * 1.2 + 4


def draw(page, rect, text, fs):
    """Zeichnet die Lösung als hellblaues Feld mit blauem Text ab rect.y0; gibt die Höhe zurück."""
    lines = wrap(text, rect.width - 6, fs); h = len(lines) * fs * 1.2 + 4
    box = fitz.Rect(rect.x0, rect.y0, rect.x1, rect.y0 + h)
    page.draw_rect(box, color=None, fill=BG, radius=min(0.2, 3 / h) if h > 0 else None, overlay=True)
    page.draw_line((box.x0, box.y0), (box.x0, box.y1), color=BLUE, width=1.2)
    tw = fitz.TextWriter(page.rect, color=BLUE)
    y = rect.y0 + 2 + fs * 0.95
    for ln in lines:
        if ln: tw.append((rect.x0 + 4, y), ln, font=FONT, fontsize=fs)
        y += fs * 1.2
    tw.write_text(page)
    return h


def rows(page, ymin=55, ymax=800, xmax=1e9):
    """Textzeilen der Seite (gleiche Höhe zusammengefasst): [y0, y1, x0, text]"""
    ls = []
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans']).strip()
            if t and ymin < l['bbox'][1] < ymax and l['bbox'][0] < xmax:
                ls.append([l['bbox'][1], l['bbox'][3], l['bbox'][0], t])
    ls.sort(); out = []
    for l in ls:
        if out and abs(out[-1][0] - l[0]) < 4:
            o = out[-1]; o[3] = (o[3] + ' ' + l[3]) if o[2] <= l[2] else (l[3] + ' ' + o[3])
            o[1] = max(o[1], l[1]); o[2] = min(o[2], l[2])
        else: out.append(l)
    return out


def antwort(items, lh_tag=True):
    main = [(t, x, s) for t, x, s in items if t != ERG]; erg = [(t, x, s) for t, x, s in items if t == ERG]
    parts = []
    if main:
        t, x, s = main[0]
        parts.append(('Lösung (LH %s): ' % s if (t == LH and s) else 'Lösung: ') + x)
        if erg: parts.append('Ergänzt: ' + ' '.join(x for _, x, _ in erg))
    elif erg:
        parts.append('Lösung (ergänzt): ' + ' '.join(x for _, x, _ in erg))
    return '\n'.join(parts)


# ---------------------------------------------------------------- Lehrheft
def is_blank(page):
    return not rows(page) and not page.get_images() and not page.get_drawings()


def strip_onto(dst, doc, pno, a, b, ynew):
    """Kopiert den Streifen [a,b] der Seite pno nach dst auf Höhe ynew (Text ausserhalb wird entfernt)."""
    tmp = fitz.open(); tmp.insert_pdf(doc, from_page=pno, to_page=pno); tp = tmp[0]; W, H = tp.rect.width, tp.rect.height
    if a > 0: tp.add_redact_annot(fitz.Rect(0, 0, W, a), fill=False)
    if b < H: tp.add_redact_annot(fitz.Rect(0, b, W, H), fill=False)
    tp.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
    dst.show_pdf_page(fitz.Rect(0, ynew, W, ynew + (b - a)), tmp, 0, clip=fitz.Rect(0, a, W, b))
    tmp.close()


def fill_lh_page(doc, pno, cuts, x0=137, x1=541, bottom=796):
    """cuts: [(y_ende_frage, text)] – trägt die Lösungen ein, schiebt bei Platzmangel den Rest nach unten."""
    page = doc[pno]; W = x1 - x0; rs = rows(page); cuts = sorted(cuts); PW, PH = page.rect.width, page.rect.height
    nxt = []  # Beginn des nächsten Inhalts nach jeder Frage
    for y, _ in cuts:
        below = [r[0] for r in rs if r[0] > y - 1]
        nxt.append(min(below) if below else None)
    content_bottom = max([r[1] for r in rs] + [y for y, _ in cuts])
    nextblank = pno + 1 < len(doc) and is_blank(doc[pno + 1])
    # 1) ohne Verschieben
    for fs in (9, 8.5, 8):
        if all(height(t, W, fs) + 5 <= ((n if n else bottom) - y) for (y, t), n in zip(cuts, nxt)):
            for y, t in cuts: draw(page, fitz.Rect(x0, y + 2.5, x1, 0), t, fs)
            return 'direkt %.1f pt' % fs
    # 2) mit Verschieben
    for fs in (9, 8.5, 8, 7.5, 7):
        hs = [height(t, W, fs) for _, t in cuts]
        extra = [(max(0, h + 5 - (n - y)) if n else h + 4) for (y, _), h, n in zip(cuts, hs, nxt)]
        if content_bottom + sum(extra) <= bottom or nextblank: break
    else:
        # 3) Notlösung: klein und direkt, bis knapp über die Fusszeile
        for fs in (7.5, 7, 6.5):
            if all(height(t, W, fs) + 2 <= ((n if n else 807) - y) for (y, t), n in zip(cuts, nxt)):
                for y, t in cuts: draw(page, fitz.Rect(x0, y + 1.5, x1, 0), t, fs)
                return 'direkt klein %.1f pt' % fs
        WARN.append('Lehrheft S.%d: Platz reicht auch mit kleiner Schrift nicht' % (pno - 1))
    # Streifen: Kopf, Inhalt bis 1. Schnitt, dann je Frage bis zum nächsten Schnitt, Fuss
    new = doc.new_page(pno=pno + 1, width=PW, height=PH)  # Zielseite nach Original
    src = pno
    strip_onto(new, doc, src, 0, 60, 0); strip_onto(new, doc, src, 800, PH, 800)
    bounds = [60] + [y + 1 for y, _ in cuts]
    tops = [60] + [(n - 2 if n else None) for n in nxt]
    ends = [y + 1 for y, _ in cuts] + [content_bottom + 2]
    cur = new; ycur = None; overflow = False; shift = 0
    for k in range(len(cuts) + 1):
        a = tops[k]; b = ends[k]
        if k == 0:
            strip_onto(cur, doc, src, 60, b, 60); ycur = b
        else:
            if a is not None and b > a:
                hstrip = b - a
                if ycur + hstrip > bottom and nextblank and not overflow:
                    cur = doc[pno + 2]; overflow = True; ycur = 116
                strip_onto(cur, doc, src, a, b, ycur); ycur += hstrip
        if k < len(cuts):
            h = height(cuts[k][1], W, fs)
            if ycur + h + 6 > bottom and nextblank and not overflow:
                cur = doc[pno + 2]; overflow = True; ycur = 116
            draw(cur, fitz.Rect(x0, ycur + 1.5, x1, 0), cuts[k][1], fs)
            gap_orig = (nxt[k] - cuts[k][0]) if nxt[k] else 0
            ycur += (max(h + 5, gap_orig) - 3) if nxt[k] else h + 3
    if ycur > bottom + 6: WARN.append('Lehrheft S.%d: läuft unten über (%.0f)' % (pno - 1, ycur))
    doc.delete_page(pno)
    return 'verschoben %.1f pt%s' % (fs, ', Fortsetzung auf Folgeseite' if overflow else '')


def lehrheft():
    doc = fitz.open(os.path.join(ORIG, 'LH_Lehrheft_TKS.pdf'))
    off = 1  # PDF-Index = gedruckte Seite + 1
    for num, title, src, qs in TEIL_A:
        m = re.search(r'LH S\. (\d+)', src); pno = int(m.group(1)) + off; page = doc[pno]; rs = rows(page)
        head = [r for r in rs if r[3].startswith(num)]
        y_head = head[0][0] if head else 60
        rs = [r for r in rs if r[0] > y_head]
        ans = {n: antwort(a) for n, q, a in qs}
        cuts = []
        if num == '1.2.6':   # Tabelle: OSI-Layer in die rechte Spalte
            kurz = {'1': '1, 2, 4', '2': '2', '3': '1', '4': '3', '5': '6', '6': '7', '7': '2', '8': '4'}
            for r in rs:
                m2 = re.match(r'^(\d)\s', r[3])
                if m2 and 125 < r[2] < 135 and m2.group(1) in kurz:
                    tw = fitz.TextWriter(page.rect, color=BLUE); tw.append((497, r[0] + 10), kurz.pop(m2.group(1)), font=FONT, fontsize=10); tw.write_text(page)
            yb = max(r[1] for r in rs if r[2] < 200) + 14
            draw(page, fitz.Rect(129, yb, 541, 0), 'Lösung (LH S. 297): OSI-Layer in der rechten Spalte eingetragen. 1: Abschirmung/Übertragung, Fehlererkennung, Wiederholung · 2: Flusssteuerung · 3: Treiber/Übertragung · 4: Vermittlung · 5: Darstellung (Kodierung) · 6: Anwendung · 7: Sicherung · 8: Transport', 8)
            print(num, 'Tabelle', 'FEHLT: %s' % kurz if kurz else ''); continue
        if num == '1.1.3':
            qrows = [r for r in rs if r[3].startswith('b)')]
            y = paragraph_end(rs, qrows[0]); cuts = [(y, ans['1'])]
        else:
            for i, r in enumerate(rs):
                m2 = re.match(r'^(\d+)\.\s', r[3])
                if m2 and r[2] < 125 and m2.group(1) in ans:
                    n = m2.group(1)
                    if num == '2.4.8' and n == '6':
                        zellen = [('Multimode Gradient', 'Kunststoff', 'Trailing-Kabel'), ('Multimode Gradient', 'Glasfaser', 'Standardkabel'), ('Monomode', 'Glasfaser (nur so erhältlich)', 'Standardkabel')]
                        tr = [x for x in rs if x[0] > r[1] and 140 < x[2] < 150 and re.match(r'^(In einer|Ein 80|Eine 6)', x[3])]
                        for row, z in zip(tr, zellen):
                            for (cx0, cx1), txt in zip(((313, 387), (392, 468), (473, 545)), z):
                                tw = fitz.TextWriter(page.rect, color=BLUE); yy = row[0] + 9
                                for ln in wrap(txt, cx1 - cx0, 8): tw.append((cx0, yy), ln, font=FONT, fontsize=8); yy += 9.6
                                tw.write_text(page)
                        if len(tr) != 3: WARN.append('2.4.8 Tabelle: %d Zeilen gefunden' % len(tr))
                        ans.pop(n); continue
                    cuts.append((paragraph_end(rs, r), ans.pop(n)))
            if ans: WARN.append('%s: Fragen nicht gefunden: %s' % (num, sorted(ans)))
        print(num, 'S.%d' % (pno - off), fill_lh_page(doc, pno, cuts))
    try: doc.subset_fonts()
    except Exception: pass
    doc.save(os.path.join(OUT, 'LH_Lehrheft_TKS.pdf'), garbage=4, deflate=True)


def paragraph_end(rs, r):
    """Unterkante des Absatzes, der mit Zeile r beginnt (bis zur nächsten Leerzeile / nächsten Frage)."""
    y = r[1]; i = rs.index(r)
    for nx in rs[i + 1:]:
        if nx[0] - y > 5 or re.match(r'^(\d+\.|[a-c]\))\s', nx[3]): break
        y = nx[1]
    return y


# ---------------------------------------------------------------- Wiederholungsfragen
B = {k: {n: a for n, q, a in qs} for k, t, note, qs in TEIL_B}
def w(k, n): return antwort(B[k][n])

WFSPEC = {
 'WH_L05_Wiederholungsfragen_L01-04.pdf': [('1. In welcher', w('WH1-4', '1')), ('2. Für was', w('WH1-4', '2')), ('3. Was passiert', w('WH1-4', '3')), ('4. In welche', w('WH1-4', '4'))],
 'WH_L09_Wiederholungsfragen_L05-08.pdf': [('1. Was für eine', w('WH5-8', '1')),
    ('2. A) Was für', 'Lösung: Galvanische, induktive, kapazitive und elektromagnetische Einkopplung.'),
    ('B) Was kann', 'Lösung: Abgeschirmte Kabel mit beidseitig aufgelegtem Schirm; Kommunikationskabel möglichst getrennt verlegen.\nErgänzt: Details in LH 2.3 «Störmechanismen bei Kabel und deren Beseitigung» (S. 27).'),
    ('3. Sie lesen', w('WH5-8', '3')), ('4. Sie haben', w('WH5-8', '4'))],
 'WH_L13_Wiederholungsfragen_L09-12.pdf': [('1. Was unterscheidet', w('WH9-12', '1')),
    ('2. A) Was ist', 'Lösung: Die Variable kann nur vordefinierte Werte annehmen.'),
    ('B) Wie kann', 'Lösung: Für Statusrückmeldungen und Schrittabläufe; durch die benannten Werte ist der Code besser lesbar.\nErgänzt: Beispiel: TYPE E_State : (STOPPED := 0, RUNNING := 1, ERROR := 2); END_TYPE (LH 3.4.6, S. 61)'),
    ('3. Erfinde', w('WH9-12', '3')), ('4. Wie erstellt', w('WH9-12', '4'))],
 'WH_L17_Wiederholungsfragen_L13-16.pdf': [('1. A) Wie kann', 'Lösung: Im Visualization Manager die Web-Visualisierung aktivieren und die Startvisualisierung wählen.'),
    ('B) Wie lautet', 'Lösung: http://<IP der Steuerung>:8080/webvisu.htm (lokal: localhost)'),
    ('2. Was bedeutet', w('WH13-16', '2')), ('3. Bei einer', w('WH13-16', '3')), ('4. Was macht', w('WH13-16', '4'))],
 'WH_L21_Wiederholungsfragen_L17-20.pdf': [('1. Was macht', w('WH17-20', '1')), ('2. Was ist RFC', w('WH17-20', '2')),
    ('3. A) Wie heisst', 'Lösung: CSMA/CD (Carrier Sense Multiple Access with Collision Detection).'),
    ('B) Wie funktioniert', 'Lösung: «Stammtisch»-Prinzip: Die Station wartet, bis der Bus frei ist. Bei einer Kollision bemerken es beide Sender, brechen ab und versuchen es nach einer zufälligen Wartezeit erneut.'),
    ('4. Wie funktioniert', w('WH17-20', '4'))],
 'WH_L25_Wiederholungsfragen_L21-24.pdf': [('a) Netzwerk', 'Lösung: Telegramm verpacken und im eigenen (lokalen) Netz versenden.'),
    ('b) Internet', 'Lösung: Datenpakete über hierarchische Netze transportieren (IP-Adressierung, Routing).'),
    ('c) Transport', 'Lösung: TCP: verbindungsorientiert, verbindet Prozesse, korrigiert Übertragungsfehler, garantiert die Reihenfolge.'),
    ('2. Erkläre', w('WH21-24', '2')), ('3. Wo macht', w('WH21-24', '3')), ('4. Was ist ICMP', w('WH21-24', '4'))],
 'WH_L29_Wiederholungsfragen_L25-28.pdf': [('1. Erklären', w('WH25-28', '1')), ('2. Warum', w('WH25-28', '2')), ('3. Was ist', w('WH25-28', '3')), ('4. Braucht', w('WH25-28', '4'))],
 'WH_L33_Wiederholungsfragen_L29-32.pdf': [('1. Was ist', w('WH29-32', '1')),
    ('=- NRT', 'Non-Realtime'), ('=- RT', 'Realtime'), ('=- IRT', 'Isochronous Realtime'), ('=- DFP', 'Dynamic Frame Packing'),
    ('3. Nenne', w('WH29-32', '3')), ('4. Was macht', w('WH29-32', '4'))],
 'WH_L37_Wiederholungsfragen_L33-36.pdf': [('1. A) Wie viele', 'Lösung: 6'),
    ('B) Worin', 'Lösung: AK1: Antrieb über Hauptsollwert (Drehzahl), Regelung im Antrieb. AK2: wie 1, zusätzlich dezentrale Technologiefunktionen/Querverkehr. AK3: Positionierantrieb (Lageregelung im Antrieb). AK4/5: zentrale Bewegungsführung, Drehzahl-Sollwert- und Lage-Istwert-Schnittstelle, taktsynchron. AK6: wie 5, zusätzlich Querverkehr, winkelsynchron.'),
    ('2. Was ist', w('WH33-36', '2')), ('3. Wie ist die', w('WH33-36', '3')), ('4. Wie ist das', w('WH33-36', '4'))],
 'WH_L41_Wiederholungsfragen_L37-40.pdf': [('1. A) Erklären', 'Lösung: Netzwerkvariablen werden definiert und per UDP-Broadcast versendet. Alle CPUs empfangen, nur die mit der passenden Listen-ID wertet aus. Pro Variable nur eine Richtung.'),
    ('B) Was braucht', 'Lösung: Auf den Steuerungen muss ein CODESYS-Runtime laufen, das Netzwerkvariablen unterstützt.'),
    ('2. Für Antriebe', w('WH37-40', '2')),
    ('3. A) Mit welchem', 'Lösung: DP-V2'),
    ('B) Was wird', 'Lösung: Andere Slaves hören mit, wenn der Master Daten von einem Slave anfordert; effizientere Kommunikation, schnelle achsübergreifende Regelungen.'),
    ('4. Was ist DHCP', w('WH37-40', '4'))],
 'WH_L45_Wiederholungsfragen_L41-44.pdf': [('1. Wie können', w('WH41-44', '1')), ('2. Wie kann', w('WH41-44', '2')), ('3. Was sind', w('WH41-44', '3')), ('4. Was bedeutet', w('WH41-44', '4'))],
 'WH_L49_Wiederholungsfragen_L45-48.pdf': [('1. Was ist', w('WH45-48', '1')), ('2. Wie kann', w('WH45-48', '2')),
    ('3. A) Welchen', 'Lösung: CASE'),
    ('B) Machen', 'Lösung:\nCASE eState OF\n0: (* Befehle Schritt 0 *)\nIF Bedingung THEN eState := 10; END_IF\n10: (* Befehle Schritt 10 *) ...\nEND_CASE'),
    ('4. Warum', w('WH45-48', '4')),
    ('5. A) In welche', 'Lösung: Verkehrsleittechnik, Produktionsleittechnik, Prozess- und Verfahrenstechnik.'),
    ('B) Wie unterscheiden', 'Lösung (ergänzt, LH 11.2.1–11.2.3, S. 209–211): ' + [x for t, x, s in B['WH45-48']['5'] if t == ERG][0][3:])],
 'WH_L53_Wiederholungsfragen_L49-52.pdf': [('1. A) Was ist', 'Lösung: Grafische Darstellung von Daten über einen Zeitraum.'),
    ('B) Was sollte', 'Lösung: Nicht zu viele Kurven pro Trend, gute Beschriftung, evtl. Farben; nur aussagekräftige Daten aufzeichnen, Datenvolumen bei Langzeitaufzeichnung beachten.'),
    ('2. Was macht', w('WH49-52', '2')),
    ('Voll/Halbduplex', w('WH49-52', '3a')), ('Port-Mirroring', w('WH49-52', '3b')), ('Store-and-Forward', 'Lösung (ergänzt): Store-and-Forward: Der Switch empfängt das ganze Telegramm, prüft die Prüfsumme und leitet erst dann weiter (fehlerhafte Pakete werden verworfen, grössere Verzögerung). Cut-Through: leitet weiter, sobald die Zieladresse gelesen ist (sehr schnell, Fehler werden mit weitergeleitet; Prinzip der PROFINET-IRT-Switches).'),
    ('Loop Protection', 'Lösung: Ein Switching-Loop entsteht, wenn zwei Ports desselben Switches direkt verbunden sind oder mehrere aktive Verbindungen zwischen zwei Switches bestehen. Ergänzt: Loop Protection erkennt solche Schleifen und schaltet den Port ab (kein Broadcast-Sturm).'), ('PoE-Port', w('WH49-52', '3e')), ('Autonegotiation', w('WH49-52', '3f')), ('Auto-crossover', w('WH49-52', '3g'))],
 'WH_L57_Wiederholungsfragen_L53-56a.pdf': [('1. Was ist AKS', w('WH53-56', '1')), ('2. Zählen', w('WH53-56', '2')), ('3. Erkläre', w('WH53-56', '3')),
    ('4. A) Was heisst', 'Lösung (ergänzt): OPC: ursprünglich «OLE for Process Control», heute «Open Platform Communications». OPC UA = OPC Unified Architecture.'),
    ('B) Beschreiben', 'Lösung (ergänzt): ' + [x for t, x, s in B['WH53-56']['4'] if t == ERG][0].split(' B) ')[1]),
    ('5. Wie kann', w('WH53-56', '5')), ('6. Was ist', w('WH53-56', '6'))],
}
def _t(k, n): return [x for t, x, s in B[k][n] if t == ERG][0]
WFSPEC['WH_L61_Wiederholungsfragen_L57-60a.pdf'] = [('=TCP', 'Transmission Control Protocol'), ('=IP', 'Internet Protocol'), ('=OPC', 'Open Platform Communications (früher: OLE for Process Control)'), ('=IRT', 'Isochronous Real-Time'), ('=MAC', 'Media Access Control'), ('=DHCP', 'Dynamic Host Configuration Protocol'), ('=CSMA/CD', 'Carrier Sense Multiple Access with Collision Detection'), ('=UDP', 'User Datagram Protocol'), ('=SMF', 'Single Mode Fiber (Monomodefaser)'), ('=HTTP', 'Hypertext Transfer Protocol'), ('=FTP', 'File Transfer Protocol'), ('=TTL', 'Time To Live (Lebenszeit eines IP-Pakets)'), ('=LAN', 'Local Area Network'), ('=OPC UA', 'OPC Unified Architecture'), ('=TSN', 'Time-Sensitive Networking (Echtzeit-Ethernet nach IEEE 802.1, nicht im LH)'),
    ('2. A) Was sind', 'Lösung (ergänzt, LH 12.3.4, S. 245–246): ' + _t('WH57-60', '2').split(' B) ')[0][3:]),
    ('B) Nenne', 'Lösung (ergänzt): ' + _t('WH57-60', '2').split(' B) ')[1]),
    ('3. Erkläre', w('WH57-60', '3')),
    ('4. A) Erkläre', 'Lösung (ergänzt, LH 13.1, S. 254–256): ' + _t('WH57-60', '4').split(' B) ')[0][3:]),
    ('B) Was bedeutet', 'Lösung (ergänzt, LH S. 256): ' + _t('WH57-60', '4').split(' B) ')[1])]
WFSPEC['WH_L13_Wiederholungsfragen_L09-12a.pdf'] = WFSPEC['WH_L13_Wiederholungsfragen_L09-12.pdf']


def wiederholungsfragen():
    for fn, spec in WFSPEC.items():
        doc = fitz.open(os.path.join(ORIG, fn)); page = doc[0]
        rs = rows(page, ymin=110, ymax=788, xmax=500)
        hl = sorted({round(d['rect'].y0) for d in page.get_drawings() if d['rect'].width > 300 and d['rect'].height < 3})
        anchors = []
        for key, text in spec:
            exact = key.startswith('='); k = key[1:] if exact else key
            hit = [r for r in rs if (r[3] == k if exact else r[3].startswith(k))]
            if not hit: WARN.append('%s: Anker «%s» nicht gefunden' % (fn, k)); continue
            anchors.append((hit[0], text, exact))
        astarts = {id(a[0]) for a in anchors}
        info = []
        for r, text, exact in anchors:
            i = rs.index(r)
            if exact:   # Lösung rechts neben dem Begriff
                tw = fitz.TextWriter(page.rect, color=BLUE)
                x = r[2] + FONT.text_length(r[3], 10) + 14
                tw.append((x, r[1] - 3), clean('= ' + text), font=FONT, fontsize=9.5); tw.write_text(page); continue
            y = r[1]
            for nx in rs[i + 1:]:
                if nx[0] - y > 4 or id(nx) in astarts: break
                y = nx[1]
            below = [n[0] for n in rs if n[0] > y + 0.5] + [h for h in hl if h > y + 3] + [786]
            yend = min(below) - 2; x0, x1 = 76, 522
            for fs in (9, 8.5, 8, 7.5, 7, 6.5, 6):
                if height(text, x1 - x0, fs) <= yend - (y + 2): break
            else: WARN.append('%s «%s»: passt nicht (%.0f pt Platz)' % (fn, r[3][:25], yend - y))
            draw(page, fitz.Rect(x0, y + 2, x1, 0), text, fs); info.append(fs)
        try: doc.subset_fonts()
        except Exception: pass
        doc.save(os.path.join(OUT, fn), garbage=4, deflate=True)
        print(fn, 'Schriftgrössen:', info)


if __name__ == '__main__':
    lehrheft(); wiederholungsfragen()
    import aufgaben_eintragen          # Aufgabenblätter, Wireshark und praktische Aufgaben im Lehrheft
    aufgaben_eintragen.aufgabenblaetter(); aufgaben_eintragen.lehrheft_praxis(); aufgaben_eintragen.warnungen()
    print('\nWARNUNGEN:' if WARN else '\nKeine Warnungen.'); [print(' -', x) for x in WARN]
