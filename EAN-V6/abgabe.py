"""Labor EAN-V6: rechnet Aufgabe 1 und 2 und erstellt die Abgabe im Ordner abgabe/
(Bericht als .md, Bericht mit eingebetteten Bildern, LaTeX/PDF und zwei ZIP-Dateien)."""

import datetime
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HIER))

import aufgabe1  # noqa: E402
import aufgabe2  # noqa: E402
from abgabe_werkzeug import erstelle_abgabe  # noqa: E402

NAME = "Abgabe_EAN-V6"
REPO = "https://github.com/CodeJF06/Pandapower_ElAuN_HSFL"
DATUM = datetime.date(2026, 11, 26)

# V6 baut auf dem Netz aus V5 auf: diese Dateien kommen mit in die ZIP
ZUSATZ = ["EAN-V5/netz.py", "EAN-V5/mittelspannungsnetz.json"]

KOPF = f"""# Labor EAN-V6: Spannungsregelung in Mittelspannungsnetzen

Labor Elektrische Anlagen und Netze 1, WS 2026/27

| | |
| :--- | :--- |
| Name | Julian Fehre |
| Datum | {DATUM:%d.%m.%Y} |
| Code | [{REPO.removeprefix("https://")}]({REPO}/tree/main/EAN-V6) |

Alle Ergebnisse wurden mit pandapower berechnet und von den Python-Skripten
automatisch erzeugt. Das Netz ist das Mittelspannungsnetz aus EAN-V5 im Betrieb
als Strahlennetz. Die Dateien liegen im Ordner `EAN-V6/`, außer `EAN-V5/netz.py`.

| Datei | Inhalt |
| :--- | :--- |
| `aufgabe1_grundgeruest.py` | Aufgabe 1, einfache Fassung |
| `aufgabe2_grundgeruest.py` | Aufgabe 2, einfache Fassung |
| `netz.py` | Stufenschalter, Regelband, Fälle aus Tabelle 1 und 2, gemeinsamer Code für V6 |
| `EAN-V5/netz.py` | Netzdaten des Mittelspannungsnetzes (aus EAN-V5) |
| `aufgabe1.py`, `aufgabe2.py` | Auswertung je Aufgabe mit Antworten |
| `abgabe.py` | rechnet alle Aufgaben und erzeugt diese Datei |
| `ergebnisse/` | Ergebnisse je Aufgabe und Bilder |

## Inhalt

- [Aufgabe 1: Spannungsregelung im Mittelspannungsnetz](#aufgabe-1-spannungsregelung-im-mittelspannungsnetz)
- [Aufgabe 2: Spannungsregelung durch Erzeugungsanlagen](#aufgabe-2-spannungsregelung-durch-erzeugungsanlagen)
"""


def main():
    os.chdir(HIER)
    aufgabe1.main()
    aufgabe2.main()
    erstelle_abgabe(HIER, NAME, KOPF, [aufgabe1.AUSGABE, aufgabe2.AUSGABE], DATUM, ZUSATZ)


if __name__ == "__main__":
    main()
