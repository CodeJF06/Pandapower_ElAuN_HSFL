# Labor Elektrische Anlagen und Netze 1: Netzberechnung mit pandapower

Netzberechnungen mit [pandapower](https://www.pandapower.org/) für das Labor
*Elektrische Anlagen und Netze 1* (WS 2026/27). Jeder Versuch hat einen eigenen
Ordner; die Ergebnisse werden automatisch als Markdown-Bericht erzeugt. Die
Aufgabenstellungen der Versuche sind in [AUFGABEN.md](AUFGABEN.md) zusammengefasst.

| Versuch | Thema | Bericht |
| :--- | :--- | :--- |
| [EAN-V4](EAN-V4) | Einführung in die Netzberechnung: Niederspannungsstrang mit Lasten und Generatoren | [Markdown](EAN-V4/abgabe/Abgabe_EAN-V4.md) · [PDF](EAN-V4/abgabe/Abgabe_EAN-V4.pdf) |
| [EAN-V5](EAN-V5) | Mittelspannungsnetz in Ringtopologie: Strahlen- und Ringnetz | [Markdown](EAN-V5/abgabe/Abgabe_EAN-V5.md) · [PDF](EAN-V5/abgabe/Abgabe_EAN-V5.pdf) |
| [EAN-V6](EAN-V6) | Spannungsregelung im Mittelspannungsnetz: Stufenschalter und Blindleistung der Generatoren | [Markdown](EAN-V6/abgabe/Abgabe_EAN-V6.md) · [PDF](EAN-V6/abgabe/Abgabe_EAN-V6.pdf) |

### EAN-V4: Niederspannungsstrang

Vier Knoten mit je 150 m Kabel NAYY 4x120 SE, Lasten und Generatoren an den
Knoten 2 bis 4 (ausgeschaltete Elemente grau). Untersucht wird, wie Last,
Einspeisung und Blindleistung die Spannung entlang des Strangs verändern, bis
hin zur Kompensation der Spannungserhöhung durch Blindleistung der Generatoren.

![Netzplan des Niederspannungsstrangs aus EAN-V4](EAN-V4/ergebnisse/aufgabe2_netz.png)

### EAN-V5: Mittelspannungsringnetz

Vier 20-kV-Stränge hinter einem 40-MVA-Trafo, links als Kabel-, rechts als
Freileitungsring. Das Spannungsprofil zeigt das Kernergebnis: Die
Freileitungsstränge haben trotz geringerer Auslastung den größeren
Spannungsabfall, und der Ringschluss (gestrichelt) gleicht die Spannungen an
den Strangenden an, ändert aber insgesamt nur wenig.

![Spannungsprofil Strahl- und Ringnetz aus EAN-V5](EAN-V5/ergebnisse/aufgabe3_profil.png)

### EAN-V6: Spannungsregelung

Dasselbe Strahlennetz, jetzt mit Laststufenschalter im Trafo (19 Stufen à
1,7 %) und Blindleistung der Generatoren. Der Stufenschalter hebt die
Sammelschiene auf etwa 1,0 p.u., kann den Spannungsabfall in den Strängen aber
nicht beseitigen. Die Blindleistung der Generatoren wirkt auf den
Freileitungssträngen rund dreimal so stark wie auf den Kabelsträngen, weil dort
der Längsblindwiderstand X' fast dreimal so groß ist.

![Spannung entlang der Stränge je cos φ der Generatoren aus EAN-V6](EAN-V6/ergebnisse/aufgabe2_profile.png)

## Aufbau

```
netzberechnung.py        gemeinsamer Code: Lastfluss, Tabellen, Netzplan, Spannungsprofile
abgabe_werkzeug.py       gemeinsamer Code: Bericht zusammenfassen, Bilder einbetten, ZIPs
latex_export.py          gemeinsamer Code: Markdown-Bericht nach LaTeX umwandeln und zur PDF kompilieren
requirements.txt
AUFGABEN.md              Zusammenfassung der Aufgabenstellungen V4 bis V6
EAN-V4/
EAN-V5/
EAN-V6/
```

Jeder Versuchsordner ist gleich aufgebaut:

| Datei | Inhalt |
| :--- | :--- |
| `aufgabeN_grundgeruest.py` | einfache Fassung zum Nachvollziehen im Labor: Netz aufbauen, rechnen, ausgeben |
| `aufgabeN.py` | Auswertung mit Eingaben oben (Netzdaten, Varianten, Antworten) und Markdown als Ergebnis |
| `netz.py` (V5, V6) | Netzdaten bzw. Einstellungen und gemeinsamer Code der Aufgaben |
| `abgabe.py` | rechnet alle Aufgaben des Versuchs und erstellt die Abgabe |
| `ergebnisse/` | Ergebnisse je Aufgabe und alle Bilder |
| `abgabe/Abgabe_EAN-Vx.md` | Bericht mit verlinkten Bildern (für GitHub) |
| `abgabe/Abgabe_EAN-Vx_mit_Bildern.md` | Bericht als einzelne Datei, Bilder eingebettet |
| `abgabe/Abgabe_EAN-Vx.tex` / `.pdf` | Bericht als LaTeX und als kompilierte PDF |
| `abgabe/Abgabe_EAN-Vx.zip` | alles: gemeinsamer Code, Skripte, Ergebnisse, Bericht |
| `abgabe/Abgabe_EAN-Vx_Bericht.zip` | nur der Bericht (.md, .tex, .pdf) und seine Bilder (für Stud.IP) |

## Ausführen

```bash
pip install -r requirements.txt
```

```bash
python EAN-V5/abgabe.py
```

Das rechnet alle Aufgaben des Versuchs neu und schreibt Ergebnisse, Bericht und
ZIP-Dateien. Einzelne Aufgaben lassen sich auch direkt starten oder in Spyder
mit F5. Alle Ausgaben landen immer im jeweiligen Versuchsordner, egal von wo
gestartet wird. Die Grundgerüste von V5 Aufgabe 2 und 3 laden das Netz, das
`aufgabe1_grundgeruest.py` als `mittelspannungsnetz.json` speichert. V6 baut
auf diesem Netz auf: `EAN-V6/aufgabe1_grundgeruest.py` lädt es, ergänzt den
Stufenschalter und speichert `mittelspannungsnetz_geregelt.json` für Aufgabe 2.

Für die Bilder in V5 Aufgabe 2 braucht plotly das Paket `kaleido` und einen
installierten Chrome- oder Edge-Browser; ohne beides wird nur die interaktive
HTML-Grafik gespeichert.

## Bericht als LaTeX und PDF

`abgabe.py` wandelt den Markdown-Bericht automatisch in `Abgabe_EAN-Vx.tex` um:
Titelseite mit Name und Datum, Inhaltsverzeichnis, Tabellen (breite Tabellen
werden auf Seitenbreite skaliert), Bilder mit Beschriftung. Ist `pdflatex`
installiert (TeX Live oder MiKTeX), entsteht daraus direkt `Abgabe_EAN-Vx.pdf`;
sonst lässt sich die `.tex` z. B. in Overleaf kompilieren. Die `.tex` in der
Bericht-ZIP verweist auf die Bilder in der ZIP und kompiliert für sich allein.
Bei gleichem Inhalt sind PDF und ZIPs byte-gleich, es entstehen also keine
unnötigen Änderungen im Repo.

## Netz anpassen

**EAN-V4:** In `aufgabe1.py` und `aufgabe2.py` steht oben ein Abschnitt
`NETZDATEN` (Werte in kW, kvar und m). In `aufgabe2.py` beschreibt `ABSCHNITTE`
jede Teilaufgabe mit einer gemeinsamen Einstellung und den Varianten, z. B.
`{"titel": "P = 10 kW", "G4": {"p_kw": 10}}`.

**EAN-V5:** Die Netzdaten stehen oben in `netz.py` (Trafo, Leitungstypen,
Stränge mit Längen, Trennstellen, Lasten mit cos φ, Generatoren; Werte in MW und
km). Die Antworten zu den Fragen stehen oben in `aufgabe1.py` bis `aufgabe3.py`.

**EAN-V6:** Das Netz kommt aus `EAN-V5/netz.py`. Oben in `EAN-V6/netz.py` stehen
Stufenschalter (Stufen, Stufengröße, Regelband), die Fälle aus Tabelle 1 und 2
und die Spannungsregelung von G1 und G3 (Sollwert, Blindleistungsgrenze). In
Aufgabe 2 bleibt die Stufe fest auf der Stufe, die der Regler im Ausgangsnetz
einstellt, damit nur die Generatoren die Spannungen verändern.

Antworten und Beobachtungen stehen jeweils bei `NOTIZEN` bzw. `"notiz"` und
erscheinen im Bericht.

## Vorzeichen

- **Lasten:** P, Q > 0 = Bezug (Q > 0 induktiv)
- **Generatoren (Static Generator):** P > 0 = Einspeisung; Q < 0 = Aufnahme von
  Blindleistung (induktiv, untererregt), Q > 0 = Abgabe (kapazitiv, übererregt)
- **Externes Netz:** P, Q > 0 = Bezug aus dem vorgelagerten Netz, < 0 = Rückspeisung
- **Verluste:** Q > 0 = Aufnahme von Blindleistung, Q < 0 = Abgabe (z. B. Kabelkapazität)

## Grenzen

- Der Netzplan in V4 ist für einen Strang ausgelegt; bei verzweigten Netzen stimmen
  die Tabellen, aber die Zeichnung kann sich überlagern.
- Konvergiert eine Variante nicht, wird das im Bericht vermerkt und die übrigen
  Varianten werden trotzdem berechnet.
- Die Antworten und Beobachtungen (`NOTIZEN` bzw. `"notiz"`) sind fester Text und
  passen sich nicht an. Wer Netzdaten, Regelband oder Fälle ändert, bekommt neue
  Tabellen und Bilder, muss die Zahlen und Aussagen in den Antworten aber von Hand
  anpassen. Das gilt auch für die Kurzbeschreibungen der Versuche oben in dieser Datei.
