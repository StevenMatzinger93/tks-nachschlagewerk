<p align="center"><img src="docs/icon.png" width="96" alt=""></p>

<h1 align="center">TKS Nachschlagewerk</h1>

<p align="center">
Durchsuchbares Offline-Nachschlagewerk für das Fach <b>Technische Kommunikationssysteme (TKS)</b><br>
der Systemtechniker-Weiterbildung – gemacht für die Open-Book-Prüfung.
</p>

<p align="center">
<a href="../../releases/latest"><img src="https://img.shields.io/github/v/release/StevenMatzinger93/tks-nachschlagewerk?label=Neueste%20Version&style=for-the-badge&color=c2410c" alt="Neueste Version"></a>
<img src="https://img.shields.io/badge/Windows-exe-0078D4?style=for-the-badge&logo=windows&logoColor=white" alt="Windows">
<img src="https://img.shields.io/badge/offline-ohne%20Internet-2e7d32?style=for-the-badge" alt="Offline">
</p>

<p align="center">
🔎 Volltextsuche über alles &nbsp;·&nbsp; 📘 Lehrheft originalgetreu &nbsp;·&nbsp; ✅ Lösungen direkt bei jeder Frage und Aufgabe &nbsp;·&nbsp; 💻 Windows-App oder HTML
</p>

---

## ⬇️ Herunterladen – in 3 Schritten

> Du brauchst **kein GitHub-Konto** und musst **nichts installieren**.

1. **Hier klicken:** 👉 **[Neueste Version öffnen](../../releases/latest)**
2. Ganz unten bei **«Assets»** auf **`TKS_Nachschlagewerk.exe`** klicken. Der Download startet (ca. 44 MB).
3. Die Datei an einen Ort deiner Wahl verschieben (z. B. Desktop oder USB-Stick) und **doppelklicken**.

Fertig – das Nachschlagewerk öffnet sich in einem eigenen Fenster und funktioniert **ohne Internet**.

### Windows warnt beim ersten Start?

Weil die App nicht von einer grossen Firma signiert ist, zeigt Windows beim ersten Start evtl. eine blaue Meldung **«Der Computer wurde durch Windows geschützt»**.

➜ Auf **«Weitere Informationen»** klicken, dann auf **«Trotzdem ausführen»**. Das ist nur beim ersten Mal nötig.

> Der Browser (Edge/Chrome) fragt beim Download evtl. auch nach («Datei wird selten heruntergeladen») → **Behalten** wählen.

### Kein Windows oder die exe startet nicht?

Unter **Assets** liegt zusätzlich **`TKS_Nachschlagewerk.html`**. Diese Datei herunterladen und doppelklicken – sie öffnet sich in jedem Browser (Edge, Chrome, Firefox, Safari), auch auf Mac und Tablet, ebenfalls offline.

---

## 📖 So benutzt du das Nachschlagewerk

![Suche im Nachschlagewerk](docs/screenshot_suche.jpg)

**Links** ist die Suche, **rechts** das Lehrheft und alle Zusatzunterlagen originalgetreu untereinander.

### Suchen

| Was du eingibst | Was passiert |
|---|---|
| `subnetz` | findet auch *Subnetz-Maske*, *Subnetzen* … (Wortteile, Gross-/Kleinschreibung und Umlaute egal) |
| `subnetz maske` | beide Wörter müssen vorkommen |
| `subnezmaske` (Tippfehler) | findet nichts Wörtliches → sucht automatisch nach ähnlich geschriebenen Wörtern und zeigt an, welche |
| `"offene TCP"` | genau diese Wortfolge |
| `tcp -udp` | *tcp*, aber nicht dort, wo auch *udp* steht |
| 2. Feld **«Eingrenzen»** | zusätzlicher Begriff, der ebenfalls vorkommen muss |

**Optionen unter den Suchfeldern**

- **Begriffe zusammen:** im gleichen *Absatz*, auf der gleichen *Seite* (Standard) oder im gleichen *Abschnitt*
- **ganzes Wort:** `ip` findet dann nicht mehr *Prinzip*
- **nur Titel:** sucht nur in Kapitel-, Abschnitts- und Fragetiteln
- **Quellen:** jedes Dokument einzeln an-/abwählen, mit Trefferzahl. Knöpfe *Alle* und *Nur Lehrheft*

### Die Trefferliste

1. **Zusammenfassung** – wie viele Fundstellen auf wie vielen Seiten
2. **Kapitel und Titel mit dem Begriff** – oft der schnellste Weg zur richtigen Stelle
3. **Wo kommt es vor?** – Treffer pro Kapitel; Klick auf einen Balken grenzt auf dieses Kapitel ein
4. **Fundstellen** – nach Dokument → Kapitel → Abschnitt gruppiert, mit Textausschnitt

Ein Klick auf einen Treffer springt zur Stelle; sie ist auf der Seite **gelb** bzw. **orange** markiert.

### Tastatur

| Taste | Funktion |
|---|---|
| `Enter` / `Shift`+`Enter` | nächster / vorheriger Treffer |
| `Ctrl`+`F` oder `/` | ins Suchfeld springen |
| `F3` | nächster Treffer |

### Kopfleiste

- **LH-Seite:** gedruckte Seitenzahl des Lehrhefts eingeben → Sprung dorthin
- **− / + / Breite:** Zoom
- **▲ / ▼:** durch die Treffer blättern
- Links oben siehst du immer, **wo du gerade bist** (Dokument, Seite, Kapitel, Abschnitt).

Bei **leerem Suchfeld** zeigt die linke Seite das **Inhaltsverzeichnis** des Lehrhefts und darunter alle **weiteren Unterlagen** zum Anklicken.

![Inhaltsverzeichnis](docs/screenshot_inhalt.jpg)

---

## 📚 Was ist drin?

| Kürzel | Dokument | Lösungen |
|---|---|---|
| **LH** | Lehrheft Technische Kommunikationssysteme (sfb) | ✅ blau unter jeder Lernfrage · ✅ eigene Lösungsseite nach jeder praktischen Aufgabe |
| **LÖS** | Lösungsheft: alles an einem Ort (Teil A Lehrheft-Fragen, B Wiederholungsfragen, C Aufgabenblätter, D praktische Aufgaben) | ✅ |
| **WF…** | Wiederholungsfragen L05 – L57 | ✅ im Feld unter jeder Frage |
| **A-L10, A-L16** | Aufgabenblätter ST-Programmierung (Flanken, CASE, FB, Loop, Taskzeit, Lauflicht) | ✅ Hinweis bei jeder Aufgabe + Lösungsseiten mit Code |
| **A-L18, A-L33** | Aufgabenblätter MAC/IP/Subnetz und PROFIdrive-Applikationsklassen | ✅ direkt auf dem Blatt |
| **WS** | Netzwerkanalyse mit Wireshark (Kap. 5.7) inkl. Lernaufgabe | ✅ Lösungsseite am Schluss |
| **CODE-L42** | Programmcode openTCPcom (Lösung zur praktischen Aufgabe 10.4) | – |
| **P3** | Prüfung 3 (Vorlage, rekonstruiert) mit allen 13 Aufgaben | ✅ |

![Lösungen direkt bei den Fragen](docs/screenshot_loesungen.jpg)

### ✅ Was ist gelöst?

| Bereich | Umfang |
|---|---|
| Lernfragen im Lehrheft | alle 14 Abschnitte (1.1.3 bis 12.1.5), 72 Fragen |
| Praktische Aufgaben im Lehrheft | alle 9: 4.5, 7.5, 8.7, 9.4, 10.4, 12.4, 13.2, 14.3, 14.5 |
| Wiederholungsfragen | alle 14 Blätter L05 – L57, 64 Fragen |
| Aufgabenblätter | L10 (4), L16 (5), L18 (2 mit 7 Teilfragen), L33 (3) |
| Wireshark-Lernaufgabe | beide Teile |
| Prüfung 3 (Vorlage) | alle 13 Aufgaben |

Kapitel 13 (MQTT) und 14 (Web-Technologie) haben im Lehrheft keine Lernfragen, nur die praktischen Aufgaben 13.2, 14.3 und 14.5 – diese sind gelöst.

**Herkunft der Lösungen:** Jede Antwort ist markiert – **LH-Lösung** (aus dem Lehrheft, Kap. 16), **WF-Antwort** (Antwortblatt) oder **Ergänzt** bzw. **Lösungsvorschlag** (zusätzlich erarbeitet). Die Lösungsvorschläge zu den Aufgabenblättern und praktischen Aufgaben stammen nicht aus dem Lehrmittel: bitte vor der Prüfung kurz gegenprüfen. Die vollständige Liste der Dokumente steht in [`quellen/dokumente.json`](quellen/dokumente.json), die Änderungen pro Version im [CHANGELOG](CHANGELOG.md).

### Grenzen

- Text **in Bildern** (Screenshots, Schemas) wird per Texterkennung (OCR) gefunden und ist in der Trefferliste mit «Bildtext» markiert. Die Erkennung ist nicht fehlerfrei: sehr kleine, schräge oder handschriftliche Beschriftungen können fehlen oder falsch gelesen sein.
- Bei Wiederholungsfragen und Aufgabenblättern ist die **Kapitelzuordnung automatisch** (nach Inhalt) und mit *(autom.)* markiert – einzelne Zuordnungen können danebenliegen.

---

## 🔄 Neue Version?

Das Nachschlagewerk prüft beim Start (falls Internet vorhanden), ob es eine neuere Version gibt. Wenn ja, erscheint **oben ein oranger Hinweis «Neue Version … ist verfügbar»** mit dem Knopf **«Jetzt herunterladen»**.

> **Wichtig:** Die exe aktualisiert sich **nicht von selbst**. Lade die neue exe herunter und ersetze damit die alte – sonst siehst du weiterhin den alten Stand. Welche Version du gerade offen hast, steht oben links neben dem Titel (z. B. *v1.4.0*).

Alle Versionen mit Änderungen: **[Releases](../../releases)**

---

## ⚖️ Hinweis zu den Inhalten

Das Lehrheft und die Unterlagen stammen von der **sfb** und werden **mit deren Erlaubnis** hier zur Verfügung gestellt. Alle Rechte an den Lehrmitteln liegen bei der sfb. Das Nachschlagewerk ist eine private Lernhilfe von Kursteilnehmenden, kein offizielles Produkt der sfb.

---

<details>
<summary><b>Für die Pflege des Projekts (neue Dokumente, neue Version)</b></summary>

Siehe **[PFLEGE.md](PFLEGE.md)**.

</details>
