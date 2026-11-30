"""Regenerate the repo's chart PNGs from the closing-package CSV (Scenario D).

Source of truth is the CSV exported from Review/Excel/HTF_Model.xlsx (Summary sheet); no number is typed here.
Run: python make_charts.py   (needs matplotlib)
"""
import csv
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FM = os.path.join(ROOT, "Financial Modeling")
CSV = os.path.join(FM, "Staff Budget Scoring", "AMERICA_Act_staff_HTF_2026_2035.csv")

rows = list(csv.DictReader(open(CSV)))
yrs = [int(r["Year"]) for r in rows]


def col(k):
    return [float(r[k]) for r in rows]


# Same tokens as website/tailwind.config.mjs: flag red, navy, gold on white. "ink" here is the navy used for series lines.
PAL = dict(accent="#B31942", steel="#3B6BA5", gold="#C9A227", mist="#C9D3E3", slate="#55607A", ink="#002868", brick="#8A1233", muted="#55607A", rule="#D9DEE7")

# Group the 12 inflow lines into the five that a reader can tell apart.
GROUPS = [
    ("Contributions (payer, individual, self-employed, non-wage, retiree)", PAL["accent"],
     ["Payer_Share_B", "Individual_Share_B", "NonWage_1pct_B", "SECA_Parity_B", "Retiree_B"]),
    ("Medicare (HI payroll, Parts B/D, premiums)", PAL["steel"], ["HI_Payroll_B", "Medicare_BD_GenRev_B", "Premiums_Clawback_HITax_B"]),
    ("Medicaid and CHIP", PAL["gold"], ["Medicaid_CHIP_B"]),
    ("Employer MOE above payer share", PAL["mist"], ["Employer_MOE_Above_Payer_B"]),
    ("ACA credits and co-pays", PAL["slate"], ["ACA_Credits_B", "Copays_B"]),
]
grouped = [(n, c, [sum(col(k)[i] for k in ks) for i in range(len(yrs))]) for n, c, ks in GROUPS]
NOTE = "Modeled estimate (Scenario D), not an official score. Source: Review/Excel/HTF_Model.xlsx"


def foot(fig):
    fig.text(0.01, 0.01, NOTE, fontsize=7, color=PAL["muted"])


def save(fig, *paths):
    fig.tight_layout(rect=(0, 0.04, 1, 1))  # reserve a strip so the footnote never overlaps tick labels
    foot(fig)
    for p in paths:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        fig.savefig(p, dpi=150, bbox_inches="tight")
    plt.close(fig)


def stack(year, path):
    i = yrs.index(year)
    fig, ax = plt.subplots(figsize=(8, 5))
    bottom = 0
    for name, c, v in grouped:
        ax.bar([f"{year} inflows"], [v[i]], bottom=bottom, color=c, label=f"{name}: ${v[i]:,.0f}B")
        bottom += v[i]
    ax.bar([f"{year} outlays"], [col("Total_Outlays_B")[i]], color=PAL["ink"], label=f"Outlays: ${col('Total_Outlays_B')[i]:,.0f}B")
    ax.set_ylabel("$ billions, nominal")
    ax.set_title(f"HTF {year}: inflows by source vs outlays (modeled)")
    ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=1, frameon=False)
    save(fig, path)


def lines(path_list):
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(yrs, col("Total_Inflows_B"), marker="o", color=PAL["ink"], label="Total inflows")
    ax.plot(yrs, col("Total_Outlays_B"), marker="o", color=PAL["accent"], label="Total outlays (after cap)")
    ax.set_ylabel("$ billions, nominal")
    ax.set_title("HTF inflows vs outlays, 2026-2035 (modeled)")
    ax.legend(frameon=False)
    ax.grid(alpha=0.25)
    save(fig, *path_list)


def balance(path):
    bal, mon = col("Balance_B"), col("Reserve_Months")
    fig, (a, b) = plt.subplots(2, 1, figsize=(8, 6.5), sharex=True, gridspec_kw={"height_ratios": [2, 1.3]})
    a.bar(yrs, bal, color=[PAL["brick"] if x < 0 else PAL["gold"] for x in bal])
    for x, y in zip(yrs, bal):
        a.annotate(f"{y:+,.0f}", (x, y), ha="center", va="bottom" if y >= 0 else "top", fontsize=7)
    a.axhline(0, color="#333", lw=0.8)
    a.set_ylabel("Operating balance, $B")
    a.set_title("HTF operating balance and reserves (modeled)")
    b.plot(yrs, mon, marker="o", color=PAL["steel"], label="Reserves, months of outlays")
    b.step(yrs, col("Bill_Floor_Months"), where="mid", color=PAL["gold"], lw=2, label="Bill floor (§5(g)(4))")
    b.set_ylabel("Months")
    b.legend(frameon=False, fontsize=8)
    b.grid(alpha=0.25)
    save(fig, path)


def delta(path):
    cum = col("Cumulative_Balance_B")
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(yrs, cum, marker="o", color=PAL["accent"])
    ax.axhline(0, color="#333", lw=0.8)
    ax.annotate(f"${cum[-1]:,.0f}B", (yrs[-1], cum[-1]), textcoords="offset points", xytext=(-6, 8), ha="right")
    ax.set_ylabel("Cumulative balance, $B")
    ax.set_title("HTF cumulative balance, 2026-2035 (modeled)")
    ax.grid(alpha=0.25)
    save(fig, path)


def waterfall(path_list):
    i = 0
    items = [(n.split(" (")[0].replace(" above payer share", ""), v[i]) for n, _, v in grouped]
    fig, ax = plt.subplots(figsize=(9, 5))
    run = 0
    for k, (n, v) in enumerate(items):
        ax.bar(k, v, bottom=run, color=grouped[k][1])
        ax.text(k, run + v + 40, f"{v:,.0f}", ha="center", fontsize=8)
        run += v
    ax.bar(len(items), run, color=PAL["ink"])
    ax.text(len(items), run + 40, f"{run:,.0f}", ha="center", fontsize=8)
    out = col("Total_Outlays_B")[i]
    ax.bar(len(items) + 1, out, color=PAL["slate"])
    ax.text(len(items) + 1, out + 40, f"{out:,.0f}", ha="center", fontsize=8)
    ax.set_xticks(range(len(items) + 2))
    ax.set_xticklabels([n for n, _ in items] + ["Total inflows", "Total outlays"], rotation=25, ha="right", fontsize=8)
    ax.set_ylabel("$ billions, 2026")
    ax.set_title(f"2026 funding build-up: inflows by source, outlays, balance {col('Balance_B')[i]:+,.0f}B (modeled)")
    save(fig, *path_list)


def two_year(path):
    fig, ax = plt.subplots(figsize=(8, 5))
    xs = [yrs.index(2026), yrs.index(2030)]
    w = 0.35
    for k, (lab, key, c) in enumerate([("Inflows", "Total_Inflows_B", PAL["ink"]), ("Outlays", "Total_Outlays_B", PAL["accent"])]):
        v = [col(key)[j] for j in xs]
        ax.bar([a + (k - 0.5) * w for a in range(2)], v, w, color=c, label=lab)
        for a, y in enumerate(v):
            ax.text(a + (k - 0.5) * w, y + 40, f"{y:,.0f}", ha="center", fontsize=8)
    ax.set_xticks(range(2))
    ax.set_xticklabels(["2026", "2030"])
    ax.set_ylabel("$ billions, nominal")
    ax.set_title("HTF inflows vs outlays, 2026 and 2030 (modeled)")
    ax.legend(frameon=False)
    save(fig, path)


stack(2026, os.path.join(FM, "2026-2033 Fiscal Projections", "images", "UHAA_inflow_stack_2026.png"))
stack(2033, os.path.join(FM, "2026-2033 Fiscal Projections", "images", "UHAA_inflow_stack_2033.png"))
lines([os.path.join(FM, "2026-2033 Fiscal Projections", "images", "UHAA_projection_lines.png"),
       os.path.join(ROOT, "images", "UHAA_projection_lines.png")])
balance(os.path.join(FM, "Staff Budget Scoring", "images", "UHAA_staff_HTF_balance.png"))
delta(os.path.join(FM, "Staff Budget Scoring", "images", "UHAA_staff_budget_delta.png"))
waterfall([os.path.join(FM, "images", "UHAA_funding_waterfall_2026.png"), os.path.join(ROOT, "images", "UHAA_funding_waterfall_2026.png")])
two_year(os.path.join(FM, "images", "UHAA_reform_inflows_outflows.png"))
print("done")
