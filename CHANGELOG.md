# Änderungen

## 1.6.0 – 18.12.2026

Neue Blätter L61–L67, Rechner mit Erklärung.

- Neu: **WH57-60** Wiederholungsfragen Lektion 57–60 (L61) mit Lösungen direkt bei jeder Frage: 15 Abkürzungen, OPC-UA-Services, Pub/Sub bei OPC UA und MQTT, MQTT mit Broker, Topic, Payload und QoS; auch im Lösungsheft
- Neu: **AU-L61** Aufgaben VPN, **AU-L66** Aufgaben FTP/HTML, **AU-L67** Aufgabe OPC-UA-Client mit Node-RED (12 Seiten Anleitung, nach Abschnitten gegliedert, Screenshots durchsuchbar)
- Reiter **Rechner** neu aufgebaut: alle Rechner gross untereinander statt in Kacheln, mit Sprungliste links. Jeder Rechner erklärt zuerst kurz die Theorie (was ist das, Formel, wozu, Beispiel) und was er rechnet
- Zugangspasswörter (VPN, FTP) sind in den Aufgabenblättern und im Lehrheft (14.3) unkenntlich gemacht

## 1.5.1 – 17.12.2026

Korrektur: Die exe zeigt jetzt wirklich den neuen Inhalt.

- Die Windows-App zeigte nach einem Update teilweise noch den Inhalt einer alten Version (z. B. v1.0.0 links oben, obwohl im Fenstertitel v1.5.0 stand). Ursache war der Zwischenspeicher von WebView2. Jede Version wird jetzt unter einem eigenen Namen geladen, dadurch erscheint immer der aktuelle Inhalt.

## 1.5.0 – 17.12.2026

Alle drei Prüfungen mit Musterlösung, Dateien nach Kategorie geordnet, neuer Reiter «Rechner».

- Neu: **LZK1** (Prüfung 1, 15 Aufgaben) und **LZK2** (Prüfung 2, 16 Aufgaben) mit Musterlösung; Prüfung 3 heisst jetzt **LZK3**
- Alle Dateien tragen eine Kategorie im Kürzel und im Dateinamen: LH Lehrheft, LÖS Lösungsheft, LZK Prüfungen, WH Wiederholungsfragen (vorher WF), AU Aufgabenblätter (vorher A-), UL Unterlagen (Wireshark, vorher WS), CODE Programmcode
- Quellenauswahl und Dokumentliste nach Kategorie gruppiert, mit Knöpfen «Nur LZK», «Nur WH», «Nur AU» …
- Suche findet Dokumente auch über Kürzel und Namen (z. B. `LZK1`, `WH13`, `Prüfung`) und zeigt sie zuoberst
- Neuer Reiter **🧮 Rechner**: IP-Adresse/Subnetz, Range → Präfix, Subnetze bilden, MAC-Adresse, Zahlensysteme, Übertragungszeit, Effizienz, Buszykluszeit, Wellenlänge, PROFIdrive Drehzahl, Steuerwort STW1 und Zustandswort ZSW1, jeweils mit Rechenweg und Lehrheft-Verweis

## 1.4.0 – 17.12.2026

Alle Aufgaben sind gelöst, und neue Versionen werden deutlich angezeigt.

- Praktische Aufgaben im Lehrheft (4.5, 7.5, 8.7, 9.4, 10.4, 12.4, 13.2, 14.3, 14.5): je eine Seite «Lösungsvorschlag» direkt nach der Aufgabe, mit ST-Code, Tabellen und Kontrollpunkten; im Inhaltsverzeichnis und in der Suche als eigener Abschnitt
- Aufgabenblätter L10 und L16: Hinweis bei jeder Aufgabe und Lösungsseiten mit vollständigem Code direkt nach dem Blatt
- Aufgabenblatt L18: alle Antworten im freien Feld unter den Fragen; L33: Lösung direkt neben jedem Bild
- Wireshark-Unterlage: Lösung zur Lernaufgabe (Unterschied DOS-Befehl/Online-Tool, erwartete Telegramme)
- Lösungsheft erweitert um Teil C (Aufgabenblätter, Wireshark) und Teil D (praktische Aufgaben), jetzt 28 Seiten
- Neue Version verfügbar? Ein deutlicher Hinweis oben mit Knopf «Jetzt herunterladen» (auch in der HTML-Datei im Browser)
- Eingefügte Lehrheft-Seiten tragen die Seitenzahl der Vorseite mit «a» (z. B. 155a); Sprung über «LH-Seite» bleibt korrekt
- README überarbeitet: Übersicht, was gelöst ist, neue Bilder

## 1.3.0 – 17.12.2026

Neue Quelle: Prüfung 3 mit Lösungen.

- Prüfung 3 (Vorlage) mit allen 13 Aufgaben und Lösungen nach Lehrheft als eigene Quelle «P3»; Grafiken (IRT-Intervalle, DCOM-Verbund, NAT-Sequenzdiagramm) sind ausgefüllt, jede Lösung nennt den Abschnitt im Lehrheft
- Prüfungsblätter: Aufgabentitel zeigen den Anfang der Frage statt der Punktzahl, Seitentitel die Aufgabe, die oben auf der Seite beginnt

## 1.2.0 – 15.12.2026

Die Suche findet mehr.

- Tippfehler werden toleriert: Findet ein Begriff nichts, sucht das Nachschlagewerk nach ähnlich geschriebenen Wörtern (z. B. `subnezmaske`, `profinett`) und zeigt an, wonach es stattdessen gesucht hat
- Text in Bildern ist durchsuchbar (Texterkennung/OCR): Beschriftungen in Schemas, Screenshots und Grafiken werden gefunden und auf dem Bild markiert; solche Treffer sind mit «Bildtext» gekennzeichnet

## 1.1.0 – 15.12.2026

Lösungen stehen jetzt direkt bei den Fragen.

- Lehrheft: bei allen 14 Abschnitten mit Lernfragen (1.1.3 bis 12.1.5) ist die Lösung blau unter jeder Frage eingetragen, mit Verweis auf die Seite im Lösungskapitel; Tabellen (OSI-Layer, LWL-Fasertypen) sind ausgefüllt
- Wiederholungsfragen L05–L57: die Lösung steht zusätzlich auf dem Fragenblatt im Feld unter jeder Frage (auch bei L57, wo es kein Antwortblatt gibt)
- Ergänzte oder korrigierte Antworten sind mit «Ergänzt» gekennzeichnet
- Die unveränderten Original-PDFs liegen in `quellen/original/`

## 1.0.0 – 12.12.2026

Erste Version.

- Lehrheft TKS (314 Seiten) mit Inhaltsverzeichnis, Kapitel- und Abschnittserkennung
- Lösungsheft: alle 14 Fragenblöcke aus dem Lehrheft und alle Wiederholungsfragen L05–L57 (136 Fragen) mit Antworten; fehlende Antworten ergänzt und gekennzeichnet
- Wiederholungsfragen L05–L57, Aufgabenblätter L10, L16, L18, L33, Wireshark-Unterlage, Code openTCPcom (L42)
- Volltextsuche mit Eingrenzen, Wortfolgen, Ausschluss, Quellenfilter, Kapitel-Übersicht und Markierung auf der Seite
- Windows-App mit eigenem Fenster und Hinweis auf neue Versionen
