"""Model runs for the open DECISION NEEDED markers (State non-participation, reserve floor, Transition Ratio steps,
startup grant). Uses reference_model.py (which verify.py ties to the workbook Engine to < 0.01).

The §5(g)(2) automatic adjustment is not in the Engine; here it is sized after the fact: the extra revenue needed each
year to keep end-of-year reserves at the floor, divided by the revenue from +1 point on every rate it moves (Payer
share, nonzero individual tiers, Retirement Income rate; SECA follows the effective rates). Perfect foresight and
full-year effect are assumed (the bill's 90-day lag is ignored), so the points are a lower bound on what a real
mid-year trigger would need.
Usage: python decision_runs.py
"""
import reference_model as ref

YEARS = ref.YEARS
ALL = ref.ALL
D = ref.resolve(ALL)
RD = ref.run(D)
PYS = [y - 2024 for y in YEARS]

FLOORS = {
    "Bill: 0.4 PY2-6, 0.75 PY7, 1.0 PY8+": {2: .4, 3: .4, 4: .4, 5: .4, 6: .4, 7: .75},
    "0.4 PY2-6, 0.75 PY7-8, 1.0 PY9+": {2: .4, 3: .4, 4: .4, 5: .4, 6: .4, 7: .75, 8: .75},
    "0.5 PY2-6, 0.75 PY7, 1.0 PY8+": {2: .5, 3: .5, 4: .5, 5: .5, 6: .5, 7: .75},
    "0.5 PY2-3, 0.6 PY4-6, 0.75 PY7, 1.0 PY8+": {2: .5, 3: .5, 4: .6, 5: .6, 6: .6, 7: .75},
    "0.25 PY2-4, 0.5 PY5, 0.75 PY6, 1.0 PY7+ (round 2)": {2: .25, 3: .25, 4: .25, 5: .5, 6: .75},
    "Flat 1.0 from PY2": {},
}


def floor_path(f):
    return [f.get(py, 1.0) for py in PYS]


def rev_per_point():
    """Inflow gain from +1 pt on every rate the §5(g)(2) adjuster moves, by year."""
    ovr = {**ref.bump(ref.EKEYS, 0.01), **ref.bump(ref.EEKEYS, 0.01), "ret_r1": ref.PARAMS["ret_r1"][3] + 0.01}
    up = ref.run(ref.resolve(ALL, ovr=ovr))
    return [a - b for a, b in zip(up["IN"], RD["IN"])]


RPP = rev_per_point()
_R1 = ref.run(ref.resolve(ALL, ovr={"nj_share": 1}))
MCDIN = [a - b for a, b in zip(RD["IN"], _R1["IN"])]   # Medicaid + CHIP inflow when every State joins


def adjust_needed(r, floor, opening, rpp=RPP):
    """Sequential top-up so end-of-year reserves >= floor x outlays/12. Returns (extra $B, points) by year."""
    res, extra, pts = opening, [], []
    for i in range(10):
        res_pre = res + r["bal"][i]
        need = max(0.0, floor[i] * r["OUT"][i] / 12 - res_pre)
        extra.append(need)
        pts.append(need / rpp[i])
        res = res_pre + need
    return extra, pts


def opening(p):
    return p["open_reserve"] + (p["startup_amt"] if p["startup_mode"] > 0 else 0.0)


def fmt(xs, d=1):
    return " ".join(f"{x:8.{d}f}" for x in xs)


def hdr():
    return " " * 44 + " ".join(f"{y:>8d}" for y in YEARS)


def show(label, xs, d=1, tot=None):
    print(f"{label:44s}{fmt(xs, d)}" + (f"  | {tot:9.1f}" if tot is not None else ""))


print("=== Central case (Scenario D)")
print(hdr())
show("Balance $B", RD["bal"], tot=RD["cum"][-1])
show("Reserves $B", RD["res"])
show("Outlays $B", RD["OUT"])
show("Reserve months", RD["mon"], 2)
show("Revenue per +1 pt on all adjusted rates $B", RPP)
show("Medicaid+CHIP inflow (all States join) $B", MCDIN)

# ---------------------------------------------------------------- 1. State non-participation
print("\n=== 1. State non-participation (share of State Medicaid/CHIP funds in non-Compact States)")
for s in (0, 25, 50, 100):
    p = ref.resolve(ALL, ovr={"nj_share": s / 100})
    r = ref.run(p)
    print(f"-- {s}% not joining (HTF avoids first-payer cost, §25(c))")
    print(hdr())
    show("Balance $B", r["bal"], tot=r["cum"][-1])
    show("  delta vs all-join: inflows", [a - b for a, b in zip(r["IN"], RD["IN"])])
    show("  delta vs all-join: outlays", [a - b for a, b in zip(r["OUT"], RD["OUT"])])
    show("Reserve months", r["mon"], 2)
    ex, pts = adjust_needed(r, floor_path(FLOORS["Bill: 0.4 PY2-6, 0.75 PY7, 1.0 PY8+"]), opening(p))
    show("Adjustment to hold bill floor, pts", pts, 2)
    # Adverse: the State shrinks or ends its program, so the HTF pays first AND gets no Medicaid/CHIP money.
    bal = [b - (s / 100) * m for b, m in zip(RD["bal"], MCDIN)]
    radv = dict(bal=bal, OUT=RD["OUT"])
    cum = 0.0
    mon = []
    for i in range(10):
        cum += bal[i]
        mon.append((opening(D) + cum) / (RD["OUT"][i] / 12))
    print(f"   adverse (HTF bears the cost, receives nothing)")
    show("   Balance $B", bal, tot=sum(bal))
    show("   Reserve months", mon, 2)
    ex, pts = adjust_needed(radv, floor_path(FLOORS["Bill: 0.4 PY2-6, 0.75 PY7, 1.0 PY8+"]), opening(D))
    show("   Adjustment to hold bill floor, pts", pts, 2)

# ---------------------------------------------------------------- 2. Reserve floor
print("\n=== 2. Reserve floor paths: central headroom and single-input stress (tornado Low/High runs)")
tor = {f"{k}_{b}": ref.run(ref.resolve(ALL, sens=k, sbound=b)) for k in ref.TORNADO for b in ("Low", "High")}
tor_p = {f"{k}_{b}": ref.resolve(ALL, sens=k, sbound=b) for k in ref.TORNADO for b in ("Low", "High")}
for name, f in FLOORS.items():
    fp = floor_path(f)
    head = [(m - fl) for m, fl in zip(RD["mon"], fp)]
    head_b = [(m - fl) * o / 12 for m, fl, o in zip(RD["mon"], fp, RD["OUT"])]
    ex, pts = adjust_needed(RD, fp, opening(D))
    breach = [k for k, r in tor.items() if any(m < fl - 1e-9 for m, fl in zip(r["mon"], fp))]
    breach26 = [k for k, r in tor.items() if any(m < fl - 1e-9 for m, fl in zip(r["mon"][:5], fp[:5]))]
    over = [k for k in tor if max(adjust_needed(tor[k], fp, opening(tor_p[k]))[1]) > 0.5 + 1e-9]
    worst = max((max(adjust_needed(tor[k], fp, opening(tor_p[k]))[1]), k) for k in tor)
    print(f"-- {name}")
    print(hdr())
    show("floor (months)", fp, 2)
    show("central headroom (months)", head, 2)
    show("central headroom ($B)", head_b)
    show("central adjustment needed (pts)", pts, 2)
    print(f"   tornado runs breaching (any year): {len(breach)}/{len(tor)}; in PY2-6 only: {len(breach26)}: {', '.join(breach26)}")
    print(f"   tornado runs needing more than the 0.5-pt adjuster limit: {len(over)}: {', '.join(over)}")
    print(f"   worst single-input adjustment: {worst[0]:.2f} pts ({worst[1]})")

# ---------------------------------------------------------------- 3. Transition Ratio steps
print("\n=== 3. Transition Ratio steps (share of excess over Medicare still paid, PY2..PY6+)")
STEPS = {
    "Bill 80/60/40/20/0": [.8, .6, .4, .2, 0],
    "90/70/50/30/10/0 (one year slower)": [.9, .7, .5, .3, .1, 0],
    "100/75/50/25/0": [1, .75, .5, .25, 0],
    "75/50/25/0": [.75, .5, .25, 0],
    "60/40/20/0": [.6, .4, .2, 0],
    "50/25/0": [.5, .25, 0],
    "Immediate (0)": [0],
}
orig = dict(ref.REPRICE)
for name, st in STEPS.items():
    closed = {1: 0.0, **{2 + j: 1 - x for j, x in enumerate(st)}}
    ref.REPRICE[9] = ref.by_py(closed, 1.0)
    r = ref.run(ref.resolve(ALL, ovr={"reprice_path": 9}))
    print(f"{name:36s} bal 2026-30 {fmt(r['bal'][:5])} | 10-yr {r['cum'][-1]:8.1f} | min mo {min(r['mon']):5.2f} | mo 2026-31 {fmt(r['mon'][:6], 2)}")
ref.REPRICE.clear()
ref.REPRICE.update(orig)
ri = ref.run(ref.resolve(ALL, ovr={"reprice_path": 0}))
stake = [a - b for a, b in zip(ri["bal"], RD["bal"])]
print("Transition payments above Medicare (immediate minus phased balance), $B:", fmt(stake[:5]))
for f in (0.10, 0.25, 0.50):
    print(f"  TR cap that removes {f:.0%} of the excess (ILLUSTRATIVE, no provider distribution in the model): +$B {fmt([f * x for x in stake[:5]])}")

# ---------------------------------------------------------------- 4. Startup grant
print("\n=== 4. Startup grant (non-repayable, added to opening reserves)")
print(hdr())
for g in (20, 50, 100, 225):
    p = ref.resolve(ALL, ovr={"startup_amt": float(g)})
    r = ref.run(p)
    yrs1 = sum(1 for m in r["mon"] if m < 1)
    show(f"${g}B grant: reserve months", r["mon"], 2)
    show(f"${g}B grant: reserves $B", r["res"])
    print(f"{'':44s}years below 1.0 month: {yrs1}; balances 2026-30 {fmt(r['bal'][:5])} (unchanged by the grant)")

# ---------------------------------------------------------------- 7. Owner parity (marker #5, Batch 5) - SENSITIVITY, not an estimate
# Outside the Engine: added inflow only (no outlay or MOE interaction: pass-through income is not employer health spending).
# Base: SOI TY2023 Table 1.4 net income less loss, by AGI band, scaled to 2026 with the model's wage scaling and grown with
# the CBO wage index. Combined marginal rates (employer-equivalent + individual) by band are bounds, not a distribution.
print("\n=== 7. Active-owner parity SENSITIVITY (not an estimate)")
v = ref.v
SC = v("DER_WS_2026") / v("BEA_A034RC_2023")
BANDS = {  # band: (S-corp + partnership net, low combined rate, high combined rate)
    ">500k": (v("SOI_Scorporatio_>500k") + v("SOI_Partnership_>500k"), 0.2125 + 0.095, 0.2525 + 0.12),
    "200-500k": (v("SOI_Scorporatio_200k-500k") + v("SOI_Partnership_200k-500k"), 0.1058 + 0.095, 0.1725 + 0.095),
    "<200k": (v("SOI_Scorporatio_all") + v("SOI_Partnership_all") - v("SOI_Scorporatio_>500k") - v("SOI_Partnership_>500k")
              - v("SOI_Scorporatio_200k-500k") - v("SOI_Partnership_200k-500k"), 0.1058 + 0.08, 0.1058 + 0.095),
}
WIDX = ref.WIDX[1]
print("TY2023 base by band ($B):", {k: round(b[0], 1) for k, b in BANDS.items()}, "scale to 2026:", round(SC, 4))
print(f"{'active':>7s} {'in base':>8s} | {'added base 2026':>15s} | {'revenue 2026 low-high':>22s} | {'2030':>13s} | {'10-yr low-high':>17s} "
      f"| {'min months':>11s} | {'equiv. pts':>10s} | {'adjuster rate cut':>17s}")
for act in (0.3, 0.5, 0.7, 0.9):
    for inb in (0.3, 0.5, 0.7):
        out = []
        for rate_ix in (1, 2):
            base26 = sum(b[0] for b in BANDS.values()) * SC * act * (1 - inb)
            gross = sum(b[0] * b[rate_ix] for b in BANDS.values()) * SC * act * (1 - inb)
            # Parity replaces the 1% non-wage charge on active income above $400k AGI (proxy: the >$500k band, plus all of 200-500k for the high bound)
            one = 0.01 * SC * act * (1 - inb) * (BANDS[">500k"][0] + (BANDS["200-500k"][0] if rate_ix == 2 else 0))
            rev = [(gross - one) * WIDX[i] for i in range(10)]
            cum, mon = 0.0, []
            for i in range(10):
                cum += rev[i]
                mon.append((RD["res"][i] + cum) / (RD["OUT"][i] / 12))
            # Adjuster: +1 pt on both shares of the added base raises the per-point yield; same revenue needs 1/(1+d) pts.
            d = base26 * 0.02 / RPP[0]
            out.append((rev, sum(rev), min(mon), rev[0] / RPP[0], 1 - 1 / (1 + d), base26))
        lo, hi = out
        print(f"{act:7.0%} {inb:8.0%} | {lo[5]:15.1f} | {lo[0][0]:9.1f} - {hi[0][0]:9.1f} | {lo[0][4]:5.1f} - {hi[0][4]:5.1f} | "
              f"{lo[1]:7.0f} - {hi[1]:7.0f} | {lo[2]:4.2f} - {hi[2]:4.2f} | {lo[3]:4.2f}-{hi[3]:4.2f} | {lo[4]:16.1%}")

# ---------------------------------------------------------------- 9. Owner and investment-income options S0-S3 (SENSITIVITY)
# Outside the Engine. Inputs: SOI TY2023 Table 1.4 by AGI bin (working/data/soi_ty2023_t14_sources_by_agi.csv, $ thousands),
# SOI TY2023 partnership Table 5 (23pa05.xlsx) and SOI TY2017 S-corporation Table (17co24ccr.xlsx) ratios as constants below.
# Bin-average method: every return in a bin is treated as the bin average (AGI, item per return), incomes scaled to 2026 by the
# model wage factor and charged at the 2026 schedules; added income is stacked at the top of AGI. Growth: CBO wage index.
import csv as _csv
import math as _m

_D = []
with open(ref.WORK / "data" / "soi_ty2023_t14_sources_by_agi.csv") as _f:
    for _r in _csv.DictReader(_f):
        _D.append({k: (float(x) / 1e6 if k not in ("bin", "n", "p_n", "s_n") else (float(x) if k != "bin" else x)) for k, x in _r.items()})
SCF = ref.v("DER_WS_2026") / ref.v("BEA_A034RC_2023")
IND = [(ref.EXEMPT_2026, 0.08), (1e5, 0.095), (1e6, 0.12), (1e7, 0.15)]      # individual share, 2026 $
PAY = [(0.0, 0.1058), (2e5, 0.1725), (5e5, 0.2125), (1e6, 0.2525)]           # Payer share, 2026 $


def cum(x, br):
    t = 0.0
    for j, (lo, r) in enumerate(br):
        hi = br[j + 1][0] if j + 1 < len(br) else _m.inf
        if x > lo:
            t += (min(x, hi) - lo) * r
    return t


def stacked(A, b, br):
    """Charge on b stacked at the top of A (both per return, 2026 $)."""
    b = max(0.0, min(b, A)) if A > 0 else 0.0
    return cum(A, br) - cum(A - b, br)


# SOI ratios (constants opened in this session):
PT5_IND_GP, PT5_IND_LP = 110663424, 436727568          # TY2023 partnership Table 5: income allocated to individual general / limited partners ($K)
PT1_BUS = 763792093 + 110970081                          # ordinary business income + guaranteed payments ($K, Table 5 all partners)
PT1_PORT = 625515194 + 319951607 + 70928652 + 61874100 + 627053499 + 202599914 - 100622375 + 1324014   # portfolio + rental ($K)
SC17_PORT, SC17_RENT, SC17_BUS = 86532218, 10689397 + 836951, 479998493                                 # TY2017 1120S ($K)
K_P_HI = PT1_PORT / PT1_BUS                              # 2.07: all-partner separately stated / business income
K_S = (SC17_PORT + SC17_RENT) / SC17_BUS                 # 0.20
A_P_FLOOR = PT5_IND_GP / (PT5_IND_GP + PT5_IND_LP)       # 0.20: individual general partners' share (floor for 'active')

CASES = {  # low / mid / high revenue; every non-SOI value is an ASSUMPTION
    "low": dict(aS=0.5, aP=A_P_FLOOR, ovP=0.5, gross=False, pay_stack=False, kP=0.25),
    "mid": dict(aS=0.7, aP=0.4, ovP=0.25, gross=True, pay_stack=False, kP=1.0),
    "high": dict(aS=0.9, aP=0.6, ovP=0.0, gross=True, pay_stack=True, kP=K_P_HI),
}
ELAST = {"none": (0.0, 0.0, 0.0), "behav-mid": (-0.79, 0.10, 0.05), "behav-high": (-1.2, 0.25, 0.15)}
# (capital-gains realization elasticity w.r.t. tax rate [CBO WP 2012-09]; business-base loss share [ASSUMPTION]; other-NII loss share [ASSUMPTION])
BANDS9 = [("<$100k", 0, 1e5), ("$100-200k", 1e5, 2e5), ("$200-500k", 2e5, 5e5), ("$500k-1M", 5e5, 1e6), ("$1-10M", 1e6, 1e7), (">$10M", 1e7, _m.inf)]


def bin_lo(name):
    s = name.replace("$", "").replace(",", "")
    if s.startswith("No"):
        return -1.0
    return float(s.split()[0])


def tau0(A):   # current federal LTCG + NIIT + S0 1% (2026 $ approx), for the realization response
    return 0.0 if A < 1e5 else 0.15 if A < 2e5 else 0.188 if A < 5e5 else 0.248


def scen9(sid, case, el):
    """Added 2026 revenue ($B) by band for scenario sid, net of the S0 1% charge it replaces."""
    c, (eps, bus_loss, nii_loss) = CASES[case], ELAST[el]
    band = {b[0]: 0.0 for b in BANDS9}
    base_add = {"bus": 0.0, "nii": 0.0}
    for d in _D:
        if d["n"] <= 0 or bin_lo(d["bin"]) < 0:
            continue                      # no-AGI bin: no positive stacking base
        n = d["n"]
        A = d["agi"] * 1e9 / n * SCF
        Pn = (d["p_inc"] if c["gross"] else d["p_inc"] - d["p_loss"]) * SCF
        Sn = (d["s_inc"] if c["gross"] else d["s_inc"] - d["s_loss"]) * SCF
        bus = c["aS"] * Sn + c["aP"] * Pn * (1 - c["ovP"])                       # active ordinary income, $B
        rev, one = 0.0, 0.0
        if sid in ("S1", "S2", "S2b", "S3"):
            nb = max(d["s_n"] * c["aS"] + d["p_n"] * c["aP"], 1.0)
            b = bus * 1e9 / nb * (1 - bus_loss)
            r_ind = stacked(A, b, IND)
            r_pay = stacked(A, b, PAY) if c["pay_stack"] else cum(b, PAY)
            rev += nb * (r_ind + r_pay) / 1e9
            one += nb * 0.01 * max(0.0, min(b, A - 4e5)) / 1e9
            base_add["bus"] += nb * b / 1e9
            if sid == "S3":
                port = (c["kP"] * c["aP"] * Pn * (1 - c["ovP"]) + K_S * c["aS"] * Sn) * 1e9 / nb * (1 - nii_loss)
                A2 = A + 0                       # portfolio items already inside AGI; stack above the business piece
                rev += nb * (stacked(A2, b + port, IND) - stacked(A2, b, IND)
                             + ((stacked(A2, b + port, PAY) - stacked(A2, b, PAY)) if c["pay_stack"] else cum(b + port, PAY) - cum(b, PAY))) / 1e9
                one += nb * 0.01 * max(0.0, min(port, A - 4e5 - b)) / 1e9 if A - 4e5 - b > 0 else 0.0
                base_add["nii"] += nb * port / 1e9
        if sid in ("S2", "S2b"):
            cgp = (d["cgd"] + max(0.0, d["cg_gain"] - d["cg_loss"])) * SCF
            oth = (d["int"] + d["div"] + (d["rr_inc"] - d["rr_loss"]) + (d["et_inc"] - d["et_loss"])
                   + (1 - c["aS"]) * Sn + (1 - c["aP"]) * Pn) * SCF
            mr = 0.08 if A < 1e5 else 0.095 if A < 1e6 else 0.12 if A < 1e7 else 0.15
            cg_f = 1.0 if eps == 0 or tau0(A) == 0 else ((tau0(A) + mr - (0.01 if A > 4e5 else 0)) / tau0(A)) ** eps
            nii = (cgp * cg_f + max(0.0, oth) * (1 - nii_loss)) * 1e9 / n
            top = nii if sid == "S2" else max(0.0, min(nii, A - 4e5))
            # stack on top of pay AND (S1) active business income already charged
            Ab = A
            rev += n * stacked(Ab, top, IND) / 1e9
            one += n * 0.01 * max(0.0, min(nii, A - 4e5)) / 1e9      # S0 1% on NII + passive pass-through
            base_add["nii"] += n * top / 1e9
        for nm, lo, hi in BANDS9:
            if lo <= A < hi:
                band[nm] += rev - one
    return band, base_add


def path9(add26, base26, rate_share):
    rev = [add26 * WIDX[i] for i in range(10)]
    rpp = [RPP[i] + base26 * rate_share * WIDX[i] for i in range(10)]
    cum_r, cum_p, mon = 0.0, 0.0, []
    ratios = []
    for i in range(10):
        cum_r += rev[i]
        cum_p += rpp[i]
        ratios.append(cum_r / cum_p)
        mon.append((RD["res"][i] + cum_r) / (RD["OUT"][i] / 12))
    hold_path = min(ratios)                       # constant cut keeping reserves >= central path every year
    fp = floor_path(FLOORS["Bill: 0.4 PY2-6, 0.75 PY7, 1.0 PY8+"])
    lo, hi = -5.0, 10.0
    for _ in range(60):                           # largest constant cut keeping the bill floor every year
        mid = (lo + hi) / 2
        cr, ok = 0.0, True
        for i in range(10):
            cr += rev[i] - mid * rpp[i]
            ok &= (RD["res"][i] + cr) / (RD["OUT"][i] / 12) >= fp[i] - 1e-9
        lo, hi = (mid, hi) if ok else (lo, mid)
    return rev, sum(rev), min(mon), hold_path, lo


print("\n=== 9. Owner / investment-income options (SENSITIVITY, not an estimate). $B, 2026 unless noted")
print(f"SOI ratios: individual-GP share of individual partner income {A_P_FLOOR:.3f}; partnership separately-stated/business {K_P_HI:.2f}; "
      f"S-corp separately-stated/business (TY2017) {K_S:.3f}")
_, _b0 = scen9("S1", "mid", "none")
print(f"{'scenario':6s} {'case':5s} {'behavior':15s} | {'add 2026':>8s} {'2035':>7s} {'10-yr':>8s} | {'min mo':>6s} | {'cut pts: hold path':>18s} {'hold 0.4 floor':>14s} | by band 2026 ({', '.join(b[0] for b in BANDS9)})")
RES9 = {}
for sid in ("S1", "S2", "S2b", "S3"):
    for case in ("low", "mid", "high"):
        for el in ELAST:
            band, ba = scen9(sid, case, el)
            add = sum(band.values())
            # per-point yield: business base takes both shares (2 pts per 'point'), NII individual share only
            share = (2 * ba["bus"] + ba["nii"]) / max(ba["bus"] + ba["nii"], 1e-9)
            rev, tot, mmon, hold, flo = path9(add, ba["bus"] + ba["nii"], share / 100)
            RES9[(sid, case, el)] = (add, rev, tot, mmon, hold, flo, band, ba)
            print(f"{sid:6s} {case:5s} {el:15s} | {add:8.1f} {rev[-1]:7.1f} {tot:8.0f} | {mmon:6.2f} | {hold:18.2f} {flo:14.2f} | "
                  + " ".join(f"{band[b[0]]:6.1f}" for b in BANDS9))
flo0 = path9(0.0, 0.0, 0.0)[4]
print(f"S0 (central case, no change): 10-yr 1,446.0, min months {min(RD['mon']):.2f}; largest constant cut holding the 0.4 floor = {flo0:.2f} pts")
# share of S2 added liability under $200k AGI
for case in ("low", "high"):
    band = RES9[("S2", case, "none")][6]
    t = sum(band.values())
    print(f"S2 {case}: share of added liability on returns < $200k AGI = {(band['<$100k'] + band['$100-200k']) / t:.1%}")
# SOI base (not liability) share of the S2 NII base under $200k AGI, 2026 $ (mid case, no behavior)
_lo, _all = 0.0, 0.0
for d in _D:
    if d["n"] <= 0 or bin_lo(d["bin"]) < 0:
        continue
    x = (d["int"] + d["div"] + d["cgd"] + max(0.0, d["cg_gain"] - d["cg_loss"]) + d["rr_inc"] - d["rr_loss"] + d["et_inc"] - d["et_loss"]
         + 0.3 * d["s_inc"] + 0.6 * d["p_inc"])
    _all += x
    _lo += x if d["agi"] * 1e9 / d["n"] * SCF < 2e5 else 0.0
print(f"S2 NII base (mid case) on returns < $200k AGI: {_lo / _all:.1%} of the base")

# ---------------------------------------------------------------- 10. National replacement; carve-out base tier
print("\n=== 10a. NATIONAL REPLACEMENT: federal Medicaid/CHIP redirected everywhere; State share lost for non-joiners; outlays as D")
CHIP_ST = ref.v("NHEP-024") / (ref.v("NHEP-018") + ref.v("NHEP-024"))      # CHIP State share, CY2024 NHE
STSHARE = [ref.MCD[0] * (1 - ref.FED_SHARE) * ref.CIDX[i] + ref.CHIP[i] * CHIP_ST for i in range(10)]
print(f"State share of the model's Medicaid+CHIP inflow (all States): {fmt(STSHARE)}   (CHIP State share {CHIP_ST:.3f})")


def const_pts(bal, extra_base=None, rpp=RPP):
    """(a) smallest constant +pts holding the bill floor; (b) constant +pts keeping reserves >= central path. Negative = room to cut."""
    fp = floor_path(FLOORS["Bill: 0.4 PY2-6, 0.75 PY7, 1.0 PY8+"])
    gap = [b - d for b, d in zip(bal, RD["bal"])]
    cg, cp, path = 0.0, 0.0, []
    for i in range(10):
        cg += gap[i]
        cp += rpp[i]
        path.append(-cg / cp)
    lo, hi = -10.0, 10.0
    for _ in range(60):
        mid = (lo + hi) / 2
        cr, ok = 0.0, True
        for i in range(10):
            cr += bal[i] + mid * rpp[i]
            ok &= (opening(D) + cr) / (RD["OUT"][i] / 12) >= fp[i] - 1e-9
        lo, hi = (lo, mid) if ok else (mid, hi)
    return hi, max(path)


S2B = {k: RES9[("S2b", k, "none")] for k in ("low", "high")}
for s in (0, 10, 25, 50, 100):
    for lab, add in [("", None), (" + S2b low (SENSITIVITY)", "low"), (" + S2b high (SENSITIVITY)", "high")]:
        rev = S2B[add][1] if add else [0.0] * 10
        rpp = RPP
        if add:
            ba = S2B[add][7]
            sh = (2 * ba["bus"] + ba["nii"]) / max(ba["bus"] + ba["nii"], 1e-9) / 100
            rpp = [RPP[i] + (ba["bus"] + ba["nii"]) * sh * WIDX[i] for i in range(10)]
        bal = [RD["bal"][i] - s / 100 * STSHARE[i] + rev[i] for i in range(10)]
        cum, mon = 0.0, []
        for i in range(10):
            cum += bal[i]
            mon.append((opening(D) + cum) / (RD["OUT"][i] / 12))
        pf, pp = const_pts(bal, rpp=rpp)
        if not add:
            print(f"-- {s}% of State funds not joining; windfall to non-joining States $B: {fmt([s / 100 * x for x in STSHARE])}")
            print(hdr())
        show(f"Balance{lab}", bal, tot=sum(bal))
        show(f"Reserve months{lab}", mon, 2)
        print(f"{'':44s}constant pts to hold 0.4 floor: {pf:+.2f}; to hold central path: {pp:+.2f}  (negative = room to cut)")

print("\n=== 10b. Carve-out (State pays first) with the base tier, emergency delivery, State reimbursement and lost co-pays")
MB = {}
with open(ref.WORK / "data" / "carveout_base_tier_meps2024.csv") as _f:
    for _r in _csv.DictReader(_f):
        MB[_r["item"]] = float(_r["value"])
G24_26 = ref.v("NHE-152") / ref.v("NB-01")                 # PHC 2026 / PHC 2024
PHYS = 1 / ref.v("PR-25")                                  # Medicaid-to-Medicare physician fee index 0.75 -> x1.333
HOSP_HI = 100 / ref.v("PR-26")                             # base-rate basis 78% -> x1.282 (low: 1.0, net payment ~106%)
BIRTHS, MCD_BIRTH = 3628934, 0.40                          # CDC NCHS FastStats 2024; KFF: Medicaid finances 40% of births (2024)
TIDX = [t / ref.TREND[0] for t in ref.TREND]
ADM = D["admin_rate"] + D["innov_rate"]
CP_ND = 7.08 * D["copay2026"] / 71.33                      # MEPS: co-pays of non-dual Medicaid enrollees, scaled to model co-pays
TIER = {
    "low": dict(svc=(MB["preventive_visits"] + MB["primary_visits"]) * PHYS + MB["er_visits"],
                prim=MB["primary_visits"] * PHYS, emerg=0.5, hosp=1.0, st=0.50),
    "high": dict(svc=(MB["preventive_visits"] + MB["primary_visits"]) * PHYS + (MB["er_visits"] + MB["ip_via_er_nonbirth"] + MB["communicable_linked_all"]) * HOSP_HI,
                 prim=MB["primary_visits"] * PHYS, emerg=1.0, hosp=HOSP_HI, st=0.10),
}
for k, t in TIER.items():
    deliv = BIRTHS * MCD_BIRTH * t["emerg"] * MB["birth_stay_mean_usd"] * t["hosp"] / 1e9
    svc26, del26 = t["svc"] * G24_26, deliv * G24_26
    reimb26 = t["st"] * (t["prim"] * G24_26 + del26)
    net26 = (svc26 + del26) * (1 + ADM) - reimb26
    t.update(svc26=svc26, del26=del26, reimb26=reimb26, net26=net26)
    print(f"{k:5s} (100% not joining), 2026 $B: base tier {svc26:6.1f} + emergency delivery {del26:5.1f} (x{1 + ADM:.2f} admin/innovation) "
          f"- State reimbursement {reimb26:5.1f} = net HTF cost {net26:6.1f}; lost co-pays {CP_ND:4.1f}")
for s in (25, 50, 100):
    r = ref.run(ref.resolve(ALL, ovr={"nj_share": s / 100}))
    print(f"-- {s}%: earlier Case A 10-yr {r['cum'][-1]:7.1f}, min months {min(r['mon']):.2f}")
    for k, t in TIER.items():
        add_out = [s / 100 * t["net26"] * TIDX[i] for i in range(10)]
        lost_in = [s / 100 * CP_ND * ref.CIDX[i] for i in range(10)]
        bal = [r["bal"][i] - add_out[i] - lost_in[i] for i in range(10)]
        out = [r["OUT"][i] + add_out[i] for i in range(10)]
        cum, mon = 0.0, []
        for i in range(10):
            cum += bal[i]
            mon.append((opening(D) + cum) / (out[i] / 12))
        print(f"   {k:5s}: 10-yr {sum(bal):7.1f} (change {sum(bal) - r['cum'][-1]:+7.1f}); min months {min(mon):.2f}; balance 2026-30 {fmt(bal[:5])}")

# ---------------------------------------------------------------- 11. Narrow reading of §25(c)(3)(A) (author decision)
# Emergency care = ER screening and stabilization only (the admission after it is State-paid); normal §4(d) co-pays apply
# to base-tier services, so the lost-co-pay offset is dropped; State repays its FMAP share of primary care + emergency delivery.
print("\n=== 11. Carve-out, narrow emergency reading")


def narrow(er_up, comm, emerg, st):
    svc = ((MB["preventive_visits"] + MB["primary_visits"]) * PHYS + MB["er_visits"] * er_up + comm * MB["communicable_linked_all"] * er_up) * G24_26
    dlv = BIRTHS * MCD_BIRTH * emerg * MB["birth_stay_mean_usd"] * er_up / 1e9 * G24_26
    reimb = st * (MB["primary_visits"] * PHYS * G24_26 + dlv)
    return svc, dlv, reimb, (svc + dlv) * (1 + ADM) - reimb


NCASE = {"low": (1.0, 0, 0.5, 0.5), "high": (HOSP_HI, 1, 1.0, 0.1)}
for k, a in NCASE.items():
    svc, dlv, rb, net = narrow(*a)
    print(f"{k:5s} 100%, 2026 $B: base tier {svc:5.1f}  emergency delivery {dlv:5.1f}  State reimbursement {rb:4.1f}  net HTF cost {net:5.1f}")
mid = (1 + HOSP_HI) / 2, 0.5, 0.75, 0.3
print("one-at-a-time swing in 2026 net cost (100%), from a midpoint:")
for j, nm in enumerate(["ER price uplift 1.0-1.28", "communicable 0-all linked", "emergency share of deliveries 50-100%", "State share 50%-10%"]):
    lo_a, hi_a = list(mid), list(mid)
    lo_a[j], hi_a[j] = NCASE["low"][j], NCASE["high"][j]
    print(f"   {nm:40s} {narrow(*lo_a)[3]:6.1f} -> {narrow(*hi_a)[3]:6.1f}")
for s in (25, 50, 100):
    r = ref.run(ref.resolve(ALL, ovr={"nj_share": s / 100}))
    line = f"-- {s}%: Case A {r['cum'][-1]:7.1f}/{min(r['mon']):.2f}"
    for k, a in NCASE.items():
        net = narrow(*a)[3]
        add = [s / 100 * net * TIDX[i] for i in range(10)]
        bal = [r["bal"][i] - add[i] for i in range(10)]
        cum, mon = 0.0, []
        for i in range(10):
            cum += bal[i]
            mon.append((opening(D) + cum) / ((r["OUT"][i] + add[i]) / 12))
        line += f" | narrow {k}: 10-yr {sum(bal):7.1f}, min mo {min(mon):.2f}"
    print(line)
