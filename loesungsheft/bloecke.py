"""Hilfsfunktionen für die Lösungsvorschläge (aufgaben_content.py): Blöcke als HTML oder als Text."""
import html

E = html.escape
BLAU = '#0a389e'

CSS = '''
.lv{color:%s}
.lv h4{font-size:11pt;margin:9pt 0 3pt;color:#111}
.lv p{margin:3pt 0}
.lv ul{margin:2pt 0 4pt 0;padding-left:15pt}
.lv li{margin:1.5pt 0}
.lv pre{font-family:"DejaVu Sans Mono",Consolas,monospace;font-size:8.2pt;line-height:1.3;background:#f3f6fd;
        border-left:2.5px solid %s;padding:5pt 7pt;margin:4pt 0;white-space:pre-wrap;break-inside:auto;color:#0b2d7a}
.lv table{border-collapse:collapse;margin:4pt 0;font-size:8.8pt;width:100%%;table-layout:fixed}
.lv th,.lv td{border:1px solid #9fb3df;padding:2pt 4pt;text-align:left;vertical-align:top;overflow-wrap:anywhere}
.lv th{background:#e6edfb;color:#111}
''' % (BLAU, BLAU)


def html_bloecke(bloecke):
    h = ''
    for art, inhalt in bloecke:
        if art == 'h': h += f'<h4>{E(inhalt)}</h4>'
        elif art == 'p': h += f'<p>{E(inhalt)}</p>'
        elif art == 'code': h += f'<pre>{E(inhalt)}</pre>'
        elif art == 'li': h += '<ul>' + ''.join(f'<li>{E(x)}</li>' for x in inhalt) + '</ul>'
        elif art == 'tbl':
            kopf, *zeilen = inhalt
            h += '<table><tr>' + ''.join(f'<th>{E(x)}</th>' for x in kopf) + '</tr>'
            h += ''.join('<tr>' + ''.join(f'<td>{E(x)}</td>' for x in z) + '</tr>' for z in zeilen) + '</table>'
    return f'<div class="lv">{h}</div>'


def text_bloecke(bloecke):
    """Blöcke als einfacher Text (für Felder direkt auf der Seite)."""
    out = []
    for art, inhalt in bloecke:
        if art in ('h', 'p'): out.append(inhalt)
        elif art == 'li': out.extend(inhalt)
        elif art == 'code': out.append(inhalt)
        elif art == 'tbl': out.extend(' · '.join(z) for z in inhalt[1:])
    return '\n'.join(out)
