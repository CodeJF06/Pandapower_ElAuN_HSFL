"""Labor EAN-V6, Aufgabe 2: Spannungsregelung durch Erzeugungsanlagen.

Einstellungen stehen in netz.py. Oben hier stehen Titel, Ausgabe und die
Antworten zu den Fragen; beim Ausfuehren (F5) entsteht ergebnisse/aufgabe2.md.
"""

# ===========================================================================
# EINGABEN  -  nur hier aendern
# ===========================================================================

TITEL = "Aufgabe 2: Spannungsregelung durch Erzeugungsanlagen"
AUSGABE = "ergebnisse/aufgabe2.md"

NOTIZEN = {
    "2.1a": (
        "**Antwort:** Induktive Blindleistung (Aufnahme) senkt alle Spannungen, "
        "kapazitive (Abgabe) hebt sie an. Bei cos φ = 0,90 ind sinkt S3 K4 um 10,1 % auf "
        "0,8787 p.u., bei 0,90 cap steigt es um 8,4 % auf 1,0590 p.u.; dann liegen auch "
        "S1 K4 (1,0535 p.u.) und die Sammelschiene (1,0499 p.u.) an bzw. über der Grenze "
        "von 1,05 p.u. Die Änderung ist ungefähr proportional zur Blindleistung: "
        "Bei 0,95 ist Q rund 68 % von Q bei 0,90 und die Spannungsänderung rund 66 %.\n\n"
        "Auch die Sammelschiene ändert sich um −5,3 bis +4,5 %, weil die Stufe fest ist: "
        "Die Blindleistung aller vier Generatoren (bei 0,90 zusammen 10,7 Mvar) fließt "
        "über den Transformator mit u_k = 16,2 %, das sind grob 0,162 · 10,7 / 40 ≈ 4 %. "
        "Das externe Netz liefert entsprechend 32,8 Mvar (0,90 ind) statt 18,7 Mvar. Im "
        "Betrieb würde der Stufenschalter die Sammelschiene nachregeln."
    ),
    "2.1b": (
        "Die Form der Profile bleibt erhalten, die Kurven verschieben sich mit dem cos φ "
        "nach oben oder unten. Am weitesten auseinander laufen die Freileitungsstränge, "
        "allen voran S3. Bei kapazitivem Betrieb wird das Strangende von S1 und S3, wo G1 "
        "und G3 einspeisen, zum höchsten Punkt des Strangs."
    ),
    "2.1c": (
        "**Antwort:** Im Strang selbst ändert sich die Spannung auf der Freileitung rund "
        "dreimal so stark wie auf dem Kabel: am Strangende (15 km) bei 0,90 ind um "
        "−4,5 % (S3) gegenüber −1,5 % (S1), am ersten Knoten (4 km) um −0,96 % (S4) "
        "gegenüber −0,34 % (S2).\n\n"
        "Erklärung: Der Spannungsabfall längs einer Leitung ist näherungsweise "
        "ΔU ≈ (R · P + X · Q) / U. Eine Änderung der Blindleistung wirkt also über den "
        "Längsblindwiderstand X. Die Freileitung hat X' = 0,337 Ω/km, das Kabel nur "
        "0,116 Ω/km (Faktor 2,9; X/R 1,74 gegenüber 0,56). Für 15 km und 2,91 Mvar ergibt "
        "die Abschätzung X · Q / U² ≈ 3,7 % auf der Freileitung und 1,3 % auf dem Kabel. "
        "Zusätzlich wirkt die Blindleistung umso stärker, je weiter der Generator von "
        "der Sammelschiene entfernt ist. Spannungshaltung über Blindleistung ist daher "
        "in Freileitungsnetzen deutlich wirksamer als in Kabelnetzen, wo der "
        "Spannungsabfall vor allem von der Wirkleistung über R abhängt."
    ),
    "2.2": (
        "**Antwort:** Die Regelung funktioniert. Bei 100 % und 120 % Last halten G1 und "
        "G3 ihre Knoten genau auf 1,0000 p.u., die Blindleistung passt sich der Last an: "
        "G3 von 0,16 über 1,36 auf 2,64 Mvar, G1 von −2,91 über −0,23 auf 2,80 Mvar. Bei "
        "80 % Last erreicht G1 die induktive Grenze (−2,91 Mvar, cos φ = 0,90), die "
        "Spannung liegt dann mit 1,0003 p.u. knapp über dem Sollwert.\n\n"
        "Ohne Regelung schwankt U an G3 zwischen 1,0102 und 0,9390 p.u., mit Regelung "
        "bleibt sie konstant. Das Minimum im Netz steigt bei 120 % Last von 0,9210 auf "
        "0,9673 p.u.; mit Regelung liegen in allen drei Fällen alle Knoten im Band ±5 % "
        "(0,9673–1,0111 p.u.).\n\n"
        "Grenzen: Geregelt wird nur der eigene Knoten; Knoten zwischen Sammelschiene und "
        "Generator (S3 K2, S3 K3) bleiben darunter. Bei 120 % Last ist G1 mit 2,80 von "
        "2,91 Mvar fast an der Grenze, viel Reserve bleibt nicht. Die zusätzliche "
        "Blindleistung erhöht die Ströme und damit die Verluste, und weil die Stufe fest "
        "ist, verschiebt sie auch die Sammelschiene (1,0080–1,0111 p.u.)."
    ),
}

# ===========================================================================
# Ab hier muss nichts mehr geaendert werden
# ===========================================================================

import os  # noqa: E402

import pandapower as pp  # noqa: E402

import netz  # noqa: E402
from netz import de, md_tabelle, zahl  # noqa: E402


def ausgangsnetz():
    """Netz aus Aufgabe 1 im Ausgangszustand; die Stufe bleibt fest auf der Stufe,
    die der Regler dort eingestellt hat, der Regler selbst ist aus."""
    net = netz.erstelle_netz(regler=True)
    netz.rechnen(net)
    net.controller["in_service"] = False
    return net


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    ordner = os.path.dirname(AUSGABE)
    os.makedirs(ordner, exist_ok=True)

    net = ausgangsnetz()
    stufe = netz.stufe(net)
    gen_knoten = [net.bus.name[b] for b in net.sgen.bus]
    knoten = [netz.SAMMELSCHIENE] + gen_knoten

    # 2.1 cos phi aller Generatoren nach Tabelle 2
    netze, u, q = [], {}, {}
    for titel, cos_phi, vz in netz.FAELLE_COS_PHI:
        n = ausgangsnetz()
        n.sgen["q_mvar"] = netz.q_aus_cos_phi(n.sgen.p_mw, cos_phi, vz)
        netz.rechnen(n)
        netze.append((f"cos φ = {titel}", n))
        u[titel] = [n.res_bus.vm_pu[netz.bus(n, k)] for k in knoten]
        q[titel] = list(n.res_sgen.q_mvar) + [n.res_ext_grid.q_mvar.iloc[0]]
    faelle = [f[0] for f in netz.FAELLE_COS_PHI]
    ref = faelle[0]

    kopf_faelle = [f"{f} [p.u.]" for f in faelle]
    spannung_md = md_tabelle(["Knoten"] + kopf_faelle,
                             [[k] + [f"{u[f][i]:.4f}" for f in faelle]
                              for i, k in enumerate(knoten)])
    aenderung_md = md_tabelle(
        ["Knoten"] + [f"ΔU {f} [%]" for f in faelle[1:]],
        [[k] + [zahl((u[f][i] - u[ref][i]) / u[ref][i] * 100, 2) for f in faelle[1:]]
         for i, k in enumerate(knoten)])
    # Anteil des Strangs: Aenderung am Generatorknoten minus Aenderung der Sammelschiene
    art = {k: "Kabel" if netz.STRAENGE[k[:2]][0] == netz.v5.KABEL else "Freileitung"
           for k in gen_knoten}
    strang_md = md_tabelle(
        ["Knoten", "Art", "Entfernung [km]"] + [f"{f} [%]" for f in faelle[1:]],
        [[k, art[k], f"{netz.v5.entfernung_km(k[:2], int(k[-1])):.0f}"]
         + [zahl((u[f][i + 1] - u[f][0]) * 100 - (u[ref][i + 1] - u[ref][0]) * 100, 2)
            for f in faelle[1:]]
         for i, k in enumerate(gen_knoten)])
    namen = list(net.sgen.name) + ["Externes Netz"]
    q_md = md_tabelle(["Element"] + [f"{f} [Mvar]" for f in faelle],
                      [[n] + [zahl(q[f][i], 2) for f in faelle] for i, n in enumerate(namen)])

    bild = "aufgabe2_profile.png"
    netz.plot_profile(netze, os.path.join(ordner, bild),
                      f"Spannung entlang der Stränge je cos φ der Generatoren (Stufe {netz.stufe_text(stufe)} fest)")

    # 2.2 G1 und G3 als spannungsgeregelte Generatoren (PV-Knoten mit Q-Grenzen)
    def geregelt(last, regelung):
        n = ausgangsnetz()
        basis = netz.erstelle_netz(regler=False)
        netz.skaliere(n, basis, last, 100)
        if regelung:
            for name in netz.GEREGELT:
                i = n.sgen.index[n.sgen.name == name][0]
                p = n.sgen.p_mw[i]
                q_max = netz.q_aus_cos_phi(p, netz.COS_PHI_MIN, 1)
                n.sgen.at[i, "in_service"] = False
                pp.create_gen(n, bus=n.sgen.bus[i], p_mw=p, vm_pu=netz.U_SOLL_PU,
                              min_q_mvar=-q_max, max_q_mvar=q_max, name=name)
        netz.rechnen(n, enforce_q_lims=True)
        return n

    regel_zeilen, profil_netze = [], []
    for last in netz.FAELLE_LAST_REGELUNG:
        ohne, mit = geregelt(last, False), geregelt(last, True)
        profil_netze += [(f"Last {last} %, ohne Regelung", ohne),
                         (f"Last {last} %, G1/G3 geregelt", mit)]
        for name, n in (("ohne", ohne), ("mit", mit)):
            zeile = [f"{last} %", name, f"{n.res_bus.vm_pu[netz.bus(n, netz.SAMMELSCHIENE)]:.4f}"]
            for g in netz.GEREGELT:
                if name == "mit":
                    i = n.gen.index[n.gen.name == g][0]
                    qg, bus = n.res_gen.q_mvar[i], n.gen.bus[i]
                else:
                    i = n.sgen.index[n.sgen.name == g][0]
                    qg, bus = n.res_sgen.q_mvar[i], n.sgen.bus[i]
                p = n.gen.p_mw[i] if name == "mit" else n.sgen.p_mw[i]
                grenze = abs(abs(qg) - netz.q_aus_cos_phi(p, netz.COS_PHI_MIN, 1)) < 1e-3
                zeile += [f"{n.res_bus.vm_pu[bus]:.4f}",
                          zahl(qg, 2) + (" (Grenze)" if name == "mit" and grenze else "")]
            w = netz.kennwerte(n)
            zeile += [f"{w['min']:.4f} ({w['ort_min']})", f"{w['max']:.4f} ({w['ort_max']})"]
            regel_zeilen.append(zeile)
    kopf = ["Last", "Regelung", "U SS [p.u.]"]
    for g in netz.GEREGELT:
        kopf += [f"U {g} [p.u.]", f"Q {g} [Mvar]"]
    regel_md = md_tabelle(kopf + ["U min [p.u.]", "U max [p.u.]"], regel_zeilen)

    bild2 = "aufgabe2_regelung.png"
    netz.plot_profile(profil_netze, os.path.join(ordner, bild2),
                      f"Spannung entlang der Stränge ohne und mit Regelung von G1 und G3 "
                      f"(Stufe {netz.stufe_text(stufe)} fest)", spalten=2)

    q_grenze = netz.q_aus_cos_phi(1, netz.COS_PHI_MIN, 1)
    netz.schreibe_md(AUSGABE, [
        f"# {TITEL}",
        "Netz aus Aufgabe 1 im Ausgangszustand (Strahlennetz, Lasten und Generatoren "
        f"100 %). Der Stufenschalter bleibt fest auf Stufe **{netz.stufe_text(stufe)}**, die der Regler "
        "dort eingestellt hat; der Regler ist ausgeschaltet. So verändern in dieser "
        "Aufgabe nur die Generatoren die Spannungen.",
        "Vorzeichen (Erzeugerzählpfeilsystem der Static Generators): "
        "**ind** = der Generator nimmt Blindleistung auf (Q < 0, untererregt), "
        "**cap** = der Generator gibt Blindleistung ab (Q > 0, übererregt). "
        "Q = ±P · tan(arccos φ).",
        "## 2.1 Blindleistung der Generatoren",
        "Alle vier Generatoren bekommen nacheinander den cos φ aus Tabelle 2, die "
        "Wirkleistung bleibt gleich.",
        "### (a) Knotenspannungen\n\nSammelschiene und Generatorknoten:\n\n" + spannung_md,
        "Prozentuale Spannungsänderung, jeweils bezogen auf den Referenzfall "
        "**cos φ = 1,0**: ΔU = (U − U_ref) / U_ref · 100 % mit U_ref = Spannung "
        "desselben Knotens bei cos φ = 1,0:\n\n" + aenderung_md,
        "Blindleistung der Generatoren und des externen Netzes "
        "(Generator: Q > 0 = Abgabe; externes Netz: Q > 0 = Bezug):\n\n" + q_md,
        NOTIZEN.get("2.1a"),
        "### (b) Spannung entlang der Stränge",
        f"![Spannung entlang der Stränge für alle cos φ]({bild})",
        NOTIZEN.get("2.1b"),
        "### (c) Kabel und Freileitung im Vergleich",
        "Spannungsänderung, die im Strang selbst entsteht (Änderung am Generatorknoten "
        "minus Änderung an der Sammelschiene, in Prozentpunkten von 20 kV; "
        "Referenzfall cos φ = 1,0):\n\n" + strang_md,
        NOTIZEN.get("2.1c"),
        "## 2.2 Automatische Spannungsregelung von G1 und G3",
        f"G1 und G3 regeln die Spannung an ihrem eigenen Knoten auf **{de(netz.U_SOLL_PU, 2)} p.u.**; "
        "in pandapower ist das ein Generator `gen` (PV-Knoten) statt eines Static "
        "Generators: Er hält P und die Spannung fest, die Blindleistung ergibt sich aus "
        f"dem Lastfluss. Sie ist auf cos φ = {de(netz.COS_PHI_MIN, 2)} ind bis "
        f"{de(netz.COS_PHI_MIN, 2)} cap begrenzt, also ±{de(q_grenze, 3)} · P "
        "(G1, G3: ±" + de(6 * q_grenze, 2) + " Mvar); wird die Grenze erreicht, "
        "hält der Generator die Grenze und die Spannung weicht ab "
        "(`enforce_q_lims=True`). G2 und G4 bleiben bei cos φ = 1.",
        "```python\npp.create_gen(net, bus=bus_g1, p_mw=6.0, vm_pu=1.0,\n"
        "              min_q_mvar=-q_max, max_q_mvar=q_max, name=\"G1\")\n"
        "pp.runpp(net, enforce_q_lims=True)\n```",
        "Überprüfung mit Lasten an allen Knoten auf 80 %, 100 % und 120 %, jeweils ohne "
        "Regelung (cos φ = 1) und mit Regelung:\n\n" + regel_md,
        f"![Spannung entlang der Stränge ohne und mit Regelung]({bild2})",
        NOTIZEN.get("2.2"),
    ])


if __name__ == "__main__":
    main()
