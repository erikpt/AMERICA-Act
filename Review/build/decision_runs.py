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
