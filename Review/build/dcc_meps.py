"""Marker #3 (§4(d)(7)(D)): cost of waiving co-pays on protocol services for candidate Designated Chronic Conditions.

Data: AHRQ MEPS 2024 (HC-256 FYC, HC-254A Rx, HC-254D IP, HC-254E ER, HC-254F OP, HC-254G OB, HC-254I CLNK, HC-255 conditions).
Method: price every 2024 MEPS event at the bill's §4(d) co-pay schedule (tier by family income, Single/Joint), apply the
exemptions (<19, preventive) and the 5%-of-Co-Pay-Income family cap, then remove the co-pays on events linked (CLNK) to each
condition and measure the drop. "Protocol" = office/OP visits + Rx fills linked to the condition; "broad" adds linked ER visits and
hospital nights. Usage: python -I dcc_meps.py <dir with h256.dta,h254g.dta,h254f.dta> <dir with h255,h254a,h254d,h254e,h254if1>
"""
import sys

import numpy as np
import pandas as pd

D1, D2 = sys.argv[1], sys.argv[2]
rd = lambda p, cols: pd.read_stata(p, columns=cols, convert_categoricals=False)

fyc = rd(f"{D1}/h256.dta", ["DUPERSID", "DUID", "CPSFAMID", "PERWT24F", "AGE24X", "FAMINC24", "POVLEV24", "MARRY24X", "FAMSZEYR"])
fyc = fyc[fyc.PERWT24F > 0].copy()
fyc["fam"] = fyc.DUID.astype(str) + "-" + fyc.CPSFAMID.astype(str)
# Joint thresholds if anyone in the family is married (MARRY24X == 1). Approximation of the Tax Unit.
joint = fyc.groupby("fam").MARRY24X.apply(lambda s: (s == 1).any())
fyc["joint"] = fyc.fam.map(joint)
# Co-Pay Income floor = 100% FPL for family size. HHS 2024 guideline (48 States): $15,060 + $5,380 per added person.
fpl = 15060 + 5380 * (fyc.FAMSZEYR.astype(float).clip(lower=1) - 1)
fyc["cpi_inc"] = np.maximum(fyc.FAMINC24, fpl)
lo_t, mid_t, hi_t = np.where(fyc.joint, 150e3, 75e3), np.where(fyc.joint, 400e3, 200e3), np.where(fyc.joint, 1e6, 500e3)
fyc["mult"] = np.select([fyc.cpi_inc <= lo_t, fyc.cpi_inc <= mid_t, fyc.cpi_inc <= hi_t], [0, 1, 2], 3)  # 0 = low tier
fyc["minor"] = fyc.AGE24X < 19
P = fyc.set_index("DUPERSID")

# Schedule: (low, mid). High tier = 2 x mid, very high = 3 x mid.
SCHED = dict(primary=(0, 20), specialist=(25, 50), mh=(25, 50), imaging=(25, 50), lab=(0, 10), rx=(10, 20), er=(50, 100), night=(25, 50))
PRIMARY = {6, 8, 10, 14, 21, 24}


def price(kind, pid_series):
    m = P.loc[pid_series, "mult"].to_numpy()
    lo, mid = SCHED[kind]
    return np.where(m == 0, lo, mid * np.maximum(m, 1))


# ---- office + outpatient visits
cols = ["DUPERSID", "EVNTIDX", "SEEDOC_M18", "DRSPLTY_M18", "MEDPTYPE_M18", "VSTCTGRY", "LABTEST_M18", "SONOGRAM_M18", "XRAYS_M18",
        "MAMMOG_M18", "MRI_M18", "RCVVAC_M18"]
ev = pd.concat([rd(f"{D1}/h254g.dta", cols), rd(f"{D1}/h254f.dta", cols)])
ev = ev[ev.DUPERSID.isin(P.index)]
md = ev.SEEDOC_M18 == 1
mh = (ev.VSTCTGRY == 4) | (ev.DRSPLTY_M18 == 28) | ev.MEDPTYPE_M18.isin([6, 13, 14])
prev = ev.VSTCTGRY.isin([1, 6, 9]) | (ev.RCVVAC_M18 == 1)
img = (ev.XRAYS_M18 == 1) | (ev.MRI_M18 == 1) | (ev.SONOGRAM_M18 == 1) | (ev.MAMMOG_M18 == 1)
pid = ev.DUPERSID
cp = (np.where(mh, price("mh", pid), 0)
      + np.where(md & ~mh & ev.DRSPLTY_M18.isin(PRIMARY), price("primary", pid), 0)
      + np.where(md & ~mh & (ev.DRSPLTY_M18 > 0) & ~ev.DRSPLTY_M18.isin(PRIMARY), price("specialist", pid), 0)
      + np.where(img, price("imaging", pid), 0) + np.where(ev.LABTEST_M18 == 1, price("lab", pid), 0))
cp = np.where(prev, 0, cp)   # §4(d)(7)(A)-(B)
visits = pd.DataFrame({"DUPERSID": pid, "EVNTIDX": ev.EVNTIDX, "cp": cp, "kind": "visit"})

# ---- Rx fills: co-pay capped at what the HTF pays (proxy: total paid RXXP24X)
rx = rd(f"{D2}/h254a.dta", ["DUPERSID", "LINKIDX", "RXDRGNAM", "RXXP24X"])
rx = rx[rx.DUPERSID.isin(P.index)]
rxcp = np.minimum(price("rx", rx.DUPERSID), rx.RXXP24X.clip(lower=0))
rxev = pd.DataFrame({"DUPERSID": rx.DUPERSID, "EVNTIDX": rx.LINKIDX, "cp": rxcp, "kind": "rx"})
insulin = set(rx.loc[rx.RXDRGNAM.astype(str).str.upper().str.contains("INSULIN"), "DUPERSID"])

# ---- ER and inpatient nights
er = rd(f"{D2}/h254e.dta", ["DUPERSID", "EVNTIDX"])
er = er[er.DUPERSID.isin(P.index)]
erev = pd.DataFrame({"DUPERSID": er.DUPERSID, "EVNTIDX": er.EVNTIDX, "cp": price("er", er.DUPERSID), "kind": "er"})
ip = rd(f"{D2}/h254d.dta", ["DUPERSID", "EVNTIDX", "NUMNIGHX"])
ip = ip[ip.DUPERSID.isin(P.index)]
ipev = pd.DataFrame({"DUPERSID": ip.DUPERSID, "EVNTIDX": ip.EVNTIDX, "cp": price("night", ip.DUPERSID) * ip.NUMNIGHX.clip(lower=0), "kind": "ip"})

allev = pd.concat([visits, rxev, erev, ipev], ignore_index=True)
allev = allev[~allev.DUPERSID.map(P.minor)]              # §4(d)(7)(C) pediatric
# Hospital-day category maximum: $500 x tier multiplier per person (approximation of the per-Tax-Unit max)
ipsum = allev[allev.kind == "ip"].groupby("DUPERSID").cp.transform("sum")
mx = 500 * np.maximum(allev.loc[allev.kind == "ip", "DUPERSID"].map(P.mult), 1)
allev.loc[allev.kind == "ip", "cp"] *= np.where(ipsum > mx, mx / ipsum.replace(0, 1), 1)

# ---- condition links
cond = rd(f"{D2}/H255.dta", ["DUPERSID", "CONDIDX", "ICD10CDX", "CCSR1X", "CCSR2X", "CCSR3X", "CCSR4X"])
# MEPS suppresses rare ICD-10 codes (E10, N18, B20 read -15), so a code list also matches CCSR categories (CCSR:xxx).
CC = cond[["CCSR1X", "CCSR2X", "CCSR3X", "CCSR4X"]].astype(str)
def match(codes):
    icd = [c for c in codes if not c.startswith("CCSR:")]
    ccs = [c[5:] for c in codes if c.startswith("CCSR:")]
    return cond.ICD10CDX.isin(icd) | CC.isin(ccs).any(axis=1)
clnk = rd(f"{D2}/h254if1.dta", ["CONDIDX", "EVNTIDX"])

CONDS = {
    "Diabetes (CCSR END002-END005), insulin users": (["E11", "CCSR:END002", "CCSR:END003", "CCSR:END004", "CCSR:END005"], True),
    "Diabetes (CCSR END002-END005), all": (["E11", "CCSR:END002", "CCSR:END003", "CCSR:END004", "CCSR:END005"], False),
    "Heart failure (I50)": (["I50"], False),
    "Chronic kidney disease (N18 / CCSR GEN003; suppressed in MEPS PUF)": (["N18", "CCSR:GEN003"], False),
    "COPD (J44)": (["J44"], False),
    "Asthma (J45)": (["J45"], False),
    "HIV (B20 / CCSR INF006)": (["B20", "CCSR:INF006"], False),
    "Schizophrenia/bipolar (F20, F31)": (["F20", "F31"], False),
    "Coronary artery disease (I25)": (["I25"], False),
    "Hypertension (I10)": (["I10"], False),
}
CAND3 = ["Diabetes (CCSR END002-END005), insulin users", "Heart failure (I50)"]

w = allev.DUPERSID.map(P.PERWT24F)
fam = allev.DUPERSID.map(P.fam)
famcap = 0.05 * P.groupby("fam").cpi_inc.first()


def capped_total(cp):
    """Weighted total after the 5% family cap (cap applied to each family's co-pays; weight by person)."""
    per_p = pd.Series(cp).groupby(allev.DUPERSID.values).sum()
    per_f = per_p.groupby(per_p.index.map(P.fam)).sum()
    scale = np.minimum(1, famcap.reindex(per_f.index) / per_f.replace(0, np.nan)).fillna(1)
    per_p_capped = per_p * per_p.index.map(P.fam).map(scale)
    return float((per_p_capped * per_p.index.map(P.PERWT24F)).sum()), float((per_p * per_p.index.map(P.PERWT24F)).sum())


base_c, base_u = capped_total(allev.cp.to_numpy())
print(f"Total co-pays (MEPS 2024 utilization, bill schedule): {base_u/1e9:.1f}B before cap, {base_c/1e9:.1f}B after 5% family cap; "
      f"weighted pop {P.PERWT24F.sum()/1e6:.1f}M")


def waive(mask):
    cp = allev.cp.to_numpy().copy()
    cp[mask] = 0
    c, u = capped_total(cp)
    return (base_c - c) / 1e9, (base_u - u) / 1e9


rows = []
NINE = [n for n in CONDS if "insulin users" not in n and "kidney" not in n]
COMBOS = {"Diabetes-insulin + heart failure combined (ESRD not estimable)": CAND3,
          "All measurable candidates above (8, incl. hypertension), combined": NINE,
          "Same, without hypertension (7), combined": [n for n in NINE if "Hypertension" not in n]}
for name, (codes, ins) in list(CONDS.items()) + [(k, (None, v)) for k, v in COMBOS.items()]:
    if codes is None:
        ev_ids, persons = set(), set()
        for n in ins:
            cc, ii = CONDS[n]
            l = clnk.merge(cond[match(cc)], on="CONDIDX")
            if ii:
                l = l[l.DUPERSID.isin(insulin)]
            ev_ids |= set(l.EVNTIDX)
            persons |= set(l.DUPERSID)
    else:
        l = clnk.merge(cond[match(codes)], on="CONDIDX")
        if ins:
            l = l[l.DUPERSID.isin(insulin)]
        ev_ids, persons = set(l.EVNTIDX), set(cond.loc[match(codes), "DUPERSID"])
        if ins:
            persons &= insulin
    linked = allev.EVNTIDX.isin(ev_ids).to_numpy()
    narrow = linked & allev.kind.isin(["visit", "rx"]).to_numpy()
    allsvc = allev.DUPERSID.isin(persons).to_numpy()
    n_adults = float(P.loc[[p for p in persons if p in P.index and not P.minor[p]], "PERWT24F"].sum())
    rows.append([name, n_adults / 1e6, *waive(narrow), *waive(linked), *waive(allsvc)])
out = pd.DataFrame(rows, columns=["condition", "adults_M", "protocol_capped", "protocol_uncapped", "broad_capped", "broad_uncapped",
                                  "all_services_capped", "all_services_uncapped"])
pd.set_option("display.width", 250)
print(out.round(2).to_string(index=False))
print(f"BASE_CAPPED={base_c/1e9:.3f}")
