# Aufgabe 2: Spannungsregelung durch Erzeugungsanlagen

Netz aus Aufgabe 1 im Ausgangszustand (Strahlennetz, Lasten und Generatoren 100 %). Der Stufenschalter bleibt fest auf Stufe **−4**, die der Regler dort eingestellt hat; der Regler ist ausgeschaltet. So verändern in dieser Aufgabe nur die Generatoren die Spannungen.

Vorzeichen (Erzeugerzählpfeilsystem der Static Generators): **ind** = der Generator nimmt Blindleistung auf (Q < 0, untererregt), **cap** = der Generator gibt Blindleistung ab (Q > 0, übererregt). Q = ±P · tan(arccos φ).

## 2.1 Blindleistung der Generatoren

Alle vier Generatoren bekommen nacheinander den cos φ aus Tabelle 2, die Wirkleistung bleibt gleich.

### (a) Knotenspannungen

Sammelschiene und Generatorknoten:

| Knoten | 1,0 [p.u.] | 0,90 ind [p.u.] | 0,95 ind [p.u.] | 0,95 cap [p.u.] | 0,90 cap [p.u.] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sammelschiene 20 kV | 1.0047 | 0.9516 | 0.9698 | 1.0360 | 1.0499 |
| S1 K4 | 0.9957 | 0.9277 | 0.9511 | 1.0358 | 1.0535 |
| S2 K1 | 0.9989 | 0.9425 | 0.9618 | 1.0323 | 1.0471 |
| S3 K4 | 0.9771 | 0.8787 | 0.9127 | 1.0340 | 1.0590 |
| S4 K1 | 0.9927 | 0.9300 | 0.9514 | 1.0298 | 1.0463 |

Prozentuale Spannungsänderung, jeweils bezogen auf den Referenzfall **cos φ = 1,0**: ΔU = (U − U_ref) / U_ref · 100 % mit U_ref = Spannung desselben Knotens bei cos φ = 1,0:

| Knoten | ΔU 0,90 ind [%] | ΔU 0,95 ind [%] | ΔU 0,95 cap [%] | ΔU 0,90 cap [%] |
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

### (b) Spannung entlang der Stränge

![Spannung entlang der Stränge für alle cos φ](aufgabe2_profile.png)

Die Form der Profile bleibt erhalten, die Kurven verschieben sich mit dem cos φ nach oben oder unten. Am weitesten auseinander laufen die Freileitungsstränge, allen voran S3. Bei kapazitivem Betrieb wird das Strangende von S1 und S3, wo G1 und G3 einspeisen, zum höchsten Punkt des Strangs.

### (c) Kabel und Freileitung im Vergleich

Spannungsänderung, die im Strang selbst entsteht (Änderung am Generatorknoten minus Änderung an der Sammelschiene, in Prozentpunkten von 20 kV; Referenzfall cos φ = 1,0):

| Knoten | Art | Entfernung [km] | 0,90 ind [%] | 0,95 ind [%] | 0,95 cap [%] | 0,90 cap [%] |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| S1 K4 | Kabel | 15 | −1.50 | −0.98 | 0.87 | 1.25 |
| S2 K1 | Kabel | 4 | −0.34 | −0.23 | 0.21 | 0.30 |
| S3 K4 | Freileitung | 15 | −4.54 | −2.95 | 2.56 | 3.67 |
| S4 K1 | Freileitung | 4 | −0.96 | −0.64 | 0.58 | 0.84 |

**Antwort:** Im Strang selbst ändert sich die Spannung auf der Freileitung rund dreimal so stark wie auf dem Kabel: am Strangende (15 km) bei 0,90 ind um −4,5 % (S3) gegenüber −1,5 % (S1), am ersten Knoten (4 km) um −0,96 % (S4) gegenüber −0,34 % (S2).

Erklärung: Der Spannungsabfall längs einer Leitung ist näherungsweise ΔU ≈ (R · P + X · Q) / U. Eine Änderung der Blindleistung wirkt also über den Längsblindwiderstand X. Die Freileitung hat X' = 0,337 Ω/km, das Kabel nur 0,116 Ω/km (Faktor 2,9; X/R 1,74 gegenüber 0,56). Für 15 km und 2,91 Mvar ergibt die Abschätzung X · Q / U² ≈ 3,7 % auf der Freileitung und 1,3 % auf dem Kabel. Zusätzlich wirkt die Blindleistung umso stärker, je weiter der Generator von der Sammelschiene entfernt ist. Spannungshaltung über Blindleistung ist daher in Freileitungsnetzen deutlich wirksamer als in Kabelnetzen, wo der Spannungsabfall vor allem von der Wirkleistung über R abhängt.

## 2.2 Automatische Spannungsregelung von G1 und G3

G1 und G3 regeln die Spannung an ihrem eigenen Knoten auf **1,00 p.u.**; in pandapower ist das ein Generator `gen` (PV-Knoten) statt eines Static Generators: Er hält P und die Spannung fest, die Blindleistung ergibt sich aus dem Lastfluss. Sie ist auf cos φ = 0,90 ind bis 0,90 cap begrenzt, also ±0,484 · P (G1, G3: ±2,91 Mvar); wird die Grenze erreicht, hält der Generator die Grenze und die Spannung weicht ab (`enforce_q_lims=True`). G2 und G4 bleiben bei cos φ = 1.

```python
pp.create_gen(net, bus=bus_g1, p_mw=6.0, vm_pu=1.0,
              min_q_mvar=-q_max, max_q_mvar=q_max, name="G1")
pp.runpp(net, enforce_q_lims=True)
```

Überprüfung mit Lasten an allen Knoten auf 80 %, 100 % und 120 %, jeweils ohne Regelung (cos φ = 1) und mit Regelung:

| Last | Regelung | U SS [p.u.] | U G1 [p.u.] | Q G1 [Mvar] | U G3 [p.u.] | Q G3 [Mvar] | U min [p.u.] | U max [p.u.] |
| :--- | :--- | ---: | ---: | :--- | ---: | ---: | :--- | :--- |
| 80 % | ohne | 1.0231 | 1.0254 | 0.00 | 1.0102 | 0.00 | 0.9933 (S3 K3) | 1.0254 (S1 K4) |
| 80 % | mit | 1.0111 | 1.0003 | −2.91 (Grenze) | 1.0000 | 0.16 | 0.9821 (S3 K3) | 1.0111 (SS) |
| 100 % | ohne | 1.0047 | 0.9957 | 0.00 | 0.9771 | 0.00 | 0.9597 (S3 K3) | 1.0047 (SS) |
| 100 % | mit | 1.0099 | 1.0000 | −0.23 | 1.0000 | 1.36 | 0.9752 (S3 K2) | 1.0099 (SS) |
| 120 % | ohne | 0.9826 | 0.9617 | 0.00 | 0.9390 | 0.00 | 0.9210 (S3 K3) | 0.9826 (SS) |
| 120 % | mit | 1.0080 | 1.0000 | 2.80 | 1.0000 | 2.64 | 0.9673 (S3 K2) | 1.0080 (SS) |

![Spannung entlang der Stränge ohne und mit Regelung](aufgabe2_regelung.png)

**Antwort:** Die Regelung funktioniert. Bei 100 % und 120 % Last halten G1 und G3 ihre Knoten genau auf 1,0000 p.u., die Blindleistung passt sich der Last an: G3 von 0,16 über 1,36 auf 2,64 Mvar, G1 von −2,91 über −0,23 auf 2,80 Mvar. Bei 80 % Last erreicht G1 die induktive Grenze (−2,91 Mvar, cos φ = 0,90), die Spannung liegt dann mit 1,0003 p.u. knapp über dem Sollwert.

Ohne Regelung schwankt U an G3 zwischen 1,0102 und 0,9390 p.u., mit Regelung bleibt sie konstant. Das Minimum im Netz steigt bei 120 % Last von 0,9210 auf 0,9673 p.u.; mit Regelung liegen in allen drei Fällen alle Knoten im Band ±5 % (0,9673–1,0111 p.u.).

Grenzen: Geregelt wird nur der eigene Knoten; Knoten zwischen Sammelschiene und Generator (S3 K2, S3 K3) bleiben darunter. Bei 120 % Last ist G1 mit 2,80 von 2,91 Mvar fast an der Grenze, viel Reserve bleibt nicht. Die zusätzliche Blindleistung erhöht die Ströme und damit die Verluste, und weil die Stufe fest ist, verschiebt sie auch die Sammelschiene (1,0080–1,0111 p.u.).
