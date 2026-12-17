"""Erzeugt quellen/LOES_Loesungsheft_TKS.pdf aus loes_content.py.
Aufruf: python loesungsheft/mkloes.py   (braucht: pip install playwright && playwright install chromium)
"""
import html, asyncio, sys, os
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
sys.path.insert(0,HERE)
from loes_content import TEIL_A, TEIL_B, LH, WF, ERG
from aufgaben_content import AUFGABENBLAETTER, PRAXIS
from bloecke import CSS, html_bloecke
E=html.escape
col={LH:'#1d4ed8',WF:'#047857',ERG:'#c2410c'}
def ans(items):
    h=''
    for tag,text,src in items:
        lab=tag+((' · '+src) if src else '')
        body='<br>'.join(E(t) for t in text.split('\n'))
        h+=f'<div class="a"><span class="tag" style="color:{col[tag]};border-color:{col[tag]}">{E(lab)}</span> {body}</div>'
    return h
h='''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>
@page{size:A4;margin:18mm 18mm 18mm 20mm}
body{font-family:"DejaVu Sans",Arial,sans-serif;font-size:10.5pt;line-height:1.38;color:#111}
h1{font-size:20pt;margin:0 0 6pt}
h2{font-size:15pt;margin:16pt 0 6pt;break-after:avoid}
h3{font-size:13pt;margin:14pt 0 2pt;break-after:avoid;border-bottom:1px solid #bbb;padding-bottom:2pt}
.src{font-size:9pt;color:#555;margin:0 0 6pt}
.q{margin:8pt 0 2pt;font-weight:bold;break-after:avoid}
.a{margin:2pt 0 2pt 16pt;break-inside:avoid}
.tag{margin-right:5pt;font-size:8pt;font-weight:bold;border:1px solid;border-radius:3px;padding:0 3px;white-space:nowrap}
.lead{font-size:10pt;color:#333}
.pb{break-before:page}
.lvtag{font-size:8pt;font-weight:bold;color:#c2410c;border:1px solid #c2410c;border-radius:3px;padding:0 3px;margin-left:16pt}
.lvbox{margin:2pt 0 6pt 16pt}
'''+CSS+'''
</style></head><body>
<h1>Lösungsheft TKS</h1>
<p class="lead">Alle Fragen und Aufgaben aus dem Lehrheft und alle Wiederholungsfragen L05–L57 mit Antworten (Kürzel WH).<br>
Kennzeichnung: <b style="color:#1d4ed8">LH-Lösung</b> = Lösungsvorschlag aus dem Lehrheft Kap. 16 (mit Seitenzahl) · <b style="color:#047857">WH-Antwort</b> = Antwortblatt der Wiederholungsfragen · <b style="color:#c2410c">Ergänzt</b> = von Claude ergänzt oder korrigiert, mit Fundstelle im Lehrheft bzw. «nicht im LH», wenn die Antwort aus allgemeinem Fachwissen stammt. Ergänzte Antworten bitte vor der Prüfung kurz gegenprüfen.<br>
Teil C enthält die Lösungsvorschläge zu den Aufgabenblättern (L10, L16, L18, L33) und zur Wireshark-Lernaufgabe, Teil D die Lösungsvorschläge zu allen praktischen Aufgaben im Lehrheft. Diese stehen auch direkt in den Dokumenten bei der jeweiligen Aufgabe.</p>
<h2>Teil A – Fragen und Aufgaben aus dem Lehrheft</h2>
'''
for num,title,src,qs in TEIL_A:
    h+=f'<h3>{E(num)} {E(title)}</h3><div class="src">{E(src)}</div>'
    for n,q,a in qs: h+=f'<div class="q">{E(n)}. {E(q)}</div>'+ans(a)
h+='<h2 class="pb">Teil B – Wiederholungsfragen</h2>'
for k,title,note,qs in TEIL_B:
    h+=f'<h3>{E(k)} · {E(title)}</h3>'+(f'<div class="src">{E(note)}</div>' if note else '<div class="src">&nbsp;</div>')
    for n,q,a in qs: h+=f'<div class="q">{E(n)}. {E(q)}</div>'+ans(a)
h+='<h2 class="pb">Teil C – Aufgabenblätter und Wireshark-Lernaufgabe</h2>'
for bl in AUFGABENBLAETTER:
    h+=f'<h3>{E(bl["kuerzel"])} · {E(bl["titel"])}</h3><div class="src">Lösungsvorschlag ergänzt · steht auch direkt im Dokument</div>'
    for a in bl['aufgaben']:
        h+=f'<div class="q">{E(a["nr"])}) {E(a["titel"])}</div>'
        if a['loesung']: h+='<div class="lvbox">'+html_bloecke(a['loesung'])+'</div>'
        else: h+=f'<div class="a"><span class="tag" style="color:#c2410c;border-color:#c2410c">Ergänzt</span> {E(a["kurz"].replace("Lösung: ",""))}</div>'
h+='<h2 class="pb">Teil D – Praktische Aufgaben im Lehrheft</h2>'
for pr in PRAXIS:
    h+=f'<h3>{E(pr["num"])} {E(pr["titel"])}</h3><div class="src">Lösungsvorschlag ergänzt · steht im Lehrheft direkt nach der Aufgabe</div><div class="lvbox">'+html_bloecke(pr['loesung'])+'</div>'
h+='</body></html>'
TMP=os.path.join(HERE,'_loes.html'); open(TMP,'w',encoding='utf-8').write(h)
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.goto('file://'+TMP.replace(os.sep,'/') if TMP.startswith('/') else 'file:///'+TMP.replace(os.sep,'/'))
        await pg.pdf(path=os.path.join(ROOT,'quellen','LOES_Loesungsheft_TKS.pdf'),format='A4',print_background=True,
            display_header_footer=True,header_template='<span></span>',
            footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#888">Lösungsheft TKS · Seite <span class="pageNumber"></span> von <span class="totalPages"></span></div>',
            margin={'top':'18mm','bottom':'18mm','left':'20mm','right':'18mm'})
        await b.close()
asyncio.run(main())

os.remove(TMP)
print('Lösungsheft erstellt.')
