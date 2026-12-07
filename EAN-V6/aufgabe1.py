"""Labor EAN-V6, Aufgabe 1: Spannungsregelung im Mittelspannungsnetz (Stufenschalter).

Einstellungen stehen in netz.py. Oben hier stehen Titel, Ausgabe und die
Antworten zu den Fragen; beim Ausfuehren (F5) entsteht ergebnisse/aufgabe1.md.
"""

# ===========================================================================
# EINGABEN  -  nur hier aendern
# ===========================================================================

TITEL = "Aufgabe 1: Spannungsregelung im Mittelspannungsnetz"
AUSGABE = "ergebnisse/aufgabe1.md"

NOTIZEN = {
    "1.2": (
        "Eine Stufe ändert die Sammelschienenspannung um 1,6 bis 2,5 %, also mehr als "
        "die 1,7 % Spannungsänderung der Wicklung: Die Stufe liegt auf der "
        "Oberspannungsseite, die Unterspannung ist ungefähr proportional zu "
        "1 / (1 + n · 1,7 %) und ändert sich bei negativen Stufen daher stärker. Das "
        "Regelband 0,99–1,01 p.u. (2 %) ist damit nur knapp breiter als eine Stufe im "
        "genutzten Bereich (Stufen −3 bis −5: 2,1 bis 2,2 %). In allen Fällen dieses Versuchs findet "
        "der Regler eine Stufe im Band; bei einem schmaleren Band könnte er zwischen zwei "
        "Stufen hin- und herschalten."
    ),
    "1.3": (
        "**Antwort:** Ohne Regelung fallen schon über dem Transformator 7,7 % ab "
        "(Sammelschiene 0,9233 p.u., wie in V5). Der Regler schaltet auf Stufe **−4** und "
        "hebt die Sammelschiene auf **1,0047 p.u.** an. Alle Knotenspannungen steigen dadurch "
        "um 0,082 bis 0,086 p.u., die Form des Spannungsprofils in den Strängen bleibt "
        "gleich. Die Strangenden liegen jetzt bei 0,977 (S3) bis 0,996 p.u. (S1), das "
        "Minimum bei **0,9597 p.u. an S3 K3**, das Maximum an der Sammelschiene. Alle "
        "Knoten liegen damit im Band ±5 %, ohne Regelung lagen mehrere unter 0,9 p.u."
    ),
    "1.4b": (
        "**Antwort:** Ja. Die Sammelschiene liegt in allen Fällen im Regelband "
        "(0,9987–1,0097 p.u.). Bei voller Last ohne Einspeisung schaltet der Regler auf "
        "Stufe −5, bei 60 % Last zurück auf −3; mit Einspeisung bleibt er auf −4. Ohne "
        "Regelung schwankt die Sammelschiene dagegen zwischen 0,895 und 0,952 p.u.\n\n"
        "Der Regler hält aber nur die Sammelschiene innerhalb von ±1 %. Was in den "
        "Strängen passiert, sieht er nicht: Bei Last 100 %, Gen 60 % bleibt die Stufe auf "
        "−4, weil die Sammelschiene mit 0,9987 p.u. noch im Band liegt, obwohl S3 K3 auf "
        "0,9431 p.u. absinkt."
    ),
    "1.4c": (
        "**Antwort:** Nicht in allen Fällen. Bei **Last 100 %, Gen 0 %** sinkt S3 K3 auf "
        "0,9343 p.u. (S1 K4 0,9506 p.u.) und bei **Last 100 %, Gen 60 %** auf 0,9431 p.u. "
        "Die übrigen vier Fälle bleiben im Band, das Maximum liegt bei 1,0097 p.u. Ohne "
        "Regelung hält kein einziger Fall die ±5 % ein. Kritisch ist immer der lange "
        "Freileitungsstrang S3: Der Spannungsabfall im Strang selbst (bis rund 7 %) bleibt "
        "durch den Stufenschalter unverändert."
    ),
    "1.4d": (
        "**Antwort:**\n\n"
        "- Der Stufenschalter verschiebt die Spannung aller Stränge gleichmäßig. Er kann "
        "Stränge mit großem Spannungsabfall (S3) und Stränge mit Spannungsanhebung durch "
        "Einspeisung (S1 bei 120 % Erzeugung: Ende mit 1,0067 p.u. so hoch wie die "
        "Sammelschiene) "
        "nicht unterschiedlich behandeln, er findet nur einen Kompromiss.\n"
        "- Geregelt wird nur der Sammelschienenknoten; der Spannungsabfall in den "
        "Strängen bleibt, und mit Regelband und Stufen von rund 2 % schwankt die "
        "Sammelschiene zusätzlich um ±1 %.\n"
        "- Die Spannung ändert sich nur in Stufen und mit Verzögerung (Sekunden bis "
        "Minuten, um nicht bei jeder kurzen Schwankung zu schalten).\n"
        "- Der Stufenbereich ist begrenzt: Im Ausgangsnetz steht er schon auf −4 von −9.\n"
        "- Jede Schaltung belastet den Schalter mechanisch (Verschleiß, Wartung).\n"
        "- Leitungsauslastung, Verluste und Blindleistungsbedarf ändern sich nicht."
    ),
}

# ===========================================================================
# Ab hier muss nichts mehr geaendert werden
# ===========================================================================

import os  # noqa: E402

import netz  # noqa: E402
from netz import md_tabelle, zahl  # noqa: E402,F401


def zeile(titel, net, w):
    return ([titel, netz.stufe_text(netz.stufe(net)), f"{w['ss']:.4f}"]
            + [f"{w[k]:.4f}" for k in netz.ENDEN]
            + [f"{w['min']:.4f} ({w['ort_min']})", f"{w['max']:.4f} ({w['ort_max']})",
               "ja" if netz.im_band(w) else "**nein**"])


KOPF = (["Fall", "Stufe", "U SS [p.u.]"] + [f"U {k} [p.u.]" for k in netz.ENDEN]
        + ["U min [p.u.]", "U max [p.u.]", "±5 %"])


def fall_name(last, gen):
    return f"Last {last} %, Gen {gen} %"


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    ordner = os.path.dirname(AUSGABE)
    os.makedirs(ordner, exist_ok=True)

    # 1.2 Kennlinie: Spannung der Sammelschiene je Stufe (Ausgangsnetz, ohne Regler)
    kennlinie = netz.erstelle_netz(regler=False)
    stufen = []
    for t in range(netz.STUFE_MIN, netz.STUFE_MAX + 1):
        kennlinie.trafo["tap_pos"] = t
        netz.rechnen(kennlinie)
        stufen.append((t, netz.kennwerte(kennlinie)["ss"]))
    kennlinie_md = md_tabelle(
        ["Stufe", "Übersetzung [kV/kV]", "U SS [p.u.]", "im Regelband", "ΔU zur nächsten Stufe [%]"],
        [[netz.stufe_text(t),
          f"{110 * (1 + t * netz.STUFE_PROZENT / 100):.2f} / 20",
          f"{u:.4f}", "ja" if netz.BAND_PU[0] <= u <= netz.BAND_PU[1] else "",
          zahl((stufen[i + 1][1] - u) * 100, 2) if i + 1 < len(stufen) else "–"]
         for i, (t, u) in enumerate(stufen)])

    # 1.3 Ausgangsnetz ohne (Stufe 0, wie V5) und mit Regelung
    ohne = netz.erstelle_netz(regler=False)
    netz.rechnen(ohne)
    mit = netz.erstelle_netz(regler=True)
    netz.rechnen(mit)
    w_ohne, w_mit = netz.kennwerte(ohne), netz.kennwerte(mit)
    ausgang_md = md_tabelle(KOPF, [zeile("ohne Regelung (wie V5)", ohne, w_ohne),
                                   zeile("mit Stufenschalter", mit, w_mit)])
    alle_md = md_tabelle(
        ["Knoten", "U ohne Regelung [p.u.]", "U mit Stufenschalter [p.u.]", "Differenz [p.u.]"],
        [[k, f"{u:.4f}", f"{netz.mv(mit)[k]:.4f}", zahl(netz.mv(mit)[k] - u, 4)]
         for k, u in netz.mv(ohne).items()])

    # 1.4 Faelle aus Tabelle 1; die Stufe bleibt von Fall zu Fall stehen wie im Betrieb
    basis = netz.erstelle_netz(regler=False)
    zeilen_mit, zeilen_ohne, band = [], [], []
    for last, gen in netz.FAELLE_LEISTUNG:
        netz.skaliere(mit, basis, last, gen)
        netz.rechnen(mit)
        netz.skaliere(ohne, basis, last, gen)
        netz.rechnen(ohne)
        a, b = netz.kennwerte(ohne), netz.kennwerte(mit)
        zeilen_mit.append(zeile(fall_name(last, gen), mit, b))
        zeilen_ohne.append(zeile(fall_name(last, gen), ohne, a))
        band.append((f"L {last} %\nG {gen} %", a, b))

    bild = "aufgabe1_spannungsband.png"
    netz.plot_spannungsband(band, os.path.join(ordner, bild),
                            "Spannungsbereich im 20-kV-Netz je Fall (Balken: U min bis U max)")

    netz.schreibe_md(AUSGABE, [
        f"# {TITEL}",
        "Netz aus EAN-V5, Aufgabe 1 (Netzdaten siehe Bericht EAN-V5). Spannung am "
        f"externen Netz {netz.v5.EXTERNES_NETZ_U_PU} p.u.",
        "## 1.1 Strahlennetz",
        "Beide Trennstellen am Ende der Stränge sind geöffnet "
        "(`net.switch.closed = False`), das Netz wird als Strahlennetz betrieben.",
        "## 1.2 Stufenschalter im Transformator",
        "Der Transformator bekommt einen Laststufenschalter mit 19 Stufen und 1,7 % je "
        "Stufe auf der Oberspannungsseite. Ein `DiscreteTapControl` regelt die Spannung "
        "der 20-kV-Sammelschiene: Liegt sie außerhalb des Regelbands, schaltet er eine "
        "Stufe weiter und rechnet erneut, bis sie im Band liegt. Der Lastfluss läuft "
        "dafür mit `pp.runpp(net, run_control=True)`.\n\n" + netz.md_trafo(mit),
        "```python\nfrom pandapower.control import DiscreteTapControl\n"
        "net.trafo[\"tap_min\"], net.trafo[\"tap_max\"] = -9, 9\n"
        "net.trafo[\"tap_step_percent\"] = 1.7\n"
        "DiscreteTapControl(net, element_index=0,\n"
        f"                   vm_lower_pu={netz.BAND_PU[0]}, vm_upper_pu={netz.BAND_PU[1]},\n"
        "                   side=\"lv\")\n"
        "pp.runpp(net, run_control=True)\n```",
        "Spannung der Sammelschiene je Stufe im Ausgangsnetz (ohne Regler gerechnet, "
        f"Regelband {netz.band_text()} p.u.). Negative Stufen "
        "verkleinern die Übersetzung und heben die Unterspannung an:\n\n" + kennlinie_md,
        NOTIZEN.get("1.2"),
        "## 1.3 Knotenspannungen mit Spannungsregelung",
        "Ausgangsnetz (Lasten und Generatoren wie in V5), ohne Regelung (Stufe 0) und mit "
        "Stufenschalter:\n\n" + ausgang_md,
        "### Alle Knoten\n\n" + alle_md,
        NOTIZEN.get("1.3"),
        "## 1.4 Veränderte Lasten und Erzeugung",
        "Lasten (P und Q, cos φ bleibt gleich) und Wirkleistung der Generatoren in % des "
        "Ausgangsnetzes nach Tabelle 1. Die Fälle werden nacheinander gerechnet, die "
        "Stufe bleibt dabei wie im Betrieb vom vorherigen Fall stehen.",
        "### (a) Knotenspannungen\n\nMit Stufenschalter:\n\n" + md_tabelle(KOPF, zeilen_mit),
        "Zum Vergleich ohne Regelung (Stufe 0):\n\n" + md_tabelle(KOPF, zeilen_ohne),
        f"![Spannungsbereich je Fall ohne und mit Stufenschalter]({bild})",
        "### (b) Funktioniert die Regelung wie erwartet?",
        NOTIZEN.get("1.4b"),
        "### (c) Abweichung höchstens 5 % an allen Knoten?",
        NOTIZEN.get("1.4c"),
        "### (d) Nachteile der Regelung mit dem Stufenschalter",
        NOTIZEN.get("1.4d"),
    ])


if __name__ == "__main__":
    main()
