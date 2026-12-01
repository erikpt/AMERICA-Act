"""Section 10: MEPS 2024 spending on the §25(c)(3)-(4) base tier for people who stay with a non-Compact State program
(any Medicaid/CHIP in 2024, no Medicare; MEPS cannot identify eligible-but-unenrolled people). Amounts are MEPS total
payments (all payers) at existing (mostly Medicaid) prices, 2024 $; prices are converted to HTF rates in decision_runs.py.
Writes Review/working/data/carveout_base_tier_meps2024.csv.
Usage: python -I carveout_tier_meps.py <dir with h256,h254f,h254g> <dir with h254a,h254d,h254e,h254if1,H255> <out csv>"""
import csv
import sys

import numpy as np
import pandas as pd

D1, D2, OUT = sys.argv[1:4]
rd = lambda p, c: pd.read_stata(p, columns=c, convert_categoricals=False)
fyc = rd(f"{D1}/h256.dta", ["DUPERSID", "PERWT24F", "MCDEV24", "MCREV24", "AGE24X", "WAGEP24X"])
fyc = fyc[fyc.PERWT24F > 0]
co = fyc[(fyc.MCDEV24 == 1) & (fyc.MCREV24 != 1)].set_index("DUPERSID")
W = co.PERWT24F
PRIMARY = {6, 8, 10, 14, 21, 24}
cols = ["DUPERSID", "EVNTIDX", "SEEDOC_M18", "DRSPLTY_M18", "MEDPTYPE_M18", "VSTCTGRY", "RCVVAC_M18"]
ob = rd(f"{D1}/h254g.dta", cols + ["OBXP24X"]).rename(columns={"OBXP24X": "xp"})
op = rd(f"{D1}/h254f.dta", cols + ["OPXP24X"]).rename(columns={"OPXP24X": "xp"})
ev = pd.concat([ob, op])
ev = ev[ev.DUPERSID.isin(co.index)]
w = ev.DUPERSID.map(W)
mh = (ev.VSTCTGRY == 4) | (ev.DRSPLTY_M18 == 28) | ev.MEDPTYPE_M18.isin([6, 13, 14])
prev = ev.VSTCTGRY.isin([1, 6, 9]) | (ev.RCVVAC_M18 == 1)
prim = (ev.SEEDOC_M18 == 1) & ev.DRSPLTY_M18.isin(PRIMARY) & ~mh & ~prev
er = rd(f"{D2}/h254e.dta", ["DUPERSID", "EVNTIDX", "ERXP24X"])
er = er[er.DUPERSID.isin(co.index)]
ip = rd(f"{D2}/h254d.dta", ["DUPERSID", "EVNTIDX", "EMERROOM", "RSNINHOS", "IPXP24X"])
ip = ip[ip.DUPERSID.isin(co.index)]
birth = ip.RSNINHOS == 4
viaer = (ip.EMERROOM == 1) & ~birth & (ip.RSNINHOS != 5)
rx = rd(f"{D2}/h254a.dta", ["DUPERSID", "LINKIDX", "RXXP24X"])
rx = rx[rx.DUPERSID.isin(co.index)]
cond = rd(f"{D2}/H255.dta", ["CONDIDX", "CCSR1X", "CCSR2X", "CCSR3X", "CCSR4X"])
inf = cond[cond[["CCSR1X", "CCSR2X", "CCSR3X", "CCSR4X"]].astype(str).apply(lambda s: s.str.startswith("INF")).any(axis=1)]
infev = set(rd(f"{D2}/h254if1.dta", ["CONDIDX", "EVNTIDX"]).merge(inf[["CONDIDX"]]).EVNTIDX)
S = lambda xp, ids: float((xp * ids.map(W)).sum()) / 1e9
nb = float(ip[birth].DUPERSID.map(W).sum())
res = {
    "persons_M": W.sum() / 1e6,
    "adults19_64_M": W[(co.AGE24X >= 19) & (co.AGE24X <= 64)].sum() / 1e6,
    "preventive_visits": S(ev.xp[prev], ev.DUPERSID[prev]),
    "primary_visits": S(ev.xp[prim], ev.DUPERSID[prim]),
    "er_visits": S(er.ERXP24X, er.DUPERSID),
    "ip_via_er_nonbirth": S(ip.IPXP24X[viaer], ip.DUPERSID[viaer]),
    "communicable_linked_all": S(ev.xp[ev.EVNTIDX.isin(infev)], ev.DUPERSID[ev.EVNTIDX.isin(infev)])
    + S(er.ERXP24X[er.EVNTIDX.isin(infev)], er.DUPERSID[er.EVNTIDX.isin(infev)])
    + S(rx.RXXP24X[rx.LINKIDX.isin(infev)], rx.DUPERSID[rx.LINKIDX.isin(infev)]),
    "birth_stays_M": nb / 1e6,
    "birth_stay_mean_usd": float((ip.IPXP24X[birth] * ip[birth].DUPERSID.map(W)).sum() / nb) if nb else 0.0,
    "birth_stays_sample_n": int(birth.sum()),
    "wages_B": float((co.WAGEP24X.clip(lower=0) * W).sum()) / 1e9,
}
with open(OUT, "w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["item", "value", "note"])
    for k, v in res.items():
        wr.writerow([k, round(v, 4), "MEPS 2024; $B unless named; carved-out proxy = any Medicaid/CHIP 2024, no Medicare"])
for k, v in res.items():
    print(f"{k:28s} {v:10.3f}")
