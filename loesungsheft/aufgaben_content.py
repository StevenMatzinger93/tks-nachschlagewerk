# Lösungsvorschläge für die Aufgabenblätter, die Lernaufgabe Wireshark und die praktischen Aufgaben im Lehrheft.
# Von Claude erarbeitet (im Lehrheft gibt es dazu keine Lösungen). Vor der Prüfung kurz gegenprüfen.
#
# Blöcke:  ('h', Titel) · ('p', Absatz) · ('code', ST-Code) · ('li', [Punkte]) · ('tbl', [[Kopf...], [Zeile...], ...])
# Der Code ist Strukturierter Text (CODESYS V3); Variablennamen sind Vorschläge.

AUFGABENBLAETTER = [
# ------------------------------------------------------------------------------------------ L10
{'datei': 'AU_L10_Aufgaben.pdf', 'kuerzel': 'AU-L10', 'titel': 'Aufgaben L10 – Flanken, CASE, Funktionsbaustein (ST)',
 'aufgaben': [
  {'nr': '1', 'anker': '1) Flankenerkennung', 'titel': 'Flankenerkennung (IF THEN ELSE)', 'kurz': 'Lösung: Seite 2 – Eingang mit dem Wert des letzten Zyklus vergleichen.',
   'loesung': [
    ('p', 'Prinzip: Der Zustand des Eingangs wird am Ende jedes Zyklus in einer Hilfsvariablen gespeichert. Ist der Eingang jetzt TRUE und war er im letzten Zyklus FALSE, liegt eine positive Flanke vor; umgekehrt eine negative. Der Merker ist dadurch genau einen Zyklus lang TRUE.'),
    ('code', '''VAR
    xEingang     : BOOL;   (* digitaler Eingang *)
    xEingangAlt  : BOOL;   (* Zustand im letzten Zyklus *)
    xPosFlanke   : BOOL;   (* 1 Zyklus TRUE bei 0 -> 1 *)
    xNegFlanke   : BOOL;   (* 1 Zyklus TRUE bei 1 -> 0 *)
END_VAR

IF xEingang AND NOT xEingangAlt THEN
    xPosFlanke := TRUE;
ELSE
    xPosFlanke := FALSE;
END_IF

IF NOT xEingang AND xEingangAlt THEN
    xNegFlanke := TRUE;
ELSE
    xNegFlanke := FALSE;
END_IF

xEingangAlt := xEingang;   (* fuer den naechsten Zyklus merken *)'''),
    ('p', 'Kontrolle: Alternativ gibt es in CODESYS die Standard-Bausteine R_TRIG (positive Flanke) und F_TRIG (negative Flanke) mit demselben Verhalten.'),
   ]},
  {'nr': '2', 'anker': '2) Anzahl Tage', 'titel': 'Anzahl Tage im Monat mit Schaltjahr', 'kurz': 'Lösung: Seite 2 – Schaltjahr: durch 4 teilbar, aber nicht durch 100, ausser durch 400.',
   'loesung': [
    ('p', 'Regel: Ein Jahr ist ein Schaltjahr, wenn es durch 4 teilbar ist, aber nicht durch 100 – ausser es ist durch 400 teilbar.'),
    ('code', '''VAR
    Jahr     : INT := 2024;
    Monat    : INT := 2;
    Anz_Tage : INT;
END_VAR

CASE Monat OF
    1, 3, 5, 7, 8, 10, 12:
        Anz_Tage := 31;
    4, 6, 9, 11:
        Anz_Tage := 30;
    2:
        IF ((Jahr MOD 4 = 0) AND (Jahr MOD 100 <> 0)) OR (Jahr MOD 400 = 0) THEN
            Anz_Tage := 29;   (* Schaltjahr *)
        ELSE
            Anz_Tage := 28;
        END_IF
ELSE
    Anz_Tage := 0;            (* ungueltiger Monat *)
END_CASE'''),
    ('tbl', [['Jahr', 'durch 4', 'durch 100', 'durch 400', 'Februar'],
             ['2023', 'nein', 'nein', 'nein', '28 Tage'], ['2024', 'ja', 'nein', 'nein', '29 Tage'],
             ['1900', 'ja', 'ja', 'nein', '28 Tage'], ['2000', 'ja', 'ja', 'ja', '29 Tage']]),
   ]},
  {'nr': '3', 'anker': '3) Auswahl', 'titel': 'Auswahl der Rechenoperation (CASE)', 'kurz': 'Lösung: Seite 2–3 – CASE über die Steuervariable, Fehlerfälle abfangen.',
   'loesung': [
    ('p', 'Fehlercodes (Vorschlag): 0 = kein Fehler, 1 = Division durch 0, 2 = negative Basis bzw. negativer Radikand, 3 = Exponent nicht ganzzahlig, 4 = Wurzelexponent 0, 9 = unbekannte Rechenart. Vergleiche (7, 8) liefern 1.0 für TRUE und 0.0 für FALSE.'),
    ('code', '''VAR
    iRechenart : INT;      (* 1..8 *)
    rReal1     : REAL;
    rReal2     : REAL;
    rResultat  : REAL;
    iFehler    : INT;
END_VAR

rResultat := 0.0;
iFehler   := 0;

CASE iRechenart OF
    1: rResultat := rReal1 + rReal2;
    2: rResultat := rReal1 - rReal2;
    3: rResultat := rReal1 * rReal2;
    4: IF rReal2 = 0.0 THEN
           iFehler := 1;                                  (* Division durch 0 *)
       ELSE
           rResultat := rReal1 / rReal2;
       END_IF
    5: (* Potenz rReal1 hoch rReal2, nur ganze Exponenten *)
       IF rReal2 <> DINT_TO_REAL(REAL_TO_DINT(rReal2)) THEN
           iFehler := 3;
       ELSIF rReal1 < 0.0 THEN
           iFehler := 2;                                  (* negative Basis *)
       ELSE
           rResultat := EXPT(rReal1, rReal2);
       END_IF
    6: (* rReal2-te Wurzel aus rReal1, nur ganze Wurzelexponenten *)
       IF rReal2 <> DINT_TO_REAL(REAL_TO_DINT(rReal2)) THEN
           iFehler := 3;
       ELSIF rReal2 = 0.0 THEN
           iFehler := 4;
       ELSIF rReal1 < 0.0 THEN
           iFehler := 2;
       ELSE
           rResultat := EXPT(rReal1, 1.0 / rReal2);
       END_IF
    7: IF rReal1 > rReal2 THEN rResultat := 1.0; ELSE rResultat := 0.0; END_IF
    8: IF rReal1 < rReal2 THEN rResultat := 1.0; ELSE rResultat := 0.0; END_IF
ELSE
    iFehler := 9;                                         (* unbekannte Rechenart *)
END_CASE'''),
   ]},
  {'nr': '4', 'anker': '4) Funktionsbaustein', 'titel': 'Funktionsbaustein für die Rechenoperation', 'kurz': 'Lösung: Seite 3 – Code aus Aufgabe 3 in einen FB mit VAR_INPUT/VAR_OUTPUT.',
   'loesung': [
    ('p', 'Der Code aus Aufgabe 3 wird unverändert in den Rumpf des Funktionsbausteins übernommen. Ein- und Ausgänge werden als VAR_INPUT und VAR_OUTPUT deklariert. Jede Instanz hat ihre eigenen Daten.'),
    ('code', '''FUNCTION_BLOCK FB_Rechnen
VAR_INPUT
    iRechenart : INT;
    rReal1     : REAL;
    rReal2     : REAL;
END_VAR
VAR_OUTPUT
    rResultat  : REAL;
    iFehler    : INT;    (* 0 = ok, siehe Fehlercodes *)
END_VAR
(* Rumpf: CASE-Anweisung aus Aufgabe 3 *)

(* Aufruf im PLC_PRG *)
PROGRAM PLC_PRG
VAR
    fbRechnen : FB_Rechnen;
    rErgebnis : REAL;
    iFehler   : INT;
END_VAR
fbRechnen(iRechenart := 4, rReal1 := 10.0, rReal2 := 4.0);
rErgebnis := fbRechnen.rResultat;   (* 2.5 *)
iFehler   := fbRechnen.iFehler;     (* 0 *)'''),
   ]},
 ]},
# ------------------------------------------------------------------------------------------ L16
{'datei': 'AU_L16_Aufgaben.pdf', 'kuerzel': 'AU-L16', 'titel': 'Aufgaben L16 – Loop, Taskzeit, Visualisierung, FirstScan, Lauflicht (ST)',
 'aufgaben': [
  {'nr': '1', 'anker': '1) Loop', 'titel': 'Loop (FOR TO DO) mit SIZEOF', 'kurz': 'Lösung: Seite 2 – Max. Index = SIZEOF(Array) / SIZEOF(Element) - 1.',
   'loesung': [
    ('p', 'SIZEOF liefert die Grösse in Byte. Die Anzahl Elemente ist Gesamtgrösse geteilt durch Grösse eines Elements; bei Index ab 0 ist der letzte Index eins kleiner.'),
    ('code', '''VAR
    aWerte  : ARRAY[0..9] OF INT;
    iMaxIdx : INT;
    i       : INT;
END_VAR

iMaxIdx := SIZEOF(aWerte) / SIZEOF(aWerte[0]) - 1;   (* 20 Byte / 2 Byte - 1 = 9 *)
FOR i := 0 TO iMaxIdx DO
    aWerte[i] := i * 10;                             (* 0, 10, 20 ... 90 *)
END_FOR'''),
   ]},
  {'nr': '2', 'anker': '2) Function', 'titel': 'Funktion Taskzeit und Timer 1,5 s', 'kurz': 'Lösung: Seite 2 – Taskintervall mit CmpIecTask lesen, Zeit pro Zyklus aufsummieren.',
   'loesung': [
    ('p', 'Die Bibliothek «CmpIecTask» im Bibliotheksverwalter hinzufügen. Die Funktion holt das Handle der aktuellen Task und liest daraus das eingestellte Intervall (in µs).'),
    ('code', '''FUNCTION F_Taskzeit : TIME
VAR
    hTask   : RTS_IEC_HANDLE;
    pInfo   : POINTER TO Task_Info2;
    Result  : RTS_IEC_RESULT;
END_VAR

hTask := IecTaskGetCurrent(ADR(Result));
pInfo := IecTaskGetInfo3(hTask, ADR(Result));
IF pInfo <> 0 THEN
    F_Taskzeit := DWORD_TO_TIME(pInfo^.dwInterval / 1000);   (* us -> ms *)
ELSE
    F_Taskzeit := T#0MS;
END_IF'''),
    ('p', 'Timer: In jedem Zyklus die Taskzeit aufsummieren; sobald 1,5 s erreicht sind, Zähler erhöhen und die 1,5 s abziehen (so geht kein Rest verloren).'),
    ('code', '''VAR
    tZyklus  : TIME;
    tSumme   : TIME;
    iZaehler : INT;
END_VAR

tZyklus := F_Taskzeit();
tSumme  := tSumme + tZyklus;
IF tSumme >= T#1500MS THEN
    tSumme   := tSumme - T#1500MS;
    iZaehler := iZaehler + 1;
END_IF'''),
   ]},
  {'nr': '3', 'anker': '3) Visualisierung', 'titel': 'Visualisierung «Tage im Monat» und «Rechnen»', 'kurz': 'Lösung: Seite 2 – Elemente und Variablen siehe Tabelle.',
   'loesung': [
    ('p', 'Im Projekt ein Objekt «Visualisierung» anlegen und die Elemente mit den Variablen aus L10 verbinden (Eigenschaft «Variable» bzw. «Text-Variable»).'),
    ('tbl', [['Element', 'Variable', 'Einstellung'],
             ['Texteingabe «Jahr»', 'PLC_PRG.Jahr', 'Eingabekonfiguration: Text eingeben, Min. 1582'],
             ['Kombinationsfeld / Spin «Monat»', 'PLC_PRG.Monat', 'Werte 1 bis 12'],
             ['Textfeld «Anzahl Tage»', 'PLC_PRG.Anz_Tage', 'Text: %d (nur Anzeige)'],
             ['Kombinationsfeld «Operation»', 'fbRechnen.iRechenart', 'Textliste: Addition, Subtraktion, …'],
             ['Texteingaben «Zahl 1», «Zahl 2»', 'rReal1, rReal2', 'Text: %.3f'],
             ['Textfeld «Resultat»', 'rErgebnis', 'Text: %.3f'],
             ['Taster «Rechnen» + Lampe «Fehler»', 'xRechnen, iFehler <> 0', 'Taster tastend; Lampe zeigt Fehler']]),
   ]},
  {'nr': '4', 'anker': '4) FirstScan', 'titel': 'FirstScan', 'kurz': 'Lösung: Seite 3 – Variable mit Initialwert TRUE, am Programmende auf FALSE.',
   'loesung': [
    ('p', 'Eine lokale Variable mit Initialwert TRUE wird am Ende des Programms auf FALSE gesetzt. Damit ist sie nur im ersten Zyklus TRUE. Weil jede Task eigene Zyklen hat, braucht jedes Programm (jede Task) eine eigene solche Variable.'),
    ('code', '''PROGRAM PLC_PRG          (* laeuft in der MainTask *)
VAR
    xFirstScan : BOOL := TRUE;
END_VAR

IF xFirstScan THEN
    (* Initialisierungen, z. B. Taskzeit einmal lesen *)
END_IF

(* ... restliches Programm ... *)

xFirstScan := FALSE;     (* letzte Anweisung: ab Zyklus 2 FALSE *)'''),
   ]},
  {'nr': '5', 'anker': '5) Lauflicht', 'titel': 'Lauflicht mit 9 Lampen', 'kurz': 'Lösung: Seite 3 – Taskzeit im FirstScan lesen, Zeit aufsummieren, Lampe weiterschalten.',
   'loesung': [
    ('code', '''PROGRAM PLC_PRG
VAR
    xFirstScan    : BOOL := TRUE;
    tZyklus       : TIME;
    tAbgelaufen   : TIME;
    iSchrittzeit  : INT := 500;          (* Potentiometer 100..1100 ms *)
    xStart, xStopp: BOOL;                (* Taster der Visualisierung *)
    xLaeuft       : BOOL;
    iPos          : INT := 1;            (* aktive Lampe 1..9 *)
    axLampe       : ARRAY[1..9] OF BOOL;
    i             : INT;
END_VAR

IF xFirstScan THEN
    tZyklus := F_Taskzeit();             (* Funktion aus Aufgabe 2 *)
END_IF

IF xStart THEN xLaeuft := TRUE;  END_IF
IF xStopp THEN xLaeuft := FALSE; END_IF

IF xLaeuft THEN
    tAbgelaufen := tAbgelaufen + tZyklus;
    IF tAbgelaufen >= INT_TO_TIME(iSchrittzeit) THEN
        tAbgelaufen := T#0MS;
        iPos := iPos + 1;
        IF iPos > 9 THEN iPos := 1; END_IF
    END_IF
END_IF

FOR i := 1 TO 9 DO
    axLampe[i] := xLaeuft AND (i = iPos);
END_FOR

xFirstScan := FALSE;'''),
    ('p', 'Visualisierung: 9 Lampen mit axLampe[1] bis axLampe[9] verbinden; Potentiometer (Drehknopf) mit iSchrittzeit, Skala 100 bis 1100; Taster Start mit xStart und Stopp mit xStopp (Eingabekonfiguration «tastend»).'),
   ]},
 ]},
# ------------------------------------------------------------------------------------------ L18
{'datei': 'AU_L18_Aufgaben.pdf', 'kuerzel': 'AU-L18', 'titel': 'Aufgaben L18 – MAC- und IP-Adresse, Subnetzmaske',
 'aufgaben': [
  {'nr': '1', 'anker': '1) MAC und IP', 'titel': 'MAC- und IP-Adresse des eigenen PCs', 'kurz': '',
   'loesung': [
    ('p', 'Ermitteln: Eingabeaufforderung (Win + R, cmd) → ipconfig /all. Beim aktiven Adapter (WLAN oder Ethernet) stehen «Physische Adresse» (MAC) und «IPv4-Adresse». Die Werte sind je PC verschieden.'),
    ('li', ['a) Die ersten 3 Byte (24 Bit) der MAC-Adresse sind die Hersteller-Kennung (OUI); die letzten 3 Byte vergibt der Hersteller als fortlaufende Nummer (LH 5.2).',
            'b) Öffentliche IP-Adressbereiche werden von der IANA über regionale Vergabestellen (für Europa RIPE NCC) an die Provider eines Landes vergeben. Darum lässt sich eine öffentliche Adresse einem Land und Provider zuordnen; die private Adresse des PCs (z. B. 192.168.x.x) dagegen nicht.',
            'c) Ja: private Bereiche 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16 (nicht im Internet geroutet), Loopback 127.0.0.0/8, automatische Adressen 169.254.0.0/16 (APIPA), Multicast 224.0.0.0/4 (Klasse D) und reserviert 240.0.0.0/4 (Klasse E).',
            'd) Der DHCP-Server – zu Hause meist im Router, in der Firma ein zentraler Server (ipconfig /all zeigt ihn unter «DHCP-Server»). Bei fester Adresse wurde sie von Hand eingetragen.',
            'e) Lokal hat der Router die Adresse des «Standardgateways» (ipconfig, z. B. 192.168.1.1). Gegen das Internet hat er die vom Provider zugeteilte öffentliche Adresse, abfragbar z. B. mit ipleak.net.']),
   ]},
  {'nr': '2', 'anker': '2) Subnetz', 'titel': 'Subnetzmaske', 'kurz': '',
   'loesung': [
    ('li', ['a) Meist 255.255.255.0 (/24). Sie kommt zusammen mit der IP-Adresse vom DHCP-Server (oder wurde von Hand eingetragen).',
            'b) /27 = 255.255.255.224, Blockgrösse 2^5 = 32 Adressen. Netz 192.168.10.0, Broadcast 192.168.10.31. Nutzbare Adressen 192.168.10.1 bis 192.168.10.30 (30 Hosts). Direkt erreichbar sind also 192.168.10.2 bis .30 (die .1 ist der Rechner selbst); alles andere nur über ein Gateway.']),
   ]},
 ]},
# ------------------------------------------------------------------------------------------ L33
{'datei': 'AU_L33_Aufgaben.pdf', 'kuerzel': 'AU-L33', 'titel': 'Aufgaben L33 – PROFIdrive Applikationsklassen', 'inline_only': True,
 'aufgaben': [
  {'nr': '1', 'anker': '1) Hochregallager', 'titel': 'Hochregallager', 'kurz': 'Lösung: AK3 – Positionierantrieb (Lageregelung im Antrieb, Ein-Achs-Positionierung).', 'loesung': []},
  {'nr': '2', 'anker': '2) Pumpen', 'titel': 'Pumpen', 'kurz': 'Lösung: AK1 – Standardantrieb mit Drehzahlsollwert (Pumpen, Lüfter, Förderbänder).', 'loesung': []},
  {'nr': '3', 'anker': '3) Papiermaschinen', 'titel': 'Papiermaschinen', 'kurz': 'Lösung: AK6 – dezentrale Automatisierung, taktsynchron mit Querverkehr (Warenbahn im Gleichlauf).', 'loesung': []},
 ]},
# ------------------------------------------------------------------------------------------ Wireshark
{'datei': 'UL_L21_Netzwerkanalyse_Wireshark.pdf', 'kuerzel': 'UL-WS', 'titel': 'Lernaufgabe zu Netzwerkanalyse mit Wireshark (Kap. 5.7)', 'am_ende': True,
 'aufgaben': [
  {'nr': '1', 'anker': '1) Weg zum Server', 'titel': 'Weg zum Server / IP-Adressen', 'kurz': 'Lösung: Seite 8.',
   'loesung': [
    ('li', ['ping und tracert im DOS-Fenster messen vom eigenen PC aus: über den eigenen Router, den eigenen Provider und den eingestellten DNS-Server. tracert zeigt jeden Router (Hop) auf dem Weg mit seiner Antwortzeit.',
            'Das Online-Tool (dnstools.ws) misst vom Server des Anbieters aus, also von einem anderen Ort im Internet: andere Route, andere Hops, andere Antwortzeiten. Es zeigt zusätzlich DNS- und Standortinformationen und kann von mehreren Orten gleichzeitig messen.',
            'Bei grossen Diensten mit verteilten Servern (CDN) kann der gleiche Name je nach Standort eine andere IP-Adresse ergeben.',
            'Antwortet ein Server nicht auf ping («Zeitüberschreitung»), ist er nicht zwingend offline: Viele Firewalls blockieren ICMP.']),
   ]},
  {'nr': '2', 'anker': '2) Wireshark', 'titel': 'Messung mit Wireshark (erwartetes Ergebnis)', 'kurz': 'Erwartetes Ergebnis: Seite 8.',
   'loesung': [
    ('p', 'Mit dem Filter «dns or icmp» sieht man nach «ping lego.com»:'),
    ('li', ['DNS-Anfrage (Standard query A lego.com) vom PC an den DNS-Server, UDP Port 53, oft zusätzlich eine AAAA-Anfrage (IPv6).',
            'DNS-Antwort (Standard query response) mit der IP-Adresse von lego.com.',
            '4 × ICMP Echo (ping) request (Typ 8) vom PC an diese Adresse und 4 × Echo (ping) reply (Typ 0) zurück, mit Sequenznummer und TTL.',
            'In der Detailansicht: Ethernet II (Quell- und Ziel-MAC; Ziel ist der Router, nicht der Server), IPv4 (Quell- und Ziel-IP, TTL, Protokoll 1 = ICMP bzw. 17 = UDP), dann ICMP bzw. UDP/DNS.',
            'Mit «nslookup wireshark.org 8.8.8.8» erscheint nur eine DNS-Anfrage an 8.8.8.8 und deren Antwort, kein ICMP.']),
   ]},
 ]},
]

# ------------------------------------------------------------------------------------------ Lehrheft: praktische Aufgaben
# 'naechster': Überschrift, die auf die Aufgabe folgt. Die Lösungsseite kommt direkt davor
# (auf eine vorhandene Leerseite, sonst als neu eingefügte Seite ohne Seitenzahl).
PRAXIS = [
{'num': '4.5', 'titel': 'Praktische Aufgabe: Lauflicht', 'naechster': r'5\s+Die Ethernet',
 'loesung': [
  ('p', 'Lauflicht mit 8 Lampen, Schrittzeit 100 bis 1000 ms, Start und Stopp. Das PLC_PRG läuft in der MainTask alle 20 ms; ein Zähler zählt die Zyklen seit dem letzten Lampenwechsel.'),
  ('code', '''PROGRAM PLC_PRG
VAR
    xStart, xStopp : BOOL;               (* Taster der Visualisierung *)
    xLaeuft        : BOOL;
    iSchrittzeit   : INT := 500;          (* Potentiometer 100..1000 ms *)
    iZaehler       : INT;                 (* Zyklen seit letztem Wechsel *)
    iLampe         : INT := 0;            (* aktive Lampe 0..7 *)
    axLampe        : ARRAY[0..7] OF BOOL;
    i              : INT;
END_VAR
VAR CONSTANT
    ciZyklus_ms    : INT := 20;           (* Intervall MainTask *)
END_VAR

IF xStart THEN xLaeuft := TRUE;  END_IF
IF xStopp THEN xLaeuft := FALSE; END_IF

IF xLaeuft THEN
    iZaehler := iZaehler + 1;
    IF iZaehler * ciZyklus_ms >= iSchrittzeit THEN
        iZaehler := 0;
        iLampe   := (iLampe + 1) MOD 8;
    END_IF
END_IF

FOR i := 0 TO 7 DO
    axLampe[i] := xLaeuft AND (i = iLampe);
END_FOR'''),
  ('p', 'Visualisierung: 8 Lampen mit axLampe[0] bis axLampe[7] verbinden; Potentiometer mit iSchrittzeit (Skala 100 bis 1000); Taster «Start» mit xStart, «Stopp» mit xStopp (tastend). Test mit dem lokalen Runtime-System (CODESYS Control Win): Einloggen, Start, Visualisierung öffnen. Wird das Intervall der MainTask geändert, muss ciZyklus_ms angepasst werden.'),
 ]},
{'num': '7.5', 'titel': 'Praktische Aufgabe: Lauflicht mit den realen Lampen', 'naechster': r'8\s+PROFIdrive',
 'loesung': [
  ('p', 'Vier Lampen der Flex-IO-Box (Kanal 0 bis 3), MainTask auf 100 ms. Die Schrittzeit wird als Anzahl Zyklen eingestellt: Potentiometer 2 bis 20 → 200 ms bis 2 s in Schritten von 100 ms.'),
  ('code', '''(* Globale Variablenliste GVL_IO: Ausgaenge der Flex-IO-Box (4DO) *)
VAR_GLOBAL
    xLampe0 AT %QX0.0 : BOOL;
    xLampe1 AT %QX0.1 : BOOL;
    xLampe2 AT %QX0.2 : BOOL;
    xLampe3 AT %QX0.3 : BOOL;
END_VAR

PROGRAM PLC_PRG                          (* MainTask, Intervall 100 ms *)
VAR
    xStart, xStopp       : BOOL;          (* Taster Visualisierung *)
    xRechts, xLinks      : BOOL;
    xLaeuft              : BOOL;
    xRichtungRechts      : BOOL := TRUE;
    iSchritt100ms        : INT := 5;      (* Potentiometer 2..20 *)
    iZaehler             : INT;
    iPos                 : INT := 0;      (* 0..3 *)
END_VAR

IF xStart  THEN xLaeuft := TRUE;  END_IF
IF xStopp  THEN xLaeuft := FALSE; END_IF
IF xRechts THEN xRichtungRechts := TRUE;  END_IF
IF xLinks  THEN xRichtungRechts := FALSE; END_IF

IF xLaeuft THEN
    iZaehler := iZaehler + 1;
    IF iZaehler >= iSchritt100ms THEN
        iZaehler := 0;
        IF xRichtungRechts THEN
            iPos := (iPos + 1) MOD 4;
        ELSE
            iPos := (iPos + 3) MOD 4;     (* entspricht -1 *)
        END_IF
    END_IF
END_IF

GVL_IO.xLampe0 := xLaeuft AND (iPos = 0);
GVL_IO.xLampe1 := xLaeuft AND (iPos = 1);
GVL_IO.xLampe2 := xLaeuft AND (iPos = 2);
GVL_IO.xLampe3 := xLaeuft AND (iPos = 3);'''),
  ('p', 'Die tatsächlichen Adressen der Ausgänge stehen in der Gerätekonfiguration der IM151-3 (Register «E/A-Abbild»). Visualisierung auf dem Panel-PC: Taster Start, Stopp, Rechtslauf, Linkslauf; Potentiometer mit iSchritt100ms (2 bis 20) und eine Anzeige «Schrittzeit = iSchritt100ms × 100 ms».'),
 ]},
{'num': '8.7', 'titel': 'Praktische Aufgabe: Bedienung des Servocontrollers', 'naechster': r'9\s+CPU-CPU',
 'loesung': [
  ('p', 'Die gesamte Logik steckt im FB «Visu_Update» (wiederverwendbar in 9.4 und 10.4). Steuerwörter aus LH 8.5.1: EIN 16#47F, AUS1 16#47E, AUS2 16#47D, AUS3 16#47B, Quittieren 16#4FE (danach wieder AUS1). Drehzahl: 16384 = 100 %.'),
  ('code', '''FUNCTION_BLOCK Visu_Update
VAR_INPUT
    xEin, xAus1, xAus2, xAus3, xQuitt : BOOL;   (* Taster *)
    rSollProzent : REAL;                       (* Potentiometer -100..100 *)
    wStatus      : WORD;                       (* ZSW1 vom Servo *)
    iIstwert     : INT;                        (* Ist-Drehzahl vom Servo *)
END_VAR
VAR_OUTPUT
    wSteuerwort  : WORD := 16#47E;             (* STW1 an den Servo *)
    iSollwert    : INT;                        (* Soll-Drehzahl an den Servo *)
    axStatus     : ARRAY[0..8] OF BOOL;        (* Lampen Bit 0..8 *)
    rIstProzent  : REAL;                       (* Anzeigeinstrument *)
END_VAR
VAR
    i : INT;
END_VAR

IF xEin   THEN wSteuerwort := 16#47F; END_IF
IF xAus1  THEN wSteuerwort := 16#47E; END_IF
IF xAus2  THEN wSteuerwort := 16#47D; END_IF
IF xAus3  THEN wSteuerwort := 16#47B; END_IF
IF xQuitt THEN wSteuerwort := 16#4FE;          (* Bit 7: Fehler quittieren *)
ELSIF wSteuerwort = 16#4FE THEN
    wSteuerwort := 16#47E;                     (* Taster losgelassen: AUS1 *)
END_IF

iSollwert   := REAL_TO_INT(rSollProzent * 16384.0 / 100.0);
rIstProzent := INT_TO_REAL(iIstwert) * 100.0 / 16384.0;

FOR i := 0 TO 8 DO
    axStatus[i] := ((wStatus AND SHL(WORD#1, i)) <> 0);
END_FOR
axStatus[4] := NOT axStatus[4];   (* Bit 4 invertiert: TRUE = AUS2 aktiv *)
axStatus[5] := NOT axStatus[5];   (* Bit 5 invertiert: TRUE = AUS3 aktiv *)'''),
  ('code', '''PROGRAM PLC_PRG
VAR
    fbVisu : Visu_Update;   (* Taster/Potentiometer der Visu direkt mit fbVisu.xEin ... verbinden *)
END_VAR
(* SC_... = IO-Variablen aus der Geraetekonfiguration (AT-Adressen, LH 8.6) *)
fbVisu(wStatus := SC_Status, iIstwert := SC_Istwert);
SC_Befehl   := fbVisu.wSteuerwort;
SC_Sollwert := fbVisu.iSollwert;'''),
  ('p', 'Ablauf beim Testen: Nach dem Einschalten steht der Servo in der Einschaltsperre (Bit 6). Zuerst AUS1 senden, dann EIN: Bits 0, 1, 2 werden 1, der Motor folgt dem Sollwert. Nach AUS2 oder AUS3 wieder zuerst AUS1, dann EIN. Lampen Bit 4 und 5 zeigen dank Invertierung «AUS2 aktiv» bzw. «AUS3 aktiv».'),
 ]},
{'num': '9.4', 'titel': 'Praktische Aufgabe: Achsmodell vom PC aus ansteuern', 'naechster': r'10\s+Offene TCP',
 'loesung': [
  ('p', 'Zwei Netzwerkvariablenlisten (UDP), je eine pro Richtung, mit verschiedenen Listenkennungen. Bedienprogramm auf dem Notebook, Achsmodell-Programm auf dem Panel-PC.'),
  ('tbl', [['Liste', 'Variablen', 'Sender', 'Empfänger', 'Listenkennung'],
           ['NVL_Befehl', 'wSteuerwort : WORD; iSollwert : INT;', 'Notebook (Bedienprogramm)', 'Panel-PC', '1'],
           ['NVL_Status', 'wStatus : WORD; iIstwert : INT;', 'Panel-PC (Achsmodell)', 'Notebook', '2']]),
  ('code', '''(* Notebook: Bedienprogramm, FB Visu_Update aus 8.7 wiederverwenden *)
fbVisu(wStatus := NVL_Status.wStatus, iIstwert := NVL_Status.iIstwert);
NVL_Befehl.wSteuerwort := fbVisu.wSteuerwort;
NVL_Befehl.iSollwert   := fbVisu.iSollwert;

(* Panel-PC: Achsmodell-Programm, nur weiterreichen *)
SC_Befehl          := NVL_Befehl.wSteuerwort;
SC_Sollwert        := NVL_Befehl.iSollwert;
NVL_Status.wStatus  := SC_Status;
NVL_Status.iIstwert := SC_Istwert;'''),
  ('li', ['Sender: Objekt «Netzwerkvariablenliste (Sender)», Netzwerktyp UDP, Übertragung zyklisch (z. B. 100 ms) und bei Änderung, Prüfsumme aktivieren.',
          'Empfänger: «Netzwerkvariablenliste (Empfänger)» bzw. Datenquellenverwalter, Sender-Liste auswählen; die Variablen erscheinen als lokale Kopien.',
          'Auf beiden Geräten im Laufzeitsystem «Anonymes Einloggen erlauben»; Notebook 192.168.1.220, Panel-PC 192.168.1.10 bis 60 im gleichen Netz.',
          'Test: Am Notebook EIN drücken → Servo läuft, Ist-Drehzahl und Statuslampen erscheinen am Notebook.']),
 ]},
{'num': '10.4', 'titel': 'Praktische Aufgabe: Abgesetztes Bedienpanel', 'naechster': r'11\s+Leitsysteme',
 'loesung': [
  ('p', 'Der vollständige Lösungscode ist im Nachschlagewerk als Quelle «Code openTCPcom (L42)» enthalten. Der Panel-PC ist Client (aktiv), Panel.jar auf dem Notebook ist Server (passiv) auf Port 35460. Telegramme: Anfrage = [Statuswort, Ist-Drehzahl], Antwort = [Steuerwort, Soll-Drehzahl], je 2 WORD.'),
  ('tbl', [['Schritt', 'Zustand', 'Was passiert', 'Weiter, wenn'],
           ['0', 'Warten', 'IP-Adresse setzen, TCP_Client.xEnable := TRUE bei «Verbinden»', 'cmdComOn'],
           ['5', 'Verbinden', 'TCP_Client baut die Verbindung auf', 'hConnection gültig → 10; xError → 99'],
           ['10', 'Warten auf Start', 'Verbindung steht', 'cmdStart'],
           ['14', 'Werte bereitstellen', 'aSendRecord[1] := Status, [2] := Istwert', 'sofort'],
           ['15', 'Senden', 'TCP_Write mit pData := ADR(aSendRecord), szSize := SIZEOF(aSendRecord)', 'xDone → 17; xError → 99'],
           ['17', 'Zwischenschritt', 'xExecute := FALSE', 'sofort → 20'],
           ['20', 'Empfangen', 'TCP_Read bis szCount = SIZEOF(aReceiveRecord); Steuerwort, Sollwert übernehmen', 'alle Bytes → 22; Timeout/Fehler → 99'],
           ['22', 'Zwischenschritt', 'neuer Zyklus', '→ 14'],
           ['25', 'Reset', 'TCP_Client.xEnable := FALSE (Verbindung schliessen)', '→ 0'],
           ['99', 'Fehler', 'Fehlernummer anzeigen, Verbindung schliessen', 'cmdReset → 25']]),
  ('li', ['TCP_Client in jedem Zyklus aufrufen, damit ein Verbindungsunterbruch erkannt wird.',
          'TCP_Write und TCP_Read sind asynchron: über mehrere Zyklen mit gleichen Parametern aufrufen (nicht in einer Schleife), bis xDone bzw. xReady.',
          'Vorgehen in Schritten wie im Lehrheft: 1. Verbindung auf-/abbauen (Lampe «Verbunden» in Panel.jar), 2. Senden mit Testwerten, 3. Empfangen, 4. Fehlerbehandlung, 5. echte Servo-Daten.']),
 ]},
{'num': '12.4', 'titel': 'Praktische Aufgabe: OPC-Server einrichten und austesten', 'naechster': r'13\s+MQTT',
 'loesung': [
  ('p', 'Die Aufgabe ist eine Schritt-für-Schritt-Anleitung; hier die Kontrollpunkte und das erwartete Ergebnis.'),
  ('li', ['Symbolkonfiguration: «OPC-UA-Funktionalität unterstützen» aktiv; unter PLC_PRG die Variablen für Sollwert, Istwert, Status und Steuerwort anhaken. Für Schreiben aus UaExpert das Zugriffsrecht auf «Lesen/Schreiben» stellen.',
          'Nach dem Übersetzen und Laden läuft der OPC-UA-Server im Laufzeitsystem des Panel-PCs: Endpunkt opc.tcp://<IP Panel-PC>:4840.',
          'UaExpert: Server hinzufügen (Custom Discovery, opc.tcp://192.168.1.x:4840), Security «None», Connect. Im Address Space: Objects → DeviceSet → <Panel-PC> → Resources → Application → Programs → PLC_PRG.',
          'Variablen per Drag-and-drop in die «Data Access View» ziehen: Wert, Datentyp, Zeitstempel und Status «Good» sind sichtbar.',
          'Sollwert am Panel verstellen → der Wert ändert sich in UaExpert fast sofort (Subscription). Wert in UaExpert ändern → der Motor reagiert (nur mit Schreibrecht).',
          'Typische Fehler: falsche IP-Adresse, Firewall am Notebook, Symbolkonfiguration nicht geladen (Applikation neu laden).']),
 ]},
{'num': '13.2', 'titel': 'Praktische Aufgabe: MQTT-Kommunikation austesten', 'naechster': r'14\s+Web',
 'loesung': [
  ('p', 'Die Aufgabe ist eine Schritt-für-Schritt-Anleitung; hier die Kontrollpunkte und das erwartete Ergebnis.'),
  ('li', ['Broker: Mosquitto auf dem Raspberry Pi, 192.168.0.2, Port 1883. Notebook (Client) z. B. 192.168.0.10 im gleichen Netz.',
          'Vorarbeiten: MQTT-Bibliothek installieren und einbinden; dynamische Speicherallokation aktivieren (z. B. 50 000 Byte), sonst startet der Client nicht.',
          'Hauptprogramm: ClientFB mit URL des Brokers (IP und Port 1883), danach die FBs «Publish» und «Subscribe» zyklisch aufrufen.',
          'Ablauf nach start := TRUE: einmal «HalloWelt» unter test/GrussVonCodesys senden, danach zyklisch eine hochzählende Nummer unter dem Lebenszeichen-Topic (HB).',
          'Erwartet: Im FB «Subscribe» ändert sich receiver.MQTTReceived laufend → das abonnierte Lebenszeichen kommt zurück, die Benachrichtigung über den Broker funktioniert.',
          'MQTT-Explorer (192.168.0.2:1883, CONNECT): Der Topic-Baum zeigt test/GrussVonCodesys mit «HalloWelt» und das Lebenszeichen-Topic mit laufend steigender Nummer.',
          'Mit stopp := TRUE endet das zyklische Senden; die Zahl im MQTT-Explorer bleibt stehen.']),
 ]},
{'num': '14.3', 'titel': 'Praktische Aufgabe: VPN-Tunnel – 14.3.3 Verbindung zu den Geräten', 'naechster': r'14\.4\s+Einf',
 'loesung': [
  ('li', ['1. In der Eingabeaufforderung: ping 192.168.0.4 → «Antwort von 192.168.0.4: Bytes=32 Zeit=… TTL=…». Die Zeiten sind höher als im lokalen Netz, weil alles durch den Tunnel über das Internet läuft. Ohne aktiven Tunnel: Zeitüberschreitung.',
          '2. Diagnoseseite der B&R-SPS im Browser: http://192.168.0.4/sdm/sdm.html (System Diagnostics Manager).',
          '3. Web-Visualisierung des RPi-Anlagesimulators: http://192.168.0.2:8080/webvisu.htm; Statusseite: http://192.168.0.2:8888/status.htm.',
          'Kontrolle vorher: Auf ipleak.net erscheint mit aktivem Tunnel die öffentliche Adresse der Anlage (nicht mehr die eigene) – der Verkehr läuft durch den Tunnel.']),
 ]},
{'num': '14.5', 'titel': 'Praktische Aufgabe: Web-Server im Panel-PC aktivieren', 'naechster': r'15\s+Praktikumsmaterial',
 'loesung': [
  ('li', ['Unter dem Visualization Manager das Objekt «Web-Visualisierung» hinzufügen; als Startvisualisierung das Bedienbild eintragen.',
          'Projekt übersetzen, auf den Panel-PC laden, starten.',
          'Im Browser des Entwicklungs-Notebooks: http://<IP Panel-PC>:8080/webvisu.htm, z. B. http://192.168.1.10:8080/webvisu.htm für Achsmodell 1.',
          'Ergebnis: Die gleiche Bedienoberfläche wie am Panel-PC erscheint im Browser; Taster und Potentiometer bedienen das Achsmodell.',
          'Erscheint nichts: IP-Adresse und Port 8080 prüfen, ob das Programm läuft, und ob die Web-Visualisierung mitgeladen wurde.']),
 ]},
]
