"""Labor EAN-V6: Spannungsregelung im Mittelspannungsnetz.

Das Netz ist das Strahlennetz aus EAN-V5 (Netzdaten in EAN-V5/netz.py). Oben in
EINSTELLUNGEN stehen Stufenschalter, Regelband, die Faelle aus Tabelle 1 und 2
und die Spannungsregelung der Generatoren; darunter der Code, den aufgabe1.py
und aufgabe2.py gemeinsam nutzen.
"""

# ===========================================================================
# EINSTELLUNGEN  -  nur hier aendern
# ===========================================================================

# Stufenschalter im Trafo (Aufgabe 1.2): 19 Stufen -9 ... 0 ... +9 auf der OS-Seite
STUFE_MIN, STUFE_MAX = -9, 9
STUFE_PROZENT = 1.7
# Regelband der 20-kV-Sammelschiene; muss breiter sein als die Spannungsaenderung
# je Stufe (hier rund 2 %), sonst pendelt der Stufenschalter
BAND_PU = (0.99, 1.01)

# Tabelle 1: Leistung der Lasten und Generatoren in % des Ausgangsnetzes
FAELLE_LEISTUNG = [(100, 0), (80, 0), (60, 0), (100, 60), (100, 100), (100, 120)]

# Tabelle 2: cos phi aller Generatoren: (Bezeichnung, cos phi, Vorzeichen von Q)
# ind = Generator nimmt Blindleistung auf (Q < 0, untererregt)
# cap = Generator gibt Blindleistung ab   (Q > 0, uebererregt)
FAELLE_COS_PHI = [("1,0", 1.0, 0), ("0,90 ind", 0.90, -1), ("0,95 ind", 0.95, -1),
                  ("0,95 cap", 0.95, 1), ("0,90 cap", 0.90, 1)]

# Aufgabe 2.2: automatische Spannungsregelung am eigenen Knoten
GEREGELT = ["G1", "G3"]
U_SOLL_PU = 1.0
COS_PHI_MIN = 0.90            # Blindleistungsgrenze: cos phi 0,90 ind ... 0,90 cap
FAELLE_LAST_REGELUNG = [80, 100, 120]

# Grenze fuer Aufgabe 1.4 (c): maximal 5 % Abweichung von der Nennspannung
GRENZE_PU = (0.95, 1.05)

# ===========================================================================
# Ab hier muss nichts mehr geaendert werden
# ===========================================================================

import importlib.util  # noqa: E402
import math  # noqa: E402
import os  # noqa: E402

import matplotlib.pyplot as plt  # noqa: E402
import pandapower as pp  # noqa: E402
from pandapower.control import DiscreteTapControl  # noqa: E402

HIER = os.path.dirname(os.path.abspath(__file__))

# Netzdaten und Hilfsfunktionen aus EAN-V5 (gleicher Modulname, daher so geladen)
_spec = importlib.util.spec_from_file_location(
    "netz_v5", os.path.join(HIER, "..", "EAN-V5", "netz.py"))
v5 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(v5)

from netzberechnung import FARBEN, de, md_tabelle, zahl  # noqa: E402,F401  (Pfad setzt v5)

STRAENGE = v5.STRAENGE
SAMMELSCHIENE = v5.SAMMELSCHIENE
bus = v5.bus
schreibe_md = v5.schreibe_md
ENDEN = [f"{s} K{len(l)}" for s, (_, l) in STRAENGE.items()]


def erstelle_netz(regler=True):
    """Strahlennetz aus V5 mit Stufenschalter. regler=True legt die Regelung der
    Sammelschiene an (Stufe startet bei 0)."""
    net = v5.erstelle_netz(ring=False)
    net.trafo["tap_side"] = "hv"
    net.trafo["tap_neutral"] = 0
    net.trafo["tap_min"] = STUFE_MIN
    net.trafo["tap_max"] = STUFE_MAX
    net.trafo["tap_step_percent"] = STUFE_PROZENT
    net.trafo["tap_pos"] = 0
    if regler:
        DiscreteTapControl(net, element_index=0, vm_lower_pu=BAND_PU[0],
                           vm_upper_pu=BAND_PU[1], side="lv")
    return net


def rechnen(net, **kwargs):
    """Lastfluss, mit Regler falls vorhanden."""
    pp.runpp(net, run_control=len(net.controller) > 0 and net.controller.in_service.any(),
             **kwargs)


def skaliere(net, basis, last=100, gen=100):
    """Lasten (P und Q, cos phi bleibt) und Generator-P in % des Ausgangsnetzes."""
    net.load["p_mw"] = basis.load.p_mw * last / 100
    net.load["q_mvar"] = basis.load.q_mvar * last / 100
    net.sgen["p_mw"] = basis.sgen.p_mw * gen / 100


def q_aus_cos_phi(p, cos_phi, vorzeichen):
    return vorzeichen * p * math.tan(math.acos(cos_phi))


def stufe(net):
    return int(round(net.trafo.tap_pos.iloc[0]))


def stufe_text(t):
    """Stufe mit Vorzeichen und echtem Minus: −4, 0, +3."""
    return zahl(t, 0) if t <= 0 else f"+{t}"


def band_text():
    return f"{de(BAND_PU[0], 2)}–{de(BAND_PU[1], 2)}"


def mv(net):
    """Spannungen aller 20-kV-Knoten (Index = Knotenname)."""
    m = net.bus.vn_kv == 20
    return net.res_bus.vm_pu[m].set_axis(net.bus.name[m])


def kennwerte(net):
    """Sammelschiene, Strangenden, Minimum und Maximum als dict."""
    u = mv(net)
    kurz = {SAMMELSCHIENE: "SS"}          # kurz, damit die Tabellen schmal bleiben
    werte = {"ss": u[SAMMELSCHIENE], "min": u.min(), "ort_min": kurz.get(u.idxmin(), u.idxmin()),
             "max": u.max(), "ort_max": kurz.get(u.idxmax(), u.idxmax())}
    werte.update({k: u[k] for k in ENDEN})
    return werte


def im_band(werte):
    return GRENZE_PU[0] <= werte["min"] and werte["max"] <= GRENZE_PU[1]


def md_trafo(net):
    t = net.trafo.iloc[0]
    return md_tabelle(
        ["Typ", "S_r [MVA]", "u_k [%]", "Stufen", "Stufe [%]", "Stufenseite", "Regelknoten",
         "Regelband [p.u.]"],
        [[v5.TRAFO_TYP, f"{t.sn_mva:.0f}", f"{t.vk_percent:.2f}",
          f"{stufe_text(STUFE_MIN)} bis {stufe_text(STUFE_MAX)} ({STUFE_MAX - STUFE_MIN + 1})",
          f"{STUFE_PROZENT:.1f}", "OS (110 kV)", SAMMELSCHIENE,
          band_text()]])


# ---------------------------------------------------------------------------
# Diagramme
# ---------------------------------------------------------------------------

def _achse(ax):
    ax.set_axisbelow(True)
    ax.grid(color="0.9")
    for seite in ("top", "right"):
        ax.spines[seite].set_visible(False)


def _profil(ax, net, stil="-", zusatz=""):
    u0 = net.res_bus.vm_pu[bus(net, SAMMELSCHIENE)]
    for farbe, s in zip(FARBEN, STRAENGE):
        n = len(STRAENGE[s][1])
        x = [v5.entfernung_km(s, i) for i in range(n + 1)]
        u = [u0] + [net.res_bus.vm_pu[bus(net, f"{s} K{i}")] for i in range(1, n + 1)]
        art = "Kabel" if STRAENGE[s][0] == v5.KABEL else "Freileitung"
        ax.plot(x, u, stil, color=farbe, lw=2, marker="o", ms=4, label=f"{s} ({art}){zusatz}")


def plot_profile(netze, datei, titel, spalten=3):
    """Ein Feld je Fall, darin vier Kurven (eine je Strang).
    netze: Liste (Bezeichnung, berechnetes Netz)."""
    legende_im_feld = len(netze) % spalten != 0
    zeilen = math.ceil(len(netze) / spalten)
    fig, achsen = plt.subplots(zeilen, spalten, figsize=(11, 3.2 * zeilen + 0.6),
                               sharey=True, squeeze=False)
    achsen = achsen.ravel()
    for ax, (bezeichnung, net) in zip(achsen, netze):
        _profil(ax, net)
        for g in GRENZE_PU:
            ax.axhline(g, color=FARBEN[7], lw=1, ls="--", zorder=1)
        ax.set_title(bezeichnung, fontsize=10)
        ax.set_xlabel("Entfernung zur Sammelschiene [km]", fontsize=9)
        _achse(ax)
    for ax in achsen[::spalten]:
        ax.set_ylabel("Spannung [p.u.]")
    griffe, namen = achsen[0].get_legend_handles_labels()
    griffe.append(plt.Line2D([], [], color=FARBEN[7], lw=1, ls="--"))
    namen.append("±5 % (0,95 / 1,05 p.u.)")
    for ax in achsen[len(netze):]:
        ax.axis("off")
    if legende_im_feld:
        achsen[len(netze)].legend(griffe, namen, loc="center", frameon=False, fontsize=10)
        fig.suptitle(titel, fontsize=11)
        fig.tight_layout()
    else:
        fig.legend(griffe, namen, loc="lower center", ncol=5, frameon=False, fontsize=9)
        fig.suptitle(titel, fontsize=11)
        fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(datei, dpi=200)
    plt.close(fig)
    print(f"Bild gespeichert:       {datei}")


def plot_spannungsband(faelle, datei, titel):
    """Je Fall: Bereich U min ... U max als Balken, Sammelschiene als Punkt.
    faelle: Liste (Bezeichnung, kennwerte ohne Regelung, kennwerte mit Regelung)."""
    fig, ax = plt.subplots(figsize=(9, 4.2))
    for nr, (_, ohne, mit) in enumerate(faelle):
        for dx, w, farbe, name in ((-0.17, ohne, "0.65", "ohne Regelung (Stufe 0)"),
                                   (0.17, mit, FARBEN[0], "mit Stufenschalter")):
            ax.plot([nr + dx] * 2, [w["min"], w["max"]], color=farbe, lw=8,
                    solid_capstyle="butt", label=name if nr == 0 else None)
            ax.plot(nr + dx, w["ss"], "o", color="white", mec="black", ms=6,
                    label="Sammelschiene" if nr == 0 and dx > 0 else None)
    for g in GRENZE_PU:
        ax.axhline(g, color=FARBEN[7], lw=1, ls="--", zorder=1,
                   label="±5 % (0,95 / 1,05 p.u.)" if g == GRENZE_PU[0] else None)
    ax.set_xticks(range(len(faelle)))
    ax.set_xticklabels([f[0] for f in faelle], fontsize=9)
    ax.set_ylabel("Spannung 20 kV [p.u.]")
    ax.set_title(titel, fontsize=11)
    _achse(ax)
    ax.legend(loc="center left", bbox_to_anchor=(1.01, 0.5), frameon=False, fontsize=9)
    fig.tight_layout()
    fig.savefig(datei, dpi=200)
    plt.close(fig)
    print(f"Bild gespeichert:       {datei}")
