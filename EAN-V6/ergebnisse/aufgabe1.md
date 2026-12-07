# Aufgabe 1: Spannungsregelung im Mittelspannungsnetz

Netz aus EAN-V5, Aufgabe 1 (Netzdaten siehe Bericht EAN-V5). Spannung am externen Netz 1.0 p.u.

## 1.1 Strahlennetz

Beide Trennstellen am Ende der Stränge sind geöffnet (`net.switch.closed = False`), das Netz wird als Strahlennetz betrieben.

## 1.2 Stufenschalter im Transformator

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

## 1.3 Knotenspannungen mit Spannungsregelung

Ausgangsnetz (Lasten und Generatoren wie in V5), ohne Regelung (Stufe 0) und mit Stufenschalter:

| Fall | Stufe | U SS [p.u.] | U S1 K4 [p.u.] | U S2 K4 [p.u.] | U S3 K4 [p.u.] | U S4 K4 [p.u.] | U min [p.u.] | U max [p.u.] | ±5 % |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- | :--- | :--- |
| ohne Regelung (wie V5) | 0 | 0.9233 | 0.9131 | 0.9089 | 0.8924 | 0.8995 | 0.8734 (S3 K3) | 0.9233 (Sammelschiene 20 kV) | **nein** |
| mit Stufenschalter | -4 | 1.0047 | 0.9957 | 0.9916 | 0.9771 | 0.9829 | 0.9597 (S3 K3) | 1.0047 (Sammelschiene 20 kV) | ja |

### Alle Knoten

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

## 1.4 Veränderte Lasten und Erzeugung

Lasten (P und Q, cos φ bleibt gleich) und Wirkleistung der Generatoren in % des Ausgangsnetzes nach Tabelle 1. Die Fälle werden nacheinander gerechnet, die Stufe bleibt dabei wie im Betrieb vom vorherigen Fall stehen.

### (a) Knotenspannungen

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

![Spannungsbereich je Fall ohne und mit Stufenschalter](aufgabe1_spannungsband.png)

### (b) Funktioniert die Regelung wie erwartet?

**Antwort:** Ja. Die Sammelschiene liegt in allen Fällen im Regelband (0,9987 … 1,0097 p.u.). Bei voller Last ohne Einspeisung schaltet der Regler auf Stufe −5, bei 60 % Last zurück auf −3; mit Einspeisung bleibt er auf −4. Ohne Regelung schwankt die Sammelschiene dagegen zwischen 0,895 und 0,952 p.u.

Der Regler hält aber nur die Sammelschiene innerhalb von ±1 %. Was in den Strängen passiert, sieht er nicht: Bei Last 100 %, Gen 60 % bleibt die Stufe auf −4, weil die Sammelschiene mit 0,9987 p.u. noch im Band liegt, obwohl S3 K3 auf 0,9431 p.u. absinkt.

### (c) Abweichung höchstens 5 % an allen Knoten?

**Antwort:** Nicht in allen Fällen. Bei **Last 100 %, Gen 0 %** sinkt S3 K3 auf 0,9343 p.u. (S1 K4 0,9506 p.u.) und bei **Last 100 %, Gen 60 %** auf 0,9431 p.u. Die übrigen vier Fälle bleiben im Band, das Maximum liegt bei 1,0097 p.u. Ohne Regelung hält kein einziger Fall die ±5 % ein. Kritisch ist immer der lange Freileitungsstrang S3: Der Spannungsabfall im Strang selbst (bis rund 7 %) bleibt durch den Stufenschalter unverändert.

### (d) Nachteile der Regelung mit dem Stufenschalter

**Antwort:**

- Der Stufenschalter verschiebt die Spannung aller Stränge gleichmäßig. Er kann Stränge mit großem Spannungsabfall (S3) und Stränge mit Spannungsanhebung durch Einspeisung (S1 bei 120 % Erzeugung: Ende mit 1,0067 p.u. so hoch wie die Sammelschiene) nicht unterschiedlich behandeln, er findet nur einen Kompromiss.
- Geregelt wird nur der Sammelschienenknoten; der Spannungsabfall in den Strängen bleibt, und mit Regelband und Stufen von rund 2 % schwankt die Sammelschiene zusätzlich um ±1 %.
- Die Spannung ändert sich nur in Stufen und mit Verzögerung (Sekunden bis Minuten, um nicht bei jeder kurzen Schwankung zu schalten).
- Der Stufenbereich ist begrenzt: Im Ausgangsnetz steht er schon auf −4 von −9.
- Jede Schaltung belastet den Schalter mechanisch (Verschleiß, Wartung).
- Leitungsauslastung, Verluste und Blindleistungsbedarf ändern sich nicht.
