"""Independent pure-Python implementation of the HTF Engine logic (bill v2 + closing package).

Shares no code with build_model.py: it reads the ledger CSVs and the two embedded data files itself,
restates repo values from the repo documents, bill/author constants from Bill_Text.md and the
coordinator's closing-package decisions, and computes every scenario year by year.
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / "Review" / "working"
YEARS = list(range(2026, 2036))

L = {}
for fn in ("inputs_spending.csv", "inputs_revenue.csv", "inputs_prices_savings.csv", "inputs_model_gaps.csv"):
    with open(WORK / fn, newline="") as f:
        for row in csv.DictReader(f):
            L[row["id"]] = row["value"]


def v(i):
    return float(L[i])


def extend(xs):
    return xs + [xs[-1] * xs[-1] / xs[-2]]


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


# ---------------------------------------------------------------- repo values
REPO = dict(nhe=5900, share=0.85, y1=dict(admin=30 + 10 + 60, drug=15 + 15, site=0, glob=0), rural=75,
            adminops=286, innov=48, surge=95, ss=dict(admin=150 + 30, drug=60 + 40, site=60, glob=90),
            payroll=2617, ee=0.07, moe_full=998, moe_full_rate=0.075, hi=413, bd=750, mcd=950, copay=55.2,
            hi_res=225, wage_g=0.045, bdmcd_g=0.029, copay_g=0.02, cpi=0.022)
REPO_SUB = REPO["nhe"] * REPO["share"] - sum(REPO["y1"].values()) + REPO["rural"]

# ---------------------------------------------------------------- bill / author constants, by Plan Year 1..11
MOE_PATH = [0.05, 0.0625] + [0.075] * 8                     # repo's additive MOE path by calendar year


def by_py(d, default):
    return lambda py: d.get(py, default)


CAP_PP = lambda py: 0.025 if py <= 2 else (0.015 if py <= 5 else (0.01 if py <= 10 else 0.005))   # §5(d)(1)
MOE_FLOOR = by_py({1: 0, 2: 1.0, 3: 0.9, 4: 0.75, 5: 0.5, 6: 0.25}, 0.0)                                   # §5(a)(5)(A)
PREM_KEEP = by_py({1: 1.0, 2: 1.0, 3: 0.75, 4: 0.5, 5: 0.25}, 0.0)                                 # closing package C
RET_PHASE = by_py({1: 0, 2: 0, 3: 0.25, 4: 0.5, 5: 0.75}, 1.0)                                     # closing package B
REPRICE = {0: by_py({}, 1.0), 1: by_py({1: 0, 2: 0.2, 3: 0.4, 4: 0.6, 5: 0.8}, 1.0),
           2: by_py({1: 0, 2: 0.1, 3: 0.2, 4: 0.3, 5: 0.4, 6: 0.5, 7: 0.6, 8: 0.7, 9: 0.8, 10: 0.9}, 1.0)}
PH_FLOOR = by_py({1: 0, 2: 0.4, 3: 0.4, 4: 0.4, 5: 0.4, 6: 0.4, 7: 0.75}, 1.0)                    # bill floor (round 3)
CHEF2, CHEF3, CHEF4, THRESH = 0.02, 0.03, 0.04, 2.0
AFFORD, WORKER, TRIGGER = 0.002, 0.002, 0.03
INNOV, SURGE, ADMIN_CAP, COPAY_CAP = 0.01, 0.02, 0.07, 0.05
GRANT, ADVANCE, BIG_GRANT, REPAY_FIRST, REPAY_LAST = 20.0, 50.0, 225.0, 2, 6
EXEMPT_2026 = v("DER_105FPL_1")
F2326 = v("DER_F_2023_2026")


def milestone(points, final):
    pts = sorted({0: 0.0, **points}.items())
    out = {}
    for p in range(1, 12):
        if p >= pts[-1][0]:
            out[p] = 1.0
            continue
        for (a, va), (b, vb) in zip(pts, pts[1:]):
            if a <= p <= b:
                out[p] = (va + (vb - va) * (p - a) / (b - a)) / final
                break
    return out


BILL_PH = dict(admin=milestone({1: 30, 3: 90, 5: 150}, 150), drug=milestone({2: 30, 4: 80}, 80),
               site=milestone({1: 0, 3: 20, 5: 60}, 60), glob=milestone({1: 0, 2: 30, 5: 90}, 90))
REPO_PH = {k: {p: REPO["y1"][k] / REPO["ss"][k] + (1 - REPO["y1"][k] / REPO["ss"][k]) * min(1, (p - 1) / 4) for p in range(1, 12)}
           for k in ("admin", "drug", "site", "glob")}

# ---------------------------------------------------------------- time series
NHE = extend([v(f"NHE-{8 + i:03d}") for i in range(9)])
PHC = extend([v(f"NHE-{152 + i:03d}") for i in range(9)])
OTHER = extend([v(f"NHE-{88 + i:03d}") for i in range(9)])
CHIP = extend([v(f"NHE-{540 + i}") for i in range(9)])
MCD = extend([v(f"NHE-{72 + i:03d}") for i in range(9)])
OTC = extend([v(f"NHE-{312 + i}") for i in range(9)])
VADOD = [o - c for o, c in zip(OTHER, CHIP)]
IHS = [v("NHEP-042") * x / (v("NHEP-036") + v("NHEP-030")) for x in VADOD]
TREND = [p - (a + b) for p, a, b in zip(PHC, VADOD, IHS)]
HI = [v(f"MCR-{11 + 5 * i:03d}") for i in range(10)]
BD = [v(f"MCR-{147 + 2 * i:03d}") for i in range(10)]
CPI = [v(f"CPI-{12 + i:03d}") / 100 for i in range(10)]
PTC = [v(f"CBO-{50 + i:03d}") for i in range(10)]
PREM_BD = [v(f"MCR-{67 + 3 * i:03d}") + v(f"MCR-{105 + 4 * i:03d}") for i in range(10)]
PREM_OTH = [v(f"MCR-{107 + 4 * i:03d}") + v(f"MCR-{12 + 5 * i:03d}") for i in range(10)]
CBO_WS = [v(f"GAP-CBO-WS-{y}") for y in YEARS]
WIDX = {0: [(1 + REPO["wage_g"]) ** i for i in range(10)], 1: [x / CBO_WS[0] for x in CBO_WS], 2: [h / HI[0] for h in HI]}
CIDX = [1.0]
for i in range(1, 10):
    CIDX.append(CIDX[-1] * (1 + CPI[i]))
FED_SHARE = v("MCD-002") / v("MCD-001")
# §25(c) non-Compact States: Medicaid + CHIP personal health care the HTF does not pay as first payer
# (Medicaid NHE less Medicaid net cost of insurance, plus CHIP), and the Medicaid-to-Medicare uplift the
# central repricing already nets out (PR-42 + half of PR-43, on 2024 Medicaid PHC).
MCD_NCI = extend([v(f"NHE-{392 + i}") for i in range(9)])
MCD_PHC = [m - n + c for m, n, c in zip(MCD, MCD_NCI, CHIP)]
MCD_UPLIFT = (v("PR-42") + 0.5 * v("PR-43")) / (v("NB-09") - v("NHE-390"))

# ---------------------------------------------------------------- wage distribution (SSA 2023, 59 bins)
with open(WORK / "data" / "ssa_netcomp_2023_bins.csv") as f:
    BINS = [(float(r["lo"]), float(r["hi"]) if r["hi"] else None, float(r["n"]), float(r["aggregate"]), float(r["average"]))
            for r in csv.DictReader(f)]
TOTAL_W = sum(b[3] for b in BINS)


def share_above(t2026):
    """Share of total wages above threshold t (2026 $), thresholds deflated to 2023 $.
    Bins >= $1M: every earner at the bin average. Below: whole bins above t use (aggregate - n*t);
    the straddling bin assumes earners spread evenly."""
    t = t2026 / F2326
    tot = 0.0
    for lo, hi, n, agg, avg in BINS:
        if lo >= 1_000_000:
            tot += n * max(0.0, avg - t)
        elif t <= lo:
            tot += agg - n * t
        elif t < hi:
            tot += n * (hi - t) ** 2 / (2 * (hi - lo))
    return tot / TOTAL_W


S = {t: share_above(t) for t in (EXEMPT_2026, 75000, 100000, 200000, 500000, 1000000, 10000000)}


def er_eff(r):
    return r[0] + (r[1] - r[0]) * S[200000] + (r[2] - r[1]) * S[500000] + (r[3] - r[2]) * S[1000000]


def ee_eff(e, t):
    """e = (e1..e4) marginal rates above the Exemption Amount, t = (t1, t2, t3) thresholds between them."""
    return e[0] * S[EXEMPT_2026] + (e[1] - e[0]) * S[t[0]] + (e[2] - e[1]) * S[t[1]] + (e[3] - e[2]) * S[t[2]]


# ---------------------------------------------------------------- retiree base (SOI TY2023 Table 1.4)
with open(WORK / "data" / "soi_ty2023_t14_pension_ira_by_agi.csv") as f:
    SOI = list(csv.DictReader(f))
RET_SCALE = 1.16


def retiree_bands(ovl):
    """Recipient-weighted amounts in four bands: Exemption-100k, 100k-1M, 1M-10M, >10M ($B, 2026 $)."""
    b = [0.0] * 4
    for r in SOI:
        n = float(r["pension_taxable_returns"]) + float(r["ira_taxable_returns"]) * (1 - ovl)
        if n <= 0:
            continue
        avg = (float(r["pension_taxable_amount_thousands"]) + float(r["ira_taxable_amount_thousands"])) * 1000 * RET_SCALE / n
        for k, (lo, hi) in enumerate(((EXEMPT_2026, 100000), (100000, 1e6), (1e6, 1e7), (1e7, 1e30))):
            b[k] += n * min(max(avg - lo, 0), hi - lo)
    return [x / 1e9 for x in b]


RET_BANDS = {1: retiree_bands(0.0), 2: retiree_bands(0.5), 3: retiree_bands(1.0)}

# ---------------------------------------------------------------- MOE residual (payroll-weighted lognormal)
CLOSING_ER = (0.1058, 0.1725, 0.2125, 0.2525)
D0_ER = (0.1008, 0.1675, 0.2075, 0.2475)
V1_ER = (0.0933, 0.16, 0.20, 0.24)
ESI = v("DER_ER_ESI_2026")
DEFER = v("GAP-SSA-DEFCOMP-2023") / v("GAP-SSA-BINS-2023")


def g_moe(m, rbar, sigma):
    if m <= 0 or sigma <= 0:
        return 0.0
    d1 = (math.log(m * rbar) + sigma ** 2 / 2) / sigma
    return m * rbar * phi(d1) - phi(d1 - sigma)


def calibrate(target):
    # Sigma is anchored at the round-2 package (payer 10.08...), where the $200B estimate was set; the residual then
    # responds to later payer-rate changes (higher payer share -> fewer employers above the floor).
    p = er_eff(D0_ER) * v("DER_WS_2026") * (1 - DEFER)
    rbar = ESI / p
    lo, hi = 1e-6, 5.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if p * g_moe(1, rbar, mid) < target else (lo, mid)
    return (lo + hi) / 2


SIGMA = {k: calibrate(t) for k, t in (("lo", 100.0), ("ce", 200.0), ("hi", 250.0))}


# ---------------------------------------------------------------- co-pays (unchanged from v2)
def copay_sourced():
    ppu = v("POP-015") / v("SOI_RETURNS_ALL")
    svc = [(50, 100, v("MEPS_SHARE_315"), "MEPS_U03"), (25, 50, v("MEPS_SHARE_315"), "MEPS_U05"),
           (10, 20, v("MEPS_SHARE_315"), "MEPS_U06"), (0, 20, v("MEPS_SHARE_317"), "MEPS_U07"),
           (25, 50, v("MEPS_SHARE_316"), "MEPS_U08"), (25, 50, v("MEPS_SHARE_316"), "MEPS_U10"),
           (0, 10, v("MEPS_SHARE_316"), "MEPS_U11"), (25, 50, v("MEPS_SHARE_316"), "MEPS_U09")]
    per_low = sum(lo * v(f"{m}_100-200%") * (1 - ex / 100) for lo, mid, ex, m in svc)
    per_mid = sum(mid * v(f"{m}_>=400%") * (1 - ex / 100) for lo, mid, ex, m in svc)
    tiers = [("SOI_N_<75k", "SOI_AVGAGI_<75k", per_low), ("SOI_N_75k-200k", "SOI_AVGAGI_75k-200k", per_mid),
             ("SOI_N_200k-500k", "SOI_AVGAGI_200k-500k", 2 * per_mid), ("SOI_N_>500k", "SOI_AVGAGI_>500k", 3 * per_mid)]
    return sum(v(n) * min(pp * ppu, COPAY_CAP * v(a)) / 1000 for n, a, pp in tiers), svc, ppu


def copay_adjusted():
    total, svc, ppu = copay_sourced()
    ex_ped = v("MEPS_SHARE_315") / 100
    rx_low = 10 * v("MEPS_U06_100-200%") * (1 - ex_ped)
    rx_mid = 20 * v("MEPS_U06_>=400%") * (1 - ex_ped)
    rx_cut = (v("SOI_N_<75k") * rx_low * 0.10 + v("SOI_N_75k-200k") * rx_mid * 0.25 + v("SOI_N_200k-500k") * 2 * rx_mid * 0.45
              + v("SOI_N_>500k") * 3 * rx_mid * 0.55) * ppu / 1000
    low_hi = sum(lo * v(f"{m}_>=400%") * (1 - e / 100) for lo, mid, e, m in svc) * ppu
    mid_unit = min(sum(mid * v(f"{m}_>=400%") * (1 - e / 100) for lo, mid, e, m in svc) * ppu, COPAY_CAP * v("SOI_AVGAGI_75k-200k"))
    moved = v("SOI_JOINT_N_75k-100k") + 0.5 * v("SOI_JOINT_N_100k-200k")
    return total - rx_cut - moved * (mid_unit - low_hi) / 1000


def copay_soi_repo_per_unit():
    ns = ["SOI_N_<75k", "SOI_N_75k-200k", "SOI_N_200k-500k", "SOI_N_>500k"]
    return sum(v(n) * min(g, COPAY_CAP * a) / 1000 for n, g, a in zip(ns, [228, 536, 1136, 1822], [45000, 120000, 280000, 1200000]))


# ---------------------------------------------------------------- parameters: key -> (group, repo, low, central, high, dir)
def params():
    scale = v("DER_WS_2026") / v("BEA_A034RC_2023")
    w_repo = REPO["moe_full"] / REPO["moe_full_rate"]
    payer = v("AD-22") - v("AD-23")
    cps, cp64, cpa = copay_sourced()[0], copay_soi_repo_per_unit(), copay_adjusted()
    base26 = TREND[0]
    P = {
        "py_offset": (1, 2025, 2024, 2024, 2024, 0), "floor_first": (1, 1, 2, 2, 2, 0), "floor_last": (1, 5, 6, 6, 6, 0),
        "wage_path": (2, 0, 1, 1, 2, 1),
        "wage2026": (2, w_repo, v("SSA_NETCOMP_2023") * scale, v("DER_WS_2026"), v("OMB_WS_2026"), 1),
        "sched_on": (3, 0, 1, 1, 1, 0),
        "er_rate": (3, (REPO["payroll"] - REPO["ee"] * w_repo) / w_repo, *([(REPO["payroll"] - REPO["ee"] * w_repo) / w_repo] * 3), 0),
        "er_r1": (3, 0.1058, 0.1058, 0.1058, 0.1058, 0), "er_r2": (3, 0.1725, 0.1725, 0.1725, 0.1725, 0),
        "er_r3": (3, 0.2125, 0.2125, 0.2125, 0.2125, 0), "er_r4": (3, 0.2525, 0.2525, 0.2525, 0.2525, 0),
        "ee_mode": (3, 0, 1, 1, 1, 0), "ee_rate": (3, 0.07, 0.07, 0.07, 0.07, 0), "exempt": (3, 0, 0.0103, 0.0103, 0.0103, 0),
        "ee_e1": (3, 0.08, 0.08, 0.08, 0.08, 0), "ee_e2": (3, 0.095, 0.095, 0.095, 0.095, 0),
        "ee_e3": (3, 0.12, 0.12, 0.12, 0.12, 0), "ee_e4": (3, 0.15, 0.15, 0.15, 0.15, 0),
        "ee_t1": (3, 100000, 100000, 100000, 100000, 0), "ee_t2": (3, 1e6, 1e6, 1e6, 1e6, 0), "ee_t3": (3, 1e7, 1e7, 1e7, 1e7, 0),
        "dist_adj": (3, 1, 0.98, 1, 1.02, 1),
        "defer": (4, 0, DEFER, DEFER, DEFER, 0),
        "hi_path": (5, 0, 1, 1, 1, 0), "open_reserve": (5, REPO["hi_res"], v("MCR-010"), v("MCR-010"), v("MCR-015"), 1),
        "startup_amt": (5, 0, GRANT, GRANT, BIG_GRANT, 0), "startup_mode": (5, 0, 1, 1, 1, 0),
        "bd_path": (6, 0, 1, 1, 1, 0),
        "prem_mode": (7, 0, 0, 1, 2, 1),
        "mcd_path": (8, 0, 1, 1, 1, 0), "mcd_mode": (8, 0, 0, 1, 2, -1), "chip_incl": (8, 0, 0, 1, 1, 1),
        "nj_share": (8, 0, 0, 0, 0, 0),
        "dcc_share": (9, 0, 0.05, 0.10, 0.20, -1),
        "copay2026": (9, REPO["copay"], cp64, cpa, cps, 1), "copay_growth": (9, 0, 1, 1, 1, 0),
        "nonwage2026": (9, 0, 20.3 * scale, (20.3 + 25.1) / 2 * scale, 25.1 * scale, 1),
        "seca2026": (9, 0, 0, v("DER_SECA_BASE") * scale, v("DER_SECA_BASE") * scale, 1),
        "ret_on": (10, 0, 1, 1, 1, 0), "ret_r1": (10, 0, 0.06, 0.06, 0.075, 1),
        "ret_case": (10, 2, 1, 2, 3, 1), "ret_hc": (10, 0, 0.70, 0.85, 1.0, 1),
        "aca_on": (11, 0, 0, 1, 1, 1),
        "base2026": (12, REPO["nhe"] * REPO["share"], base26, base26, base26, 0),
        "growth_mode": (12, 0, 1, 1, 1, 0), "cpi_path": (12, 0, 1, 1, 1, 0),
        "otc_excl": (13, 0, 0, 1, 1, 1),
        "ss_admin": (14, REPO["ss"]["admin"], max(0, 70 - payer), (70 + 250) / 2 - payer, 250 - payer, 1),
        "ss_drug": (14, REPO["ss"]["drug"], 20, 40, 60, 1), "ss_site": (14, REPO["ss"]["site"], 20, 40, 60, 1),
        "ss_site_post": (14, REPO["ss"]["site"], 15, 20, 25, 1),
        "ss_global": (14, REPO["ss"]["glob"], v("CG-36"), (v("CG-36") + v("CG-34")) / 2, v("CG-34"), 1),
        "phase_path": (14, 0, 1, 1, 1, 0),
        "rural": (15, REPO["rural"], v("RU-30"), 16.0, 20.0, -1),
        "admin_rate": (15, REPO["adminops"] / REPO_SUB, 0.04, 0.06, ADMIN_CAP, -1),
        "innov_rate": (15, REPO["innov"] / REPO_SUB, INNOV, INNOV, INNOV, 0),
        "surge_rate": (15, REPO["surge"] / REPO_SUB, SURGE, SURGE, SURGE, 0),
        "surge_mode": (15, 1, 0, 0, 1, -1),
        "reprice_on": (16, 0, 1, 1, 1, 0),
        "reprice_rate": (16, 0, (v("PR-35") - v("PR-42") - v("PR-43")) / v("NB-01"), (v("PR-44") + v("PR-45")) / 2 / v("NB-01"),
                         (v("PR-41") - v("PR-42")) / v("NB-01"), 1),
        "reprice_path": (17, 0, 0, 1, 2, -1),
        "overlap_h": (18, 0, 0.5, 0.75, 1.0, -1),
        "induced_on": (19, 0, 1, 1, 1, 0),
        "induced_rate": (19, 0, v("GAP-CBO56811-OPT2-SUPPLY") / 100, v("GAP-CBO56811-OPT3-SUPPLY") / 100, v("AD-35") / 100, -1),
        "carve_add": (20, 0, 0, 0, 1, -1),
        "moe_mode": (21, 1, 0, 0, 1, 0), "moe_sigma": (21, 0, SIGMA["lo"], SIGMA["ce"], SIGMA["hi"], 1),
        "cap_enforced": (22, 0, 1, 1, 1, 0),
    }
    return P


PARAMS = params()
NG = 22
TORNADO = ["moe_sigma", "moe_mode", "wage2026", "wage_path", "dist_adj", "chip_incl", "mcd_mode", "prem_mode", "copay2026",
           "nonwage2026", "seca2026", "ret_r1", "ret_case", "ret_hc", "aca_on", "otc_excl", "ss_admin", "ss_drug", "ss_site_post",
           "ss_global", "overlap_h", "rural", "admin_rate", "surge_mode", "reprice_rate", "reprice_path", "induced_rate", "carve_add",
           "startup_amt", "dcc_share"]


def resolve(flags, bound=0, ovr=None, sens=None, sbound=None):
    out = {}
    for k, (g, rp, lo, ce, hi, d) in PARAMS.items():
        if sens == k:
            val = lo if sbound == "Low" else hi
        elif flags[g - 1]:
            adverse = lo if d == 1 else (hi if d == -1 else ce)
            favor = hi if d == 1 else (lo if d == -1 else ce)
            val = {-1: adverse, 0: ce, 1: favor}[bound]
        else:
            val = rp
        out[k] = val
    for k, x in (ovr or {}).items():
        out[k] = x(out) if callable(x) else x
    return out


def run(p, detail=False):
    res = {k: [] for k in ("IN", "OUT", "bal", "cum", "mon", "res", "py", "moe", "ret", "prem", "er", "ee")}
    pys = [y - p["py_offset"] for y in YEARS]
    trend = p["growth_mode"] == 1
    cap = [1.0]
    for i in range(1, 10):
        cpi = CPI[i] if p["cpi_path"] == 1 else REPO["cpi"]
        cap.append(cap[-1] * (1 + cpi + CAP_PP(pys[i])))
    tidx = [t / TREND[0] for t in TREND]
    if p["sched_on"] == 1:
        er_rate = p["dist_adj"] * er_eff((p["er_r1"], p["er_r2"], p["er_r3"], p["er_r4"]))
    else:
        er_rate = p["er_rate"]
    if p["ee_mode"] == 1:
        ee_rate = p["dist_adj"] * ee_eff((p["ee_e1"], p["ee_e2"], p["ee_e3"], p["ee_e4"]), (p["ee_t1"], p["ee_t2"], p["ee_t3"]))
    else:
        ee_rate = p["ee_rate"] * (1 - p["exempt"])
    rb = RET_BANDS[int(p["ret_case"])]
    prev_in, cum, prev_mon, prev_sb, prev_out, prev_capped = 0.0, 0.0, None, 0.0, None, None
    rbar = None
    opening = p["open_reserve"] + (p["startup_amt"] if p["startup_mode"] > 0 else 0.0)
    for i in range(10):
        py = pys[i]
        widx = WIDX[int(p["wage_path"])][i]
        W = p["wage2026"] * widx
        wc = W * (1 - p["defer"])          # Covered Compensation excludes elective deferrals
        er, ee = wc * er_rate, wc * ee_rate
        if rbar is None:
            rbar = ESI / er if er > 0 else 0.0
        nw = p["nonwage2026"] * widx
        seca = p["seca2026"] * widx * (1 - p["defer"]) * (er_rate + ee_rate)   # own plan contributions excluded (round 4)
        # 10%-of-SS cap haircut applies only to the up-to-$100k portion; above $100k the individual tiers apply.
        ret = p["ret_on"] * RET_PHASE(py) * (p["ret_hc"] * p["ret_r1"] * rb[0] + p["ee_e2"] * rb[1] + p["ee_e3"] * rb[2] + p["ee_e4"] * rb[3]) * widx
        moe = W * MOE_PATH[i] if p["moe_mode"] == 1 else er * g_moe(MOE_FLOOR(py), rbar, p["moe_sigma"])
        hi = HI[i] if p["hi_path"] == 1 else REPO["hi"] * WIDX[0][i]
        bd = BD[i] if p["bd_path"] == 1 else REPO["bd"] * (1 + REPO["bdmcd_g"]) ** i
        if p["mcd_path"] == 1:
            m = {2: MCD[0] * CIDX[i], 1: MCD[i] * FED_SHARE + MCD[0] * (1 - FED_SHARE) * CIDX[i], 0: MCD[i]}[int(p["mcd_mode"])]
            mcd = m + p["chip_incl"] * CHIP[i]
        else:
            mcd = REPO["mcd"] * (1 + REPO["bdmcd_g"]) ** i
        mcd *= 1 - p["nj_share"]          # §25(c): no federal or State Medicaid/CHIP money from non-Compact States
        aca = p["aca_on"] * PTC[i]
        prem = {0: 0.0, 1: PREM_BD[i] * PREM_KEEP(py) + PREM_OTH[i], 2: PREM_BD[i] + PREM_OTH[i], 3: PREM_OTH[i]}[int(p["prem_mode"])]
        cp = p["copay2026"] * (CIDX[i] if p["copay_growth"] == 1 else (1 + REPO["copay_g"]) ** i)
        cp *= 1 - (p["dcc_share"] if py >= 3 else 0.0)          # §4(d)(7)(D) DCC exemption from PY3
        inflow = er + ee + nw + seca + ret + moe + hi + bd + mcd + aca + prem + cp

        idx = tidx[i] if trend else cap[i]
        # Under the cap path every phased share is frozen at its first-year value (the cap binds).
        pyx = py if trend else pys[0]
        otc = p["otc_excl"] * (OTC[i] if trend else OTC[0] * cap[i])
        base = p["base2026"] * idx - otc
        rs = p["reprice_on"] * REPRICE[int(p["reprice_path"])](pyx)
        rep = -rs * p["reprice_rate"] * base
        ind = p["induced_on"] * p["induced_rate"] * base
        h = rs * p["overlap_h"]
        lev = {"admin": p["ss_admin"] * (1 - h), "drug": p["ss_drug"],
               "site": (1 - rs) * p["ss_site"] + rs * p["ss_site_post"],
               "glob": p["ss_global"] - h * max(0.0, p["ss_global"] - v("CG-36"))}
        sav = sum(ss * (BILL_PH if p["phase_path"] == 1 else REPO_PH)[lev_k][pyx] * idx for lev_k, ss in lev.items())
        # §25(c): in non-Compact States the State program stays first payer, so the HTF avoids their Medicaid/CHIP PHC
        # (with the uplift to Medicare rates, phased like repricing) and the proportional share of savings and rural add-on.
        nj = p["nj_share"] * (MCD_PHC[i] * (1 + MCD_UPLIFT * rs) + MCD_PHC[i] / base * (p["rural"] * idx - sav))
        sub = base + rep + ind - sav + p["rural"] * idx - nj
        adm, inn = p["admin_rate"] * sub, p["innov_rate"] * sub
        if p["surge_mode"] == 1:
            sur = p["surge_rate"] * sub
        else:
            sb = sub + adm + inn if i == 0 else prev_out
            sur = p["surge_rate"] * (sb - prev_sb)
            prev_sb = sb
        pre = sub + adm + inn + sur
        if py < 2:
            chef_r = 0.0
        elif py == 2:
            chef_r = CHEF2
        else:
            chef_r = (CHEF3 if py == 3 else CHEF4) if (prev_mon is not None and prev_mon >= THRESH) else CHEF2
        # Grant (mode 1) is never repaid; the advance (mode 2) is repaid in equal installments PY2-PY6.
        repay = p["startup_amt"] / (REPAY_LAST - REPAY_FIRST + 1) if (p["startup_mode"] == 2 and REPAY_FIRST <= py <= REPAY_LAST) else 0.0
        # §5(j): the cap is a CEILING = prior-year capped outlays x (1 + Core CPI + increment). The surge top-up and
        # the startup repayment are outside the cap.
        cost = (sub + adm + inn) + pre * p["carve_add"] * (chef_r + AFFORD + WORKER)
        if p["cap_enforced"] == 1 and prev_capped is not None:
            cpi = CPI[i] if p["cpi_path"] == 1 else REPO["cpi"]
            capped = min(cost, prev_capped * (1 + cpi + CAP_PP(py)))
        else:
            capped = cost
        prev_capped = capped
        outflow = capped + sur + repay
        bal = inflow - outflow
        cum += bal
        reserves = opening + cum
        mon = reserves / (outflow / 12)
        for k, x in (("IN", inflow), ("OUT", outflow), ("bal", bal), ("cum", cum), ("mon", mon), ("res", reserves), ("py", py),
                     ("moe", moe), ("ret", ret), ("prem", prem), ("er", er), ("ee", ee)):
            res[k].append(x)
        prev_in, prev_mon, prev_out = inflow, mon, outflow
    return res


ALL = [1] * NG
V1_RATES = {"er_r1": 0.0933, "er_r2": 0.16, "er_r3": 0.20, "er_r4": 0.24}
V2_EE = {"ee_e1": 0.05, "ee_e2": 0.07, "ee_e3": 0.095, "ee_e4": 0.095, "ee_t1": 75000, "ee_t2": 200000, "ee_t3": 1e7}


def bump(keys, d):
    return {k: (lambda o, k=k: PARAMS[k][3] + d) for k in keys}


EKEYS, EEKEYS = ["er_r1", "er_r2", "er_r3", "er_r4"], ["ee_e1", "ee_e2", "ee_e3", "ee_e4"]


def scenario_params():
    b_flags = [0] * NG
    for g in (2, 3, 5, 6, 8, 9, 11, 12, 13, 15):
        b_flags[g - 1] = 1
    S = {"A": resolve([0] * NG),
         "B": resolve(b_flags, ovr={**V1_RATES, "ee_mode": 0, "rural": 0}),
         "C": resolve(ALL, ovr={**V1_RATES, **V2_EE, "ret_on": 0, "prem_mode": 0}),
         "D": resolve(ALL), "E": resolve(ALL, bound=-1), "F": resolve(ALL, bound=1),
         "G": resolve(ALL, ovr={"cap_enforced": 0}), "H": resolve(ALL, ovr={"startup_mode": 2, "startup_amt": ADVANCE}),
         "H2": resolve(ALL, ovr={"startup_amt": BIG_GRANT}),
         "D0": resolve(ALL, ovr={"er_r1": D0_ER[0], "er_r2": D0_ER[1], "er_r3": D0_ER[2], "er_r4": D0_ER[3]}),
         "I": resolve(ALL, ovr={"reprice_path": 0}), "J": resolve(ALL, ovr={"prem_mode": 2}),
         "K": resolve(ALL, ovr=dict(V2_EE)), "L": resolve(ALL, ovr=bump(EKEYS, 0.005)), "M": resolve(ALL, ovr=bump(EKEYS, -0.005)),
         "N": resolve(ALL, ovr={"rural": v("RU-28")}), "O": resolve(ALL, ovr={"growth_mode": 0}),
         "P": resolve(ALL, ovr={"ee_e3": PARAMS["ee_e2"][3], "ee_e4": PARAMS["ee_e2"][3]}), "Q": resolve(ALL, ovr={"defer": 0})}
    for k in range(NG + 1):
        S[f"S{k:02d}"] = resolve([1 if g <= k else 0 for g in range(1, NG + 1)])
    for k in range(1, NG + 1):
        S[f"R{k:02d}"] = resolve([1 if g >= k else 0 for g in range(1, NG + 1)])
    for key in TORNADO:
        for b in ("Low", "High"):
            S[f"T_{key}_{b[0]}"] = resolve(ALL, sens=key, sbound=b)
    S["P_ER_UP"] = resolve(ALL, ovr=bump(EKEYS, 0.01))
    S["P_ER_DN"] = resolve(ALL, ovr=bump(EKEYS, -0.01))
    S["P_EE_UP"] = resolve(ALL, ovr=bump(EEKEYS, 0.01))
    S["P_EE_DN"] = resolve(ALL, ovr=bump(EEKEYS, -0.01))
    S["P_RET_UP"] = resolve(ALL, ovr={"ret_r1": 0.07})
    S["P_RET_DN"] = resolve(ALL, ovr={"ret_r1": 0.05})
    S["P_PREM_END"] = resolve(ALL, ovr={"prem_mode": 3})
    S["P_REPRICE_SLOW"] = resolve(ALL, ovr={"reprice_path": 2})
    S["P_NO_GRANT"] = resolve(ALL, ovr={"startup_mode": 0})
    S["P_DCC_LO"] = resolve(ALL, ovr={"dcc_share": 0.05})
    S["P_DCC_HI"] = resolve(ALL, ovr={"dcc_share": 0.20})
    S["P_DCC_OFF"] = resolve(ALL, ovr={"dcc_share": 0.0})
    for k in (25, 50, 100):
        S[f"ST{k}"] = resolve(ALL, ovr={"nj_share": k / 100})
    for k in (50, 100):
        S[f"H{k}"] = resolve(ALL, ovr={"startup_amt": float(k)})
    return S


def scenarios():
    return {sid: run(p) for sid, p in scenario_params().items()}


def breakeven(target):
    """Exact employer uplift (pts) for: 'cum' (10-yr = 0), 'res0' (min reserves >= 0), 'res1' (min reserve months >= 1)."""
    def f(u):
        r = run(resolve(ALL, ovr=bump(EKEYS, u / 100)))
        if target == "cum":
            return r["cum"][-1]
        if target == "res0":
            return min(r["res"])
        return min(r["mon"]) - 1.0
    lo, hi = -5.0, 10.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if f(mid) >= 0 else (mid, hi)
    return (lo + hi) / 2


if __name__ == "__main__":
    out = scenarios()
    print("shares above:", {k: round(x, 5) for k, x in S.items()})
    print(f"employer eff v1 {er_eff(V1_ER):.5f} +0.5 {er_eff((0.0983, 0.165, 0.205, 0.245)):.5f} closing {er_eff(CLOSING_ER):.5f}")
    print(f"employee 0/8/9.5 {ee_eff((0.08, 0.095, 0.095, 0.095), (100000, 1e6, 1e7)):.5f} closing 0/8/9.5/12/15 {ee_eff((0.08, 0.095, 0.12, 0.15), (100000, 1e6, 1e7)):.5f}"
          f" v2-draft 5/7/9.5 {ee_eff((0.05, 0.07, 0.095, 0.095), (75000, 200000, 1e7)):.5f}; deferral share {DEFER:.5f}")
    print("retiree bands (B1,B2) $B by overlap case:", RET_BANDS)
    print("sigma:", SIGMA)
    for sid in ["A", "B", "C", "D", "D0", "E", "F", "G", "H", "H2", "I", "J", "K", "L", "M", "N", "O", "P", "Q"]:
        r = out[sid]
        print(f"{sid}: 2026 {r['bal'][0]:8.1f} 2030 {r['bal'][4]:8.1f} 10y {r['cum'][-1]:9.1f} min mo {min(r['mon']):6.2f}")
    d = out["D"]
    print("D bal", [round(x) for x in d["bal"]])
    print("D mon", [round(x, 2) for x in d["mon"]])
    print("D res", [round(x) for x in d["res"]])
    print("D moe", [round(x, 1) for x in d["moe"]], "ret", [round(x, 1) for x in d["ret"]])
