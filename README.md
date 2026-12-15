<p align="center"><img src="docs/icon.png" width="96" alt=""></p>

<h1 align="center">TKS Nachschlagewerk</h1>

<p align="center">
Durchsuchbares Offline-Nachschlagewerk für das Fach <b>Technische Kommunikationssysteme (TKS)</b><br>
der Systemtechniker-Weiterbildung – gemacht für die Open-Book-Prüfung.
</p>

<p align="center">
<a href="../../releases/latest"><img src="https://img.shields.io/github/v/release/StevenMatzinger93/tks-nachschlagewerk?label=Neueste%20Version&style=for-the-badge&color=c2410c" alt="Neueste Version"></a>
</p>

---

## ⬇️ Herunterladen – in 3 Schritten

> Du brauchst **kein GitHub-Konto** und musst **nichts installieren**.

1. **Hier klicken:** 👉 **[Neueste Version öffnen](../../releases/latest)**
2. Ganz unten bei **«Assets»** auf **`TKS_Nachschlagewerk.exe`** klicken. Der Download startet (ca. 37 MB).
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

| Kürzel | Dokument |
|---|---|
| **LH** | Lehrheft Technische Kommunikationssysteme (sfb) |
| **LÖS** | Lösungsheft – alle Fragen aus dem Lehrheft und alle Wiederholungsfragen mit Antworten |
| **WF…** | Wiederholungsfragen L05 – L57 (mit Antwortblättern, soweit vorhanden) |
| **A-L…** | Aufgabenblätter L10, L16, L18, L33 |
| **WS** | Netzwerkanalyse mit Wireshark (Kap. 5.7) |
| **CODE-L42** | Programmcode openTCPcom (offene TCP-Kommunikation) |

Die vollständige Liste steht in [`quellen/dokumente.json`](quellen/dokumente.json), die Änderungen pro Version im [CHANGELOG](CHANGELOG.md).

**Lösungen direkt bei den Fragen:** Im Lehrheft und auf den Wiederholungsfragen-Blättern steht die Lösung **blau unter jeder Frage**. Das Lösungsheft (LÖS) fasst alle Fragen und Antworten zusätzlich an einem Ort zusammen.

**Zum Lösungsheft:** Jede Antwort ist markiert – **LH-Lösung** (aus dem Lehrheft, Kap. 16), **WF-Antwort** (Antwortblatt) oder **Ergänzt** (zusätzlich erarbeitet, mit Fundstelle im Lehrheft; «nicht im LH» = allgemeines Fachwissen). Ergänzte Antworten bitte selbst kurz gegenprüfen.

### Grenzen

- Text **in Bildern** (Screenshots, Schemas) wird per Texterkennung (OCR) gefunden und ist in der Trefferliste mit «Bildtext» markiert. Die Erkennung ist nicht fehlerfrei: sehr kleine, schräge oder handschriftliche Beschriftungen können fehlen oder falsch gelesen sein.
- Bei Wiederholungsfragen und Aufgabenblättern ist die **Kapitelzuordnung automatisch** (nach Inhalt) und mit *(autom.)* markiert – einzelne Zuordnungen können danebenliegen.

---

## 🔄 Neue Version?

Die App prüft beim Start (falls Internet vorhanden), ob es eine neuere Version gibt, und zeigt unten rechts einen Hinweis **«Neue Version verfügbar»**. Einfach die neue exe herunterladen und die alte löschen.

Alle Versionen: **[Releases](../../releases)**

---

## ⚖️ Hinweis zu den Inhalten

Das Lehrheft und die Unterlagen stammen von der **sfb** und werden **mit deren Erlaubnis** hier zur Verfügung gestellt. Alle Rechte an den Lehrmitteln liegen bei der sfb. Das Nachschlagewerk ist eine private Lernhilfe von Kursteilnehmenden, kein offizielles Produkt der sfb.

---

<details>
<summary><b>Für die Pflege des Projekts (neue Dokumente, neue Version)</b></summary>

Siehe **[PFLEGE.md](PFLEGE.md)**.

</details>
