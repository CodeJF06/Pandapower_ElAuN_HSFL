# Labor EAN-V6: Spannungsregelung in Mittelspannungsnetzen

Labor Elektrische Anlagen und Netze 1, WS 2026/27

| | |
| :--- | :--- |
| Name | Julian Fehre |
| Datum | 26.11.2026 |
| Code | [github.com/CodeJF06/Pandapower_ElAuN_HSFL](https://github.com/CodeJF06/Pandapower_ElAuN_HSFL/tree/main/EAN-V6) |

Alle Ergebnisse wurden mit pandapower berechnet und von den Python-Skripten
automatisch erzeugt. Das Netz ist das Mittelspannungsnetz aus EAN-V5 im Betrieb
als Strahlennetz.

| Datei | Inhalt |
| :--- | :--- |
| `EAN-V6/aufgabe1_grundgeruest.py`, `aufgabe2_grundgeruest.py` | Aufgaben 1 und 2, einfache Fassung |
| `EAN-V6/netz.py` | Stufenschalter, Regelband, Fälle aus Tabelle 1 und 2, gemeinsamer Code für V6 |
| `EAN-V5/netz.py` | Netzdaten des Mittelspannungsnetzes (aus EAN-V5) |
| `EAN-V6/aufgabe1.py`, `aufgabe2.py` | Auswertung je Aufgabe mit Antworten |
| `EAN-V6/abgabe.py` | rechnet alle Aufgaben und erzeugt diese Datei |
| `EAN-V6/ergebnisse/` | Ergebnisse je Aufgabe und Bilder |

## Inhalt

- [Aufgabe 1: Spannungsregelung im Mittelspannungsnetz](#aufgabe-1-spannungsregelung-im-mittelspannungsnetz)
- [Aufgabe 2: Spannungsregelung durch Erzeugungsanlagen](#aufgabe-2-spannungsregelung-durch-erzeugungsanlagen)

---

## Aufgabe 1: Spannungsregelung im Mittelspannungsnetz

Netz aus EAN-V5, Aufgabe 1 (Netzdaten siehe Bericht EAN-V5). Spannung am externen Netz 1.0 p.u.

### 1.1 Strahlennetz

Beide Trennstellen am Ende der Stränge sind geöffnet (`net.switch.closed = False`), das Netz wird als Strahlennetz betrieben.

### 1.2 Stufenschalter im Transformator

Der Transformator bekommt einen Laststufenschalter mit 19 Stufen und 1,7 % je Stufe auf der Oberspannungsseite. Ein `DiscreteTapControl` regelt die Spannung der 20-kV-Sammelschiene: Liegt sie außerhalb des Regelbands, schaltet er eine Stufe weiter und rechnet erneut, bis sie im Band liegt. Der Lastfluss läuft dafür mit `pp.runpp(net, run_control=True)`.

| Typ | S_r [MVA] | u_k [%] | Stufen | Stufe [%] | Stufenseite | Regelknoten | Regelband [p.u.] |
| :--- | ---: | ---: | :--- | ---: | :--- | :--- | :--- |
| 40 MVA 110/20 kV | 40 | 16.20 | -9 … +9 (19) | 1.7 | OS (110 kV) | Sammelschiene 20 kV | 0.99 … 1.01 |

```python
from pandapower.control import DiscreteTapControl
net.trafo["tap_min"], net.trafo["tap_max"] = -9, 9
net.trafo["tap_step_percent"] = 1.7
DiscreteTapControl(net, element_index=0, vm_lower_pu=0.99, vm_upper_pu=1.01, side="lv")
pp.runpp(net, run_control=True)
```

Spannung der Sammelschiene je Stufe im Ausgangsnetz (ohne Regler gerechnet, Regelband 0.99 … 1.01 p.u.). Negative Stufen verkleinern die Übersetzung und heben die Unterspannung an:

| Stufe | Übersetzung [kV/kV] | U SS [p.u.] | im Regelband | ΔU zur nächsten Stufe [%] |
| ---: | :--- | ---: | :--- | ---: |
| -9 | 93.17 / 20 | 1.1218 |  | −2.50 |
| -8 | 95.04 / 20 | 1.0968 |  | −2.42 |
| -7 | 96.91 / 20 | 1.0726 |  | −2.34 |
| -6 | 98.78 / 20 | 1.0492 |  | −2.26 |
| -5 | 100.65 / 20 | 1.0266 |  | −2.19 |
| -4 | 102.52 / 20 | 1.0047 | ja | −2.12 |
| -3 | 104.39 / 20 | 0.9834 |  | −2.06 |
| -2 | 106.26 / 20 | 0.9628 |  | −2.00 |
| -1 | 108.13 / 20 | 0.9428 |  | −1.95 |
| 0 | 110.00 / 20 | 0.9233 |  | −1.90 |
| +1 | 111.87 / 20 | 0.9043 |  | −1.85 |
| +2 | 113.74 / 20 | 0.8858 |  | −1.80 |
| +3 | 115.61 / 20 | 0.8678 |  | −1.76 |
| +4 | 117.48 / 20 | 0.8502 |  | −1.72 |
| +5 | 119.35 / 20 | 0.8330 |  | −1.69 |
| +6 | 121.22 / 20 | 0.8161 |  | −1.65 |
| +7 | 123.09 / 20 | 0.7995 |  | −1.63 |
| +8 | 124.96 / 20 | 0.7833 |  | −1.60 |
| +9 | 126.83 / 20 | 0.7673 |  | – |

Eine Stufe ändert die Sammelschienenspannung um 1,6 bis 2,5 %, also mehr als die 1,7 % Spannungsänderung der Wicklung: Die Stufe liegt auf der Oberspannungsseite, die Unterspannung ist ungefähr proportional zu 1 / (1 + n · 1,7 %) und ändert sich bei negativen Stufen daher stärker. Das Regelband 0,99 … 1,01 p.u. (2 %) ist damit nur knapp breiter als eine Stufe im genutzten Bereich (−3 … −5: 2,1 bis 2,2 %). In allen Fällen dieses Versuchs findet der Regler eine Stufe im Band; bei einem schmaleren Band könnte er zwischen zwei Stufen hin- und herschalten.

### 1.3 Knotenspannungen mit Spannungsregelung

Ausgangsnetz (Lasten und Generatoren wie in V5), ohne Regelung (Stufe 0) und mit Stufenschalter:

| Fall | Stufe | U SS [p.u.] | U S1 K4 [p.u.] | U S2 K4 [p.u.] | U S3 K4 [p.u.] | U S4 K4 [p.u.] | U min [p.u.] | U max [p.u.] | ±5 % |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- | :--- | :--- |
| ohne Regelung (wie V5) | 0 | 0.9233 | 0.9131 | 0.9089 | 0.8924 | 0.8995 | 0.8734 (S3 K3) | 0.9233 (Sammelschiene 20 kV) | **nein** |
| mit Stufenschalter | -4 | 1.0047 | 0.9957 | 0.9916 | 0.9771 | 0.9829 | 0.9597 (S3 K3) | 1.0047 (Sammelschiene 20 kV) | ja |

#### Alle Knoten

| Knoten | U ohne Regelung [p.u.] | U mit Stufenschalter [p.u.] | Differenz [p.u.] |
| :--- | ---: | ---: | ---: |
| Sammelschiene 20 kV | 0.9233 | 1.0047 | 0.0814 |
| S1 K1 | 0.9004 | 0.9839 | 0.0834 |
| S1 K2 | 0.8922 | 0.9764 | 0.0842 |
| S1 K3 | 0.8927 | 0.9770 | 0.0843 |
| S1 K4 | 0.9131 | 0.9957 | 0.0826 |
| S2 K1 | 0.9170 | 0.9989 | 0.0820 |
| S2 K2 | 0.9125 | 0.9949 | 0.0823 |
| S2 K3 | 0.9089 | 0.9915 | 0.0827 |
| S2 K4 | 0.9089 | 0.9916 | 0.0827 |
| S3 K1 | 0.8907 | 0.9751 | 0.0844 |
| S3 K2 | 0.8780 | 0.9637 | 0.0857 |
| S3 K3 | 0.8734 | 0.9597 | 0.0863 |
| S3 K4 | 0.8924 | 0.9771 | 0.0847 |
| S4 K1 | 0.9101 | 0.9927 | 0.0825 |
| S4 K2 | 0.9042 | 0.9872 | 0.0830 |
| S4 K3 | 0.8995 | 0.9829 | 0.0834 |
| S4 K4 | 0.8995 | 0.9829 | 0.0834 |

**Antwort:** Ohne Regelung fallen schon über dem Transformator 7,7 % ab (Sammelschiene 0,9233 p.u., wie in V5). Der Regler schaltet auf Stufe **−4** und hebt die Sammelschiene auf **1,0047 p.u.**. Alle Knotenspannungen steigen dadurch um 0,082 bis 0,086 p.u., die Form des Spannungsprofils in den Strängen bleibt gleich. Die Strangenden liegen jetzt bei 0,977 (S3) bis 0,996 p.u. (S1), das Minimum bei **0,9597 p.u. an S3 K3**, das Maximum an der Sammelschiene. Alle Knoten liegen damit im Band ±5 %, ohne Regelung lagen mehrere unter 0,9 p.u.

### 1.4 Veränderte Lasten und Erzeugung

Lasten (P und Q, cos φ bleibt gleich) und Wirkleistung der Generatoren in % des Ausgangsnetzes nach Tabelle 1. Die Fälle werden nacheinander gerechnet, die Stufe bleibt dabei wie im Betrieb vom vorherigen Fall stehen.

#### (a) Knotenspannungen

Mit Stufenschalter:

| Fall | Stufe | U SS [p.u.] | U S1 K4 [p.u.] | U S2 K4 [p.u.] | U S3 K4 [p.u.] | U S4 K4 [p.u.] | U min [p.u.] | U max [p.u.] | ±5 % |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- | :--- | :--- |
| Last 100 %, Gen 0 % | -5 | 1.0071 | 0.9506 | 0.9835 | 0.9343 | 0.9751 | 0.9343 (S3 K3) | 1.0071 (Sammelschiene 20 kV) | **nein** |
| Last 80 %, Gen 0 % | -4 | 1.0092 | 0.9648 | 0.9905 | 0.9522 | 0.9839 | 0.9522 (S3 K3) | 1.0092 (Sammelschiene 20 kV) | ja |
| Last 60 %, Gen 0 % | -3 | 1.0097 | 0.9771 | 0.9960 | 0.9678 | 0.9909 | 0.9678 (S3 K3) | 1.0097 (Sammelschiene 20 kV) | ja |
| Last 100 %, Gen 60 % | -4 | 0.9987 | 0.9711 | 0.9813 | 0.9539 | 0.9727 | 0.9431 (S3 K3) | 0.9987 (Sammelschiene 20 kV) | **nein** |
| Last 100 %, Gen 100 % | -4 | 1.0047 | 0.9957 | 0.9916 | 0.9771 | 0.9829 | 0.9597 (S3 K3) | 1.0047 (Sammelschiene 20 kV) | ja |
| Last 100 %, Gen 120 % | -4 | 1.0067 | 1.0067 | 0.9957 | 0.9871 | 0.9869 | 0.9665 (S3 K3) | 1.0067 (S1 K4) | ja |

Zum Vergleich ohne Regelung (Stufe 0):

| Fall | Stufe | U SS [p.u.] | U S1 K4 [p.u.] | U S2 K4 [p.u.] | U S3 K4 [p.u.] | U S4 K4 [p.u.] | U min [p.u.] | U max [p.u.] | ±5 % |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- | :--- | :--- |
| Last 100 %, Gen 0 % | 0 | 0.8951 | 0.8304 | 0.8682 | 0.8110 | 0.8588 | 0.8110 (S3 K3) | 0.8951 (Sammelschiene 20 kV) | **nein** |
| Last 80 %, Gen 0 % | 0 | 0.9268 | 0.8779 | 0.9063 | 0.8638 | 0.8991 | 0.8638 (S3 K3) | 0.9268 (Sammelschiene 20 kV) | **nein** |
| Last 60 %, Gen 0 % | 0 | 0.9517 | 0.9169 | 0.9370 | 0.9069 | 0.9317 | 0.9069 (S3 K3) | 0.9517 (Sammelschiene 20 kV) | **nein** |
| Last 100 %, Gen 60 % | 0 | 0.9155 | 0.8850 | 0.8964 | 0.8658 | 0.8870 | 0.8539 (S3 K3) | 0.9155 (Sammelschiene 20 kV) | **nein** |
| Last 100 %, Gen 100 % | 0 | 0.9233 | 0.9131 | 0.9089 | 0.8924 | 0.8995 | 0.8734 (S3 K3) | 0.9233 (Sammelschiene 20 kV) | **nein** |
| Last 100 %, Gen 120 % | 0 | 0.9258 | 0.9254 | 0.9138 | 0.9034 | 0.9043 | 0.8812 (S3 K3) | 0.9258 (Sammelschiene 20 kV) | **nein** |

![Spannungsbereich je Fall ohne und mit Stufenschalter](../ergebnisse/aufgabe1_spannungsband.png)

#### (b) Funktioniert die Regelung wie erwartet?

**Antwort:** Ja. Die Sammelschiene liegt in allen Fällen im Regelband (0,9987 … 1,0097 p.u.). Bei voller Last ohne Einspeisung schaltet der Regler auf Stufe −5, bei 60 % Last zurück auf −3; mit Einspeisung bleibt er auf −4. Ohne Regelung schwankt die Sammelschiene dagegen zwischen 0,895 und 0,952 p.u.

Der Regler hält aber nur die Sammelschiene innerhalb von ±1 %. Was in den Strängen passiert, sieht er nicht: Bei Last 100 %, Gen 60 % bleibt die Stufe auf −4, weil die Sammelschiene mit 0,9987 p.u. noch im Band liegt, obwohl S3 K3 auf 0,9431 p.u. absinkt.

#### (c) Abweichung höchstens 5 % an allen Knoten?

**Antwort:** Nicht in allen Fällen. Bei **Last 100 %, Gen 0 %** sinkt S3 K3 auf 0,9343 p.u. (S1 K4 0,9506 p.u.) und bei **Last 100 %, Gen 60 %** auf 0,9431 p.u. Die übrigen vier Fälle bleiben im Band, das Maximum liegt bei 1,0097 p.u. Ohne Regelung hält kein einziger Fall die ±5 % ein. Kritisch ist immer der lange Freileitungsstrang S3: Der Spannungsabfall im Strang selbst (bis rund 7 %) bleibt durch den Stufenschalter unverändert.

#### (d) Nachteile der Regelung mit dem Stufenschalter

**Antwort:**

- Der Stufenschalter verschiebt die Spannung aller Stränge gleichmäßig. Er kann Stränge mit großem Spannungsabfall (S3) und Stränge mit Spannungsanhebung durch Einspeisung (S1 bei 120 % Erzeugung: Ende mit 1,0067 p.u. so hoch wie die Sammelschiene) nicht unterschiedlich behandeln, er findet nur einen Kompromiss.
- Geregelt wird nur der Sammelschienenknoten; der Spannungsabfall in den Strängen bleibt, und mit Regelband und Stufen von rund 2 % schwankt die Sammelschiene zusätzlich um ±1 %.
- Die Spannung ändert sich nur in Stufen und mit Verzögerung (Sekunden bis Minuten, um nicht bei jeder kurzen Schwankung zu schalten).
- Der Stufenbereich ist begrenzt: Im Ausgangsnetz steht er schon auf −4 von −9.
- Jede Schaltung belastet den Schalter mechanisch (Verschleiß, Wartung).
- Leitungsauslastung, Verluste und Blindleistungsbedarf ändern sich nicht.

---

## Aufgabe 2: Spannungsregelung durch Erzeugungsanlagen

Netz aus Aufgabe 1 im Ausgangszustand (Strahlennetz, Lasten und Generatoren 100 %). Der Stufenschalter bleibt fest auf Stufe **-4**, die der Regler dort eingestellt hat; der Regler ist ausgeschaltet. So verändern in dieser Aufgabe nur die Generatoren die Spannungen.

Vorzeichen (Erzeugerzählpfeilsystem der Static Generators): **ind** = der Generator nimmt Blindleistung auf (Q < 0, untererregt), **cap** = der Generator gibt Blindleistung ab (Q > 0, übererregt). Q = ±P · tan(arccos φ).

### 2.1 Blindleistung der Generatoren

Alle vier Generatoren bekommen nacheinander den cos φ aus Tabelle 2, die Wirkleistung bleibt gleich.

#### (a) Knotenspannungen

Sammelschiene und Generatorknoten:

| Knoten | 1,0 [p.u.] | 0,90 ind [p.u.] | 0,95 ind [p.u.] | 0,95 cap [p.u.] | 0,90 cap [p.u.] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sammelschiene 20 kV | 1.0047 | 0.9516 | 0.9698 | 1.0360 | 1.0499 |
| S1 K4 | 0.9957 | 0.9277 | 0.9511 | 1.0358 | 1.0535 |
| S2 K1 | 0.9989 | 0.9425 | 0.9618 | 1.0323 | 1.0471 |
| S3 K4 | 0.9771 | 0.8787 | 0.9127 | 1.0340 | 1.0590 |
| S4 K1 | 0.9927 | 0.9300 | 0.9514 | 1.0298 | 1.0463 |

Prozentuale Spannungsänderung gegenüber cos φ = 1,0:

| Knoten | 0,90 ind [%] | 0,95 ind [%] | 0,95 cap [%] | 0,90 cap [%] |
| :--- | ---: | ---: | ---: | ---: |
| Sammelschiene 20 kV | −5.28 | −3.47 | 3.12 | 4.50 |
| S1 K4 | −6.83 | −4.49 | 4.02 | 5.80 |
| S2 K1 | −5.65 | −3.72 | 3.34 | 4.83 |
| S3 K4 | −10.07 | −6.59 | 5.83 | 8.39 |
| S4 K1 | −6.31 | −4.15 | 3.74 | 5.41 |

Blindleistung der Generatoren und des externen Netzes (Generator: Q > 0 = Abgabe; externes Netz: Q > 0 = Bezug):

| Element | 1,0 [Mvar] | 0,90 ind [Mvar] | 0,95 ind [Mvar] | 0,95 cap [Mvar] | 0,90 cap [Mvar] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| G1 | 0.00 | −2.91 | −1.97 | 1.97 | 2.91 |
| G2 | 0.00 | −2.42 | −1.64 | 1.64 | 2.42 |
| G3 | 0.00 | −2.91 | −1.97 | 1.97 | 2.91 |
| G4 | 0.00 | −2.42 | −1.64 | 1.64 | 2.42 |
| Externes Netz | 18.70 | 32.83 | 27.98 | 10.36 | 6.67 |

**Antwort:** Induktive Blindleistung (Aufnahme) senkt alle Spannungen, kapazitive (Abgabe) hebt sie an. Bei cos φ = 0,90 ind sinkt S3 K4 um 10,1 % auf 0,8787 p.u., bei 0,90 cap steigt es um 8,4 % auf 1,0590 p.u.; dann liegen auch S1 K4 (1,0535 p.u.) und die Sammelschiene (1,0499 p.u.) an bzw. über der Grenze von 1,05 p.u. Die Änderung ist ungefähr proportional zur Blindleistung: Bei 0,95 ist Q rund 68 % von Q bei 0,90 und die Spannungsänderung rund 66 %.

Auch die Sammelschiene ändert sich um −5,3 bis +4,5 %, weil die Stufe fest ist: Die Blindleistung aller vier Generatoren (bei 0,90 zusammen 10,7 Mvar) fließt über den Transformator mit u_k = 16,2 %, das sind grob 0,162 · 10,7 / 40 ≈ 4 %. Das externe Netz liefert entsprechend 32,8 Mvar (0,90 ind) statt 18,7 Mvar. Im Betrieb würde der Stufenschalter die Sammelschiene nachregeln.

#### (b) Spannung entlang der Stränge

![Spannung entlang der Stränge für alle cos φ](../ergebnisse/aufgabe2_profile.png)

Die Form der Profile bleibt erhalten, die Kurven verschieben sich mit dem cos φ nach oben oder unten. Am weitesten auseinander laufen die Freileitungsstränge, allen voran S3. Bei kapazitivem Betrieb wird das Strangende von S1 und S3, wo G1 und G3 einspeisen, zum höchsten Punkt des Strangs.

#### (c) Kabel und Freileitung im Vergleich

Spannungsänderung, die im Strang selbst entsteht (Änderung am Generatorknoten minus Änderung an der Sammelschiene, in Prozentpunkten bezogen auf 20 kV, gegenüber cos φ = 1,0):

| Knoten | Art | Entfernung [km] | 0,90 ind [%] | 0,95 ind [%] | 0,95 cap [%] | 0,90 cap [%] |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| S1 K4 | Kabel | 15 | −1.50 | −0.98 | 0.87 | 1.25 |
| S2 K1 | Kabel | 4 | −0.34 | −0.23 | 0.21 | 0.30 |
| S3 K4 | Freileitung | 15 | −4.54 | −2.95 | 2.56 | 3.67 |
| S4 K1 | Freileitung | 4 | −0.96 | −0.64 | 0.58 | 0.84 |

**Antwort:** Im Strang selbst ändert sich die Spannung auf der Freileitung rund dreimal so stark wie auf dem Kabel: am Strangende (15 km) bei 0,90 ind um −4,5 % (S3) gegenüber −1,5 % (S1), am ersten Knoten (4 km) um −0,96 % (S4) gegenüber −0,34 % (S2).

Erklärung: Der Spannungsabfall längs einer Leitung ist näherungsweise ΔU ≈ (R · P + X · Q) / U. Eine Änderung der Blindleistung wirkt also über den Längsblindwiderstand X. Die Freileitung hat X' = 0,337 Ω/km, das Kabel nur 0,116 Ω/km (Faktor 2,9; X/R 1,74 gegenüber 0,56). Für 15 km und 2,91 Mvar ergibt die Abschätzung X · Q / U² ≈ 3,7 % auf der Freileitung und 1,3 % auf dem Kabel. Zusätzlich wirkt die Blindleistung umso stärker, je weiter der Generator von der Sammelschiene entfernt ist. Spannungshaltung über Blindleistung ist daher in Freileitungsnetzen deutlich wirksamer als in Kabelnetzen, wo der Spannungsabfall vor allem von der Wirkleistung über R abhängt.

### 2.2 Automatische Spannungsregelung von G1 und G3

G1 und G3 regeln die Spannung an ihrem eigenen Knoten auf **1,00 p.u.** In pandapower ist das ein Generator `gen` (PV-Knoten) statt eines Static Generators: Er hält P und die Spannung fest, die Blindleistung ergibt sich aus dem Lastfluss. Sie ist auf cos φ = 0,90 ind … 0,90 cap begrenzt, also ±0,484 · P (G1, G3: ±2,91 Mvar); wird die Grenze erreicht, hält der Generator die Grenze und die Spannung weicht ab (`enforce_q_lims=True`). G2 und G4 bleiben bei cos φ = 1.

```python
pp.create_gen(net, bus=bus_g1, p_mw=6.0, vm_pu=1.0, min_q_mvar=-q_max, max_q_mvar=q_max, name="G1")
pp.runpp(net, enforce_q_lims=True)
```

Überprüfung mit Lasten an allen Knoten auf 80 %, 100 % und 120 %, jeweils ohne Regelung (cos φ = 1) und mit Regelung:

| Last | Regelung | U SS [p.u.] | U G1 [p.u.] | Q G1 [Mvar] | U G3 [p.u.] | Q G3 [Mvar] | U min [p.u.] | U max [p.u.] |
| :--- | :--- | ---: | ---: | :--- | ---: | ---: | :--- | :--- |
| 80 % | ohne | 1.0231 | 1.0254 | 0.00 | 1.0102 | 0.00 | 0.9933 (S3 K3) | 1.0254 (S1 K4) |
| 80 % | mit | 1.0111 | 1.0003 | −2.91 (Grenze) | 1.0000 | 0.16 | 0.9821 (S3 K3) | 1.0111 (Sammelschiene 20 kV) |
| 100 % | ohne | 1.0047 | 0.9957 | 0.00 | 0.9771 | 0.00 | 0.9597 (S3 K3) | 1.0047 (Sammelschiene 20 kV) |
| 100 % | mit | 1.0099 | 1.0000 | −0.23 | 1.0000 | 1.36 | 0.9752 (S3 K2) | 1.0099 (Sammelschiene 20 kV) |
| 120 % | ohne | 0.9826 | 0.9617 | 0.00 | 0.9390 | 0.00 | 0.9210 (S3 K3) | 0.9826 (Sammelschiene 20 kV) |
| 120 % | mit | 1.0080 | 1.0000 | 2.80 | 1.0000 | 2.64 | 0.9673 (S3 K2) | 1.0080 (Sammelschiene 20 kV) |

![Spannung entlang der Stränge ohne und mit Regelung](../ergebnisse/aufgabe2_regelung.png)

**Antwort:** Die Regelung funktioniert. Bei 100 % und 120 % Last halten G1 und G3 ihre Knoten genau auf 1,0000 p.u., die Blindleistung passt sich der Last an: G3 von 0,16 über 1,36 auf 2,64 Mvar, G1 von −2,91 über −0,23 auf 2,80 Mvar. Bei 80 % Last erreicht G1 die induktive Grenze (−2,91 Mvar, cos φ = 0,90), die Spannung liegt dann mit 1,0003 p.u. knapp über dem Sollwert.

Ohne Regelung schwankt U an G3 zwischen 1,0102 und 0,9390 p.u., mit Regelung bleibt sie konstant. Das Minimum im Netz steigt bei 120 % Last von 0,9210 auf 0,9673 p.u.; mit Regelung liegen in allen drei Fällen alle Knoten im Band ±5 % (0,9673 … 1,0111 p.u.).

Grenzen: Geregelt wird nur der eigene Knoten; Knoten zwischen Sammelschiene und Generator (S3 K2, S3 K3) bleiben darunter. Bei 120 % Last ist G1 mit 2,80 von 2,91 Mvar fast an der Grenze, viel Reserve bleibt nicht. Die zusätzliche Blindleistung erhöht die Ströme und damit die Verluste, und weil die Stufe fest ist, verschiebt sie auch die Sammelschiene (1,0080 … 1,0111 p.u.).
