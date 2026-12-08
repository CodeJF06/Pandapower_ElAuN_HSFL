# Aufgaben der Versuche EAN-V4 bis EAN-V6

Zusammenfassung der Aufgabenstellungen aus dem Labor *Elektrische Anlagen und Netze 1*
(Nachhaltige Energiesysteme, WS 2026/27), in eigenen Worten. Die Aufgabenblätter selbst
liegen nicht im Repo. Maßgeblich sind die Originalblätter aus Stud.IP.

| Versuch | Termin | Thema | Ordner |
| :--- | :--- | :--- | :--- |
| EAN-V4 | 12.11.2026 | Einführung in die Netzberechnung (Niederspannung) | [EAN-V4](EAN-V4) |
| EAN-V5 | 19.11.2026 | Mittelspannungsnetz in Ringtopologie | [EAN-V5](EAN-V5) |
| EAN-V6 | 26.11.2026 | Spannungsregelung in Mittelspannungsnetzen | [EAN-V6](EAN-V6) |

**Abgabe (für alle Versuche):** Ergebnisse in einer eigenen Datei dokumentieren (z. B.
Markdown oder Text, gern mit Bildschirmfotos). Python-Dateien und Dokumentation als ein
ZIP-Archiv im Stud.IP-Ordner für Laborberichte hochladen.

**Werkzeuge im Labor:** Miniforge Prompt, `conda activate nes_ean1`, dann `spyder`.
Gerechnet wird mit pandapower (Lastfluss über PYPOWER).

---

## EAN-V4: Einführung in die Netzberechnung

**Ziel:** Leistungsflussberechnung aus der Vorlesung mit pandapower an einem einfachen
Niederspannungsnetz anwenden und den Einfluss von Leitungsparametern, Lasten, Erzeugung
und bidirektionalem Leistungsfluss untersuchen.

### Aufgabe 0: Entwicklungsumgebung

Spyder kennenlernen: `print("Hello World!")` ausführen (F5), Variablen formatiert
ausgeben, `if`/`else` mit Einrückung.

### Aufgabe 1: Netzmodell Niederspannungsstrang

| Element | Daten |
| :--- | :--- |
| Knoten | 4 Knoten, 0,4 kV |
| Externes Netz | an Knoten 1, 1,05 p.u. |
| Leitungen | 3 × 150 m, Standardtyp `NAYY 4x120 SE`, als Strang K1–K2–K3–K4 |
| Last | an Knoten 4: P = 40 kW, Q = 15 kvar |

Lastfluss rechnen (bei Fehlern die Diagnosefunktion nutzen). Zu dokumentieren:

1. Einlinienersatzschaltbild
2. Knotenspannungen
3. Auslastung der Leitungen
4. vom externen Netz bereitgestellte Leistung
5. X/R-Verhältnis des Leitungstyps

### Aufgabe 2: Erweiterung des Netzmodells

Netz unter neuem Namen speichern (oder über Funktionen erweitern), damit das Original
erhalten bleibt. Nach jeder Änderung Lastfluss rechnen und Spannungen und Leistungen
dokumentieren.

1. **Last an Knoten 4 variieren:** P und Q getrennt, z. B. halbe und doppelte Leistung.
   Erwartung und Beobachtung beschreiben.
2. **Static Generator an Knoten 4:** Last aus, P = 10, 20, 40, 50 kW bei Q = 0, danach
   wieder 0 kW. Leistung und Spannungen am Speiseknoten und am Generatorknoten.
3. **Nur Blindleistung:** P = 0, Q = 25 und 50 kvar, jeweils induktiv und kapazitiv.
   Leistung und Spannungen wie in 2.
4. **Weitere Lasten an Knoten 2 und 3:** Werte sinnvoll wählen, Generator an Knoten 4 aus.
   Leistungen und Spannungen. Beobachtung zum Spannungsabfall entlang der Leitung?
5. **Zwei Generatoren:** Generator an Knoten 4 wieder ein, zusätzlich Generator an
   Knoten 2, beide P = 30 kW. Verhalten der Knotenspannungen dokumentieren.
6. **Kompensation:** Lässt sich die Spannungserhöhung durch induktive Blindleistungsaufnahme
   der Generatoren ausgleichen? Benötigte Q absolut und im Verhältnis zu P angeben,
   eingestellte Leistungen und Spannungen dokumentieren.

---

## EAN-V5: Mittelspannungsnetz in Ringtopologie

**Ziel:** Ein Mittelspannungsnetz mit Kabel- und Freileitungsring modellieren, grafisch
darstellen und den Betrieb als Strahlen- und Ringnetz vergleichen.

> Hinweis: Titel und Ziele auf dem V5-Blatt sind aus V6 übernommen („Spannungsregelung“).
> Die Aufgaben selbst behandeln das Ringnetz.

### Netzdaten

| Element | Daten |
| :--- | :--- |
| Externes Netz | 110 kV, 1,0 p.u. |
| Transformator | 40 MVA, 110/20 kV (Standardtyp `40 MVA 110/20 kV`) |
| Kabelring (links) | Strang 1 und 2, `NA2XS2Y 1x150 RM/25 12/20 kV` |
| Freileitungsring (rechts) | Strang 3 und 4, `149-AL1/24-ST1A 20.0` |
| Trennstellen | am Ende der Stränge, zwischen Strang 1/2 und Strang 3/4 |

Aufbau der Stränge (Abschnittslängen ab 20-kV-Sammelschiene):

| Strang | Leitung | Abschnitt 1 | Abschnitt 2 | Abschnitt 3 | Abschnitt 4 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Kabel | 3 km → V1 | 2 km → V2 | 4 km → V3 | 6 km → G1 (Ende) |
| 2 | Kabel | 4 km → G2 | 1 km → V4 | 2 km → V5 | 4 km → Ende |
| 3 | Freileitung | 3 km → V6 | 2 km → V7 | 4 km → V8 | 6 km → G3 (Ende) |
| 4 | Freileitung | 4 km → G4 | 1 km → V9 | 2 km → V10 | 4 km → Ende |

Lasten und Generatoren:

| Last | P [MW] | cos φ | | Generator | P [MW] | cos φ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| V1, V6 | 5,2 | 0,95 ind | | G1, G3 | 6,0 | 1,0 |
| V2, V7 | 6,5 | 0,97 ind | | G2, G4 | 5,0 | 1,0 |
| V3, V8 | 4,8 | 0,95 ind | | | | |
| V4, V9 | 3,6 | 0,90 ind | | | | |
| V5, V10 | 2,8 | 0,95 ind | | | | |

### Aufgabe 1: Netz als Strahlennetz (Trennstellen offen)

1. Lastfluss rechnen, Lösung prüfen (ggf. Diagnosefunktion). Maximaler Spannungsabfall
   in % und an welchem Knoten?
2. Wie lässt sich die mit dem externen Netz ausgetauschte Leistung ermitteln?
3. Unterschiede der vier Stränge bei Leitungsauslastung und Knotenspannungen, mit
   Erklärung.
4. Verlustleistung aller Leitungen und des Transformators einzeln und gesamt,
   Blindleistungsaufnahme des Netzes einschließlich Transformator.

### Aufgabe 2: Grafische Darstellung

`pip install pandapower["all"]` in der Spyder-Konsole, Kernel neu starten, dann:

```python
from pandapower.plotting.plotly import simple_plotly
import plotly.io as pio
pio.templates.default = "plotly_white"
simple_plotly(net)
```

### Aufgabe 3: Strahlennetz und Ringnetz im Vergleich

1. Netz aus Aufgabe 1 rechnen, Spannungen aller Knoten und Verlustleistung dokumentieren.
2. Trennstellen schließen (Ringnetz) und erneut rechnen.
3. Änderung von Knotenspannungen und Verlustleistung. Mindestens Sammelschiene und
   Strangenden dokumentieren. Worauf sind die Änderungen zurückzuführen?

---

## EAN-V6: Spannungsregelung in Mittelspannungsnetzen

**Ziel:** Das Netz aus V5 um eine Spannungsregelung erweitern: Laststufenschalter am
Transformator sowie Blindleistung und automatische Spannungsregelung der Generatoren.

### Aufgabe 1: Spannungsregelung mit dem Stufenschalter

1. Trennstellen öffnen, Betrieb als **Strahlennetz**.
2. Transformator so ändern, dass er die 20-kV-Sammelschiene regelt: Laststufenschalter
   mit **19 Stufen** und **1,7 % je Stufe**.
3. Lastfluss rechnen. Mindestens dokumentieren: Spannung an der Sammelschiene, an den
   letzten Knoten der Stränge sowie minimale und maximale Knotenspannung.
4. Lasten und Erzeugung nach Tabelle 1 variieren:

   | Lasten [%] | Generatoren [%] |
   | :--- | :--- |
   | 100 | 0 |
   | 80 | 0 |
   | 60 | 0 |
   | 100 | 60 |
   | 100 | 100 |
   | 100 | 120 |

   a. Knotenspannungen wie in 3. als Tabelle.
   b. Funktioniert die Regelung wie erwartet?
   c. Weicht die Spannung an allen Knoten höchstens 5 % von der Nennspannung ab?
   d. Nachteile der Regelung mit dem Stufenschalter im Trafo?

### Aufgabe 2: Spannungsregelung durch Erzeugungsanlagen

1. cos φ aller Generatoren nach Tabelle 2 variieren: **1,0 · 0,90 ind · 0,95 ind ·
   0,95 cap · 0,90 cap**.

   a. Spannungen an der Sammelschiene und an den Generatorknoten als Tabelle, dazu die
      prozentuale Spannungsänderung zwischen den Fällen.
   b. Spannung an allen Knoten entlang der Stränge darstellen, eine Kurve je Strang.
   c. Unterschiede der Spannungsänderung zwischen Kabel- und Freileitungssträngen. Wie
      lassen sie sich erklären?

2. G1 und G3 um eine **automatische Spannungsregelung am eigenen Knoten** über
   Blindleistung erweitern. Funktion prüfen, indem die Lasten an allen Knoten auf
   **80 %** und **120 %** gesetzt werden.
