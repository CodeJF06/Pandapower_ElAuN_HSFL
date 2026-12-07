# -*- coding: utf-8 -*-
"""
Created on Thu Nov 26 2026

@author: julian fehre

Labor EAN-V6, Aufgabe 1: Spannungsregelung im Mittelspannungsnetz
(Stufenschalter im Trafo regelt die Spannung der 20-kV-Sammelschiene)
Vorher EAN-V5/aufgabe1_grundgeruest.py ausfuehren (speichert das Netz).
"""

import os

import pandas as pd
import pandapower as pp
from pandapower.control import DiscreteTapControl

# load net from EAN-V5
hier = os.path.dirname(os.path.abspath(__file__))
net = pp.from_json(os.path.join(hier, "..", "EAN-V5", "mittelspannungsnetz.json"))

# 1. open switches (Strahlennetz)
net.switch["closed"] = False

# 2. tap changer: 19 steps (-9 ... 0 ... +9) with 1.7 % per step on the 110-kV side
#    controller keeps the 20-kV busbar between 0.99 and 1.01 p.u.
#    (band must be wider than one step, otherwise the tap changer swings)
net.trafo["tap_side"] = "hv"
net.trafo["tap_neutral"] = 0
net.trafo["tap_min"] = -9
net.trafo["tap_max"] = 9
net.trafo["tap_step_percent"] = 1.7
net.trafo["tap_pos"] = 0
DiscreteTapControl(net, element_index=0, vm_lower_pu=0.99, vm_upper_pu=1.01, side="lv")

# nodes to document: busbar and last node of each feeder
sammelschiene = net.bus.index[net.bus.name == "Sammelschiene 20 kV"][0]
enden = {s: net.bus.index[net.bus.name == f"{s} K4"][0] for s in ["S1", "S2", "S3", "S4"]}
mv = net.bus.vn_kv == 20

# original powers (Ausgangsnetz = 100 %)
p_last, q_last = net.load.p_mw.copy(), net.load.q_mvar.copy()
p_gen = net.sgen.p_mw.copy()


# run power flow with tap control and collect the voltages
def rechnen(titel):
    pp.runpp(net, run_control=True)
    u = net.res_bus.vm_pu
    ergebnis = {"Stufe": net.trafo.tap_pos.iloc[0], "U SS [p.u.]": u[sammelschiene]}
    for s, b in enden.items():
        ergebnis[f"U {s} K4 [p.u.]"] = u[b]
    ergebnis["U min [p.u.]"] = u[mv].min()
    ergebnis["bei"] = net.bus.name[u[mv].idxmin()]
    ergebnis["U max [p.u.]"] = u[mv].max()
    ergebnis["bei "] = net.bus.name[u[mv].idxmax()]
    return pd.Series(ergebnis, name=titel)


# 3. power flow with tap control
print(rechnen("Ausgangsnetz").to_string())

# 4. vary loads and generators (Tabelle 1), cos phi of the loads stays the same
faelle = [(100, 0), (80, 0), (60, 0), (100, 60), (100, 100), (100, 120)]
tabelle = []
for last, gen in faelle:
    net.load["p_mw"] = p_last * last / 100
    net.load["q_mvar"] = q_last * last / 100
    net.sgen["p_mw"] = p_gen * gen / 100
    tabelle.append(rechnen(f"Last {last} %, Gen {gen} %"))

tabelle = pd.DataFrame(tabelle)
pd.set_option("display.width", 200)
print("\nKnotenspannungen mit Stufenschalter:")
print(tabelle.round(4).to_string())
print("\nalle Knoten innerhalb +-5 %?")
print(((tabelle["U min [p.u.]"] >= 0.95) & (tabelle["U max [p.u.]"] <= 1.05)).to_string())

# back to Ausgangsnetz and save for Aufgabe 2 (incl. tap controller)
net.load["p_mw"], net.load["q_mvar"], net.sgen["p_mw"] = p_last, q_last, p_gen
pp.runpp(net, run_control=True)
pp.to_json(net, os.path.join(hier, "mittelspannungsnetz_geregelt.json"))
print("\nNetz gespeichert:", os.path.join(hier, "mittelspannungsnetz_geregelt.json"))
