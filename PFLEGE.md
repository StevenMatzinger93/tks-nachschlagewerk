# Pflege des Nachschlagewerks

## Der einfachste Weg: im Claude-Chat

1. Neues PDF (z. B. neue Wiederholungsfragen) im TKS-Projekt in den Chat ziehen.
2. Schreiben: *«Füge das ins Nachschlagewerk ein und veröffentliche eine neue Version.»*
3. Claude
   - legt das PDF in `quellen/` ab und trägt es in `quellen/dokumente.json` ein,
   - löst neue Fragen/Aufgaben und trägt die Lösungen **direkt bei der Frage** ein (es kommen keine leeren Übungsblätter ins Nachschlagewerk),
   - ergänzt das Lösungsheft (`loesungsheft/loes_content.py` bzw. `loesungsheft/aufgaben_content.py`),
   - baut und testet die HTML-Datei,
   - erhöht die Version in `VERSION`, schreibt den Eintrag im `CHANGELOG.md`,
   - lädt alles hoch.
4. Sobald sich `VERSION` ändert, baut GitHub daraus automatisch die exe (ca. 5–10 Minuten) und veröffentlicht sie unter **Releases**.
   Fortschritt: Reiter **Actions** im Repo.

## Wo stehen die Lösungen?

| Dokument | Ort der Lösung |
|---|---|
| Lehrheft, Lernfragen | blau unter jeder Frage (bei Platzmangel wird der Rest der Seite verschoben) |
| Lehrheft, praktische Aufgaben | eigene Seite direkt nach der Aufgabe: auf der vorhandenen Leerseite, sonst eingefügt mit Seitenzahl «…a» (z. B. 155a) |
| Wiederholungsfragen | im freien Feld unter jeder Frage |
| Aufgabenblätter L10, L16, Wireshark | Hinweis «→ Lösungsvorschlag: Seite …» bei jeder Aufgabe, Lösungsseiten direkt danach |
| Aufgabenblätter L18, L33 | direkt auf dem Blatt (freies Feld bzw. neben dem Bild) |

## Versionsnummern

`HAUPT.NEBEN.KORREKTUR`, z. B. `1.2.0`

| Änderung | Beispiel | Neue Version |
|---|---|---|
| Neue Dokumente / neue Lösungen | Wiederholungsfragen L61 dazu | 1.3.0 → **1.4.0** |
| Korrekturen, Tippfehler, kleine Verbesserungen | Antwort korrigiert | 1.4.0 → **1.4.1** |
| Grosser Umbau / neues Lehrheft | neue Lehrheft-Ausgabe | 1.4.1 → **2.0.0** |

## Aufbau des Repos

```
quellen/                  alle PDFs (mit eingetragenen Lösungen) + dokumente.json (Reihenfolge, Name, Kürzel, Art)
quellen/original/         unveränderte Originale von Lehrheft, Wiederholungsfragen und Aufgabenblättern
loesungsheft/loes_content.py      Lösungen zu Lernfragen (Lehrheft) und Wiederholungsfragen
loesungsheft/aufgaben_content.py  Lösungsvorschläge zu Aufgabenblättern, Wireshark-Lernaufgabe, praktischen Aufgaben
loesungsheft/eintragen.py trägt alle Lösungen direkt in die PDFs ein (quellen/original -> quellen);
                          ruft dafür auch aufgaben_eintragen.py auf (Lösungsseiten nach den Aufgaben)
loesungsheft/mkloes.py    erzeugt das Lösungsheft (Teil A–D) aus beiden Inhaltsdateien
werkzeug/bauen.py         baut dist/TKS_Nachschlagewerk.html aus den Quellen
werkzeug/ocr.py           Texterkennung für Bilder -> quellen/ocr/*.json (nach neuen/geänderten PDFs einmal ausführen)
werkzeug/build.py         Textanalyse: Kapitel, Abschnitte, Titel, Suchindex
werkzeug/template.html    Oberfläche (Suche, Anzeige)
werkzeug/rechner.html     Reiter «Rechner» (wird beim Bauen eingefügt)
app/                      Windows-App (Fenster mit WebView2) + Icon
.github/workflows/        automatischer Bau der exe und Veröffentlichung, sobald VERSION geändert wird
VERSION                   aktuelle Versionsnummer
CHANGELOG.md              Änderungen pro Version (erscheint im Release-Text)
```

## Einträge in `quellen/dokumente.json`

```json
{
  "datei": "WH_L61_Wiederholungsfragen_L57-60.pdf",
  "name": "Wiederholungsfragen Lektion 57–60 (L61)",
  "kuerzel": "WH57-60",
  "art": "wf",
  "kategorie": "WH"
}
```

- **Reihenfolge** in der Liste = Reihenfolge im Nachschlagewerk (Lehrheft zuerst, dann nach Lektion).
- **kategorie** (= Anfang von Dateiname und Kürzel): `LH` Lehrheft · `LÖS` Lösungsheft (Datei `LOES_…`) · `LZK` Prüfungen · `WH` Wiederholungsfragen · `AU` Aufgabenblätter · `UL` weitere Unterlagen · `CODE` Programmcode. Daraus entstehen die Gruppen und Knöpfe «Nur …» in der Quellenauswahl.
- **art:** `lh` Lehrheft · `loes` Lösungsheft · `wf` Wiederholungsfragen · `auf` Aufgabenblatt · `ws` Unterlage mit nummerierten Kapiteln · `code` Programmcode
- **kapitel** (optional): feste Kapitelzuordnung, z. B. `"kapitel": "5"`. Ohne Angabe wird automatisch nach Inhalt zugeordnet.

## Von Hand bauen (optional)

Linux/WSL mit Python 3:

```bash
sudo apt install poppler-utils
pip install pillow
sudo apt install tesseract-ocr tesseract-ocr-deu && pip install pymupdf
python werkzeug/ocr.py                # Text in Bildern erkennen (nur bei neuen/geänderten PDFs nötig)
python werkzeug/bauen.py              # -> dist/TKS_Nachschlagewerk.html
# Lösungen neu eintragen und Lösungsheft erzeugen (nach Änderungen an loes_content.py / aufgaben_content.py):
pip install pymupdf playwright && playwright install chromium
python loesungsheft/eintragen.py      # immer ganz laufen lassen: startet bei quellen/original
python loesungsheft/mkloes.py         # -> quellen/LOES_Loesungsheft_TKS.pdf
python werkzeug/ocr.py                # danach Texterkennung für die geänderten PDFs
```

Neue Version veröffentlichen:

```bash
echo 1.1.0 > VERSION                  # und Abschnitt "## 1.1.0 – Datum" im CHANGELOG.md
git commit -am "Version 1.1.0" && git push
```

GitHub erstellt dann selbst das Tag `v1.1.0` und das Release. Ohne Änderung an `VERSION` wird nichts veröffentlicht (Korrekturen können so gesammelt werden).

Die exe wird nur auf GitHub (Windows-Runner) gebaut. Lokal starten ohne exe: `python app/nachschlagewerk_app.py` (nach `pip install pywebview` und einem Build in `dist/`).
