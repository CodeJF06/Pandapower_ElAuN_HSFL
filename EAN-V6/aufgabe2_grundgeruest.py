# -*- coding: utf-8 -*-
"""
Created on Thu Nov 26 2026

@author: julian fehre

Labor EAN-V6, Aufgabe 2: Spannungsregelung durch Erzeugungsanlagen
(Blindleistung der Generatoren, danach automatische Regelung an G1 und G3)
Vorher aufgabe1_grundgeruest.py ausfuehren (speichert das Netz mit Stufenschalter).
"""

import math
import os

import matplotlib.pyplot as plt
import pandas as pd
import pandapower as pp

# load net from Aufgabe 1 (Strahlennetz, Ausgangsnetz)
hier = os.path.dirname(os.path.abspath(__file__))
net = pp.from_json(os.path.join(hier, "mittelspannungsnetz_geregelt.json"))

# tap changer stays at the position of the Ausgangsnetz, controller off,
# so that only the generators change the voltages
net.controller["in_service"] = False
pd.set_option("display.width", 200)

straenge = ["S1", "S2", "S3", "S4"]
kabel_km = {"S1": [3, 2, 4, 6], "S2": [4, 1, 2, 4], "S3": [3, 2, 4, 6], "S4": [4, 1, 2, 4]}


def bus(name):
    return net.bus.index[net.bus.name == name][0]


# nodes to document: busbar and generator nodes
knoten = ["Sammelschiene 20 kV"] + [net.bus.name[b] for b in net.sgen.bus]


# 1. reactive power of all generators (Tabelle 2)
#    ind = generator absorbs Q (q < 0, untererregt), cap = generator supplies Q (q > 0)
faelle = [("cos 1,0", 1.0, 0), ("0,90 ind", 0.90, -1), ("0,95 ind", 0.95, -1),
          ("0,95 cap", 0.95, 1), ("0,90 cap", 0.90, 1)]
spannungen = {}
profile = {}
for titel, cos_phi, vorzeichen in faelle:
    net.sgen["q_mvar"] = vorzeichen * net.sgen.p_mw * math.tan(math.acos(cos_phi))
    pp.runpp(net)
    spannungen[titel] = [net.res_bus.vm_pu[bus(k)] for k in knoten]
    profile[titel] = net.res_bus.vm_pu.copy()

# (a) voltages and change compared to cos phi = 1 in %
tabelle = pd.DataFrame(spannungen, index=knoten)
print("\nKnotenspannungen [p.u.]:")
print(tabelle.round(4))
print("\nAenderung gegenueber cos phi = 1 [%]:")
print(tabelle.sub(tabelle["cos 1,0"], axis=0).div(tabelle["cos 1,0"], axis=0).mul(100).round(2))

# (b) voltage along the feeders, one curve per feeder, one plot per case
fig, achsen = plt.subplots(1, len(faelle), figsize=(18, 4), sharey=True)
for ax, (titel, u) in zip(achsen, profile.items()):
    for s in straenge:
        x = [0] + [sum(kabel_km[s][:i]) for i in range(1, 5)]
        y = [u[bus("Sammelschiene 20 kV")]] + [u[bus(f"{s} K{i}")] for i in range(1, 5)]
        ax.plot(x, y, marker="o", label=s + (" (Kabel)" if s in ["S1", "S2"] else " (Freileitung)"))
    ax.set_title(titel)
    ax.set_xlabel("Entfernung [km]")
    ax.grid()
achsen[0].set_ylabel("Spannung [p.u.]")
achsen[0].legend()
plt.tight_layout()
plt.show()


# 2. automatic voltage control at G1 and G3: replace sgen by gen (PV node)
#    setpoint = 1.0 p.u. at the own node, Q limited to cos phi 0.90 (ind / cap)
net.sgen["q_mvar"] = 0.0
for name in ["G1", "G3"]:
    i = net.sgen.index[net.sgen.name == name][0]
    p = net.sgen.p_mw[i]
    q_max = p * math.tan(math.acos(0.90))
    net.sgen.at[i, "in_service"] = False
    pp.create_gen(net, bus=net.sgen.bus[i], p_mw=p, vm_pu=1.0, min_q_mvar=-q_max, max_q_mvar=q_max,
                  name=name + " geregelt")

# verify: loads at 80 %, 100 % and 120 %
p_last, q_last = net.load.p_mw.copy(), net.load.q_mvar.copy()
ergebnis = []
for last in [80, 100, 120]:
    net.load["p_mw"] = p_last * last / 100
    net.load["q_mvar"] = q_last * last / 100
    pp.runpp(net, enforce_q_lims=True)
    zeile = {"U SS [p.u.]": net.res_bus.vm_pu[bus("Sammelschiene 20 kV")]}
    for g in net.gen.index:
        zeile[f"U {net.gen.name[g]} [p.u.]"] = net.res_gen.vm_pu[g]
        zeile[f"Q {net.gen.name[g]} [Mvar]"] = net.res_gen.q_mvar[g]
    zeile["U min [p.u.]"] = net.res_bus.vm_pu[net.bus.vn_kv == 20].min()
    ergebnis.append(pd.Series(zeile, name=f"Last {last} %"))
net.load["p_mw"], net.load["q_mvar"] = p_last, q_last

print("\nAutomatische Spannungsregelung G1 und G3:")
print(pd.DataFrame(ergebnis).round(4).to_string())
