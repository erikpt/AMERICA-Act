"""Two-page summary for legislative staff, as HTML for Chrome to print to PDF.

Every dollar figure in the tables and charts is read from the model export
(Financial Modeling/Staff Budget Scoring/AMERICA_Act_staff_HTF_2026_2035.csv), so it cannot drift from the workbook.
The few constants typed below (contribution rates, the no-cap result, the uncertainty range, the open-decision
count) come from Review/working/public_facts.md and must be updated by hand when the bill or model changes.
"""
import csv
import datetime
from pathlib import Path

NAVY, RED, GOLD, STEEL, SLATE, INK, MUTED, RULE, TINT = "#002868", "#B31942", "#C9A227", "#3B6BA5", "#55607A", "#0F1A2E", "#55607A", "#D9DEE7", "#F3F5FA"

# From public_facts.md (round 5). Update with the model.
NO_CAP_TEN_YEAR_B = -908
RANGE_LOW_T, RANGE_HIGH_T = -17.3, 14.0
OPEN_DECISIONS = 18


def money(v, dec=0):
    return f"{'−' if v < 0 else ''}${abs(v):,.{dec}f}B"


def signed(v):
    return f"{'−' if v < 0 else '+'}{abs(v):,.0f}"


def balance_chart(years, bal):
    w, h, top, bot = 360, 150, 14, 22
    lo, hi = min(bal + [0]), max(bal)
    span = hi - lo
    y0 = top + (hi / span) * (h - top - bot)  # y of the zero line
    bw = w / len(years)
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Modeled annual HTF operating balance, billions, 2026 to 2035">']
    out.append(f'<line x1="0" x2="{w}" y1="{y0:.1f}" y2="{y0:.1f}" stroke="{INK}" stroke-width="0.8"/>')
    for i, (yr, v) in enumerate(zip(years, bal)):
        bh = abs(v) / span * (h - top - bot)
        x = i * bw + bw * 0.16
        y = y0 - bh if v >= 0 else y0
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw * 0.68:.1f}" height="{max(bh, 0.8):.1f}" fill="{RED if v < 0 else NAVY}"/>')
        ty = y - 3 if v >= 0 else y0 - 3  # negative bars hang below the axis, so keep the label above the line
        out.append(f'<text x="{x + bw * 0.34:.1f}" y="{ty:.1f}" font-size="7.5" text-anchor="middle" fill="{INK}">{signed(v)}</text>')
        out.append(f'<text x="{x + bw * 0.34:.1f}" y="{h - 8}" font-size="7.5" text-anchor="middle" fill="{MUTED}">{yr}</text>')
    out.append("</svg>")
    return "".join(out)


def reserve_chart(years, months, floor):
    w, h, top, bot = 360, 120, 10, 20
    hi = max(months + [1.0]) * 1.08
    X = lambda i: (i + 0.5) * w / len(years)
    Y = lambda v: top + (1 - v / hi) * (h - top - bot)
    pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(months))
    fl = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(floor))
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Reserves in months of outlays against the bill floor">']
    out.append(f'<line x1="0" x2="{w}" y1="{Y(1.0):.1f}" y2="{Y(1.0):.1f}" stroke="{MUTED}" stroke-width="0.7" stroke-dasharray="3 3"/>')
    out.append(f'<text x="2" y="{Y(1.0) - 3:.1f}" font-size="7" fill="{MUTED}">one month</text>')
    out.append(f'<polyline points="{fl}" fill="none" stroke="{GOLD}" stroke-width="2"/>')
    out.append(f'<polyline points="{pts}" fill="none" stroke="{NAVY}" stroke-width="2"/>')
    for i, (yr, v) in enumerate(zip(years, months)):
        out.append(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="2.2" fill="{NAVY}"/>')
        out.append(f'<text x="{X(i):.1f}" y="{h - 6}" font-size="7.5" text-anchor="middle" fill="{MUTED}">{yr}</text>')
    out.append(f'<text x="{X(0) + 4:.1f}" y="{Y(months[0]) + 11:.1f}" font-size="7.5" fill="{NAVY}">{months[0]:.2f}</text>')
    out.append(f'<text x="{X(len(years) - 1) - 4:.1f}" y="{Y(months[-1]) - 5:.1f}" font-size="7.5" text-anchor="end" fill="{NAVY}">{months[-1]:.2f}</text>')
    out.append("</svg>")
    return "".join(out)


def stacked_bar(parts):
    total = sum(v for _, _, v in parts)
    segs = "".join(f'<div style="width:{v / total * 100:.2f}%;background:{c}"></div>' for _, c, v in parts)
    legend = "".join(
        f'<div class="lg"><i style="background:{c}"></i><span>{n}</span><b>{money(v)} · {v / total * 100:.0f}%</b></div>' for n, c, v in parts
    )
    return f'<div class="stack">{segs}</div><div class="legend">{legend}</div>'


def build_html(csv_path: Path, logo_uri: str, commit: str) -> str:
    rows = list(csv.DictReader(open(csv_path)))
    f = lambda k: [float(r[k]) for r in rows]
    years = [int(r["Year"]) for r in rows]
    bal, infl, outl, months, floor = f("Balance_B"), f("Total_Inflows_B"), f("Total_Outlays_B"), f("Reserve_Months"), f("Bill_Floor_Months")
    cum = sum(bal)
    cap_cut = abs(sum(f("Cap_Reduction_B")))
    py2_6 = months[:5]  # 2026-2030 = Plan Years 2-6
    g = lambda *ks: sum(sum(f(k)[0:1]) for k in ks)  # 2026 values
    contrib = g("Payer_Share_B", "Individual_Share_B", "NonWage_1pct_B", "SECA_Parity_B", "Retiree_B")
    medicare = g("HI_Payroll_B", "Medicare_BD_GenRev_B", "Premiums_Clawback_HITax_B")
    parts = [
        ("Contributions on pay and retirement income", RED, contrib),
        ("Medicare realignment", NAVY, medicare),
        ("Medicaid and CHIP", GOLD, g("Medicaid_CHIP_B")),
        ("Employer MOE floor", STEEL, g("Employer_MOE_Above_Payer_B")),
        ("ACA credits and co-pays", SLATE, g("ACA_Credits_B", "Copays_B")),
    ]
    pick = [0, 1, 2, 4, 9]
    table = "".join(
        f"<tr><td>{years[i]}</td><td>{infl[i]:,.0f}</td><td>{outl[i]:,.0f}</td><td><b>{signed(bal[i])}</b></td><td>{months[i]:.2f}</td></tr>" for i in pick
    ) + f"<tr class='tot'><td>10-year</td><td>{sum(infl):,.0f}</td><td>{sum(outl):,.0f}</td><td><b>{signed(cum)}</b></td><td></td></tr>"
    today = datetime.date.today().isoformat()

    css = f"""
@page {{ size: Letter; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font: 8.6pt/1.38 'Helvetica Neue', Helvetica, Arial, sans-serif; color: {INK}; }}
.page {{ width: 8.5in; height: 11in; padding: 0.42in 0.5in 0.38in; page-break-after: always; overflow: hidden; position: relative; }}
.page:last-child {{ page-break-after: auto; }}
h1, h2, h3 {{ font-family: Georgia, 'Times New Roman', serif; color: {NAVY}; margin: 0; }}
h1 {{ font-size: 19pt; line-height: 1.15; }}
h2 {{ font-size: 11pt; border-bottom: 1.5px solid {RED}; padding-bottom: 2px; margin: 12px 0 6px; }}
p {{ margin: 0 0 5px; }} ul {{ margin: 0; padding-left: 14px; }} li {{ margin-bottom: 3px; }}
.top {{ display: flex; justify-content: space-between; align-items: center; border-bottom: 4px solid {NAVY}; padding-bottom: 8px; position: relative; }}
.top:after {{ content: ''; position: absolute; left: 0; right: 0; bottom: -4px; height: 2px; background: {RED}; }}
.top img {{ height: 34px; }} .tag {{ text-align: right; font-size: 7.5pt; color: {MUTED}; line-height: 1.35; }} .tag b {{ color: {NAVY}; letter-spacing: .08em; font-size: 8pt; }}
.lede {{ margin: 12px 0 8px; }} .lede p {{ font-size: 9.6pt; color: {SLATE}; margin-top: 4px; }}
.kpis {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin: 8px 0 4px; }}
.kpi {{ background: {TINT}; border-top: 3px solid {NAVY}; padding: 6px 8px; }} .kpi.r {{ border-color: {RED}; }} .kpi.g {{ border-color: {GOLD}; }}
.kpi b {{ display: block; font: 700 16pt Georgia, serif; color: {NAVY}; line-height: 1.1; }} .kpi.r b {{ color: {RED}; }} .kpi span {{ font-size: 7.4pt; color: {SLATE}; }}
.cols {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }}
.stack {{ display: flex; height: 16px; margin: 4px 0 6px; }} .legend .lg {{ display: grid; grid-template-columns: 10px 1fr auto; gap: 6px; align-items: center; font-size: 8pt; margin-bottom: 2px; }}
.lg i {{ width: 9px; height: 9px; display: block; }}
table {{ border-collapse: collapse; width: 100%; font-size: 8pt; }} th {{ background: {NAVY}; color: #fff; text-align: left; padding: 3px 5px; font-weight: 600; }}
td {{ padding: 3px 5px; border-bottom: 1px solid {RULE}; vertical-align: top; }} tr.tot td {{ border-top: 1.5px solid {NAVY}; }}
.note {{ background: {TINT}; border-left: 4px solid {RED}; padding: 6px 9px; margin: 8px 0; font-size: 8.2pt; }}
.steps {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; }} .step {{ border-top: 3px solid {GOLD}; padding-top: 4px; font-size: 7.9pt; }} .step b {{ color: {NAVY}; display: block; }}
.foot {{ position: absolute; left: 0.5in; right: 0.5in; bottom: 0.3in; border-top: 1px solid {RULE}; padding-top: 4px; font-size: 7pt; color: {MUTED}; display: flex; justify-content: space-between; }}
"""
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><title>AMERICA Act: Summary for Legislative Staff</title><style>{css}</style><body>
<section class="page">
  <div class="top"><img src="{logo_uri}" alt="AMERICA Act"><div class="tag"><b>SUMMARY FOR LEGISLATIVE STAFF</b><br>Review draft · {today} · commit {commit}</div></div>
  <div class="lede"><h1>A hybrid single-payer bill, financed by contributions on gross pay</h1>
  <p>Essential care for every citizen and lawful resident through a Healthcare Trust Fund (HTF), with a hard cap on total outlays, supplemental private coverage, and phased transitions. Draft legislation for public discussion.</p></div>
  <div class="kpis">
    <div class="kpi"><b>{signed(cum / 1000).replace(',', '')[:1]}${abs(cum) / 1000:.2f}T</b><span>modeled 10-year HTF balance, 2026–2035</span></div>
    <div class="kpi r"><b>{money(bal[0])}</b><span>2026 balance, the only deficit year; covered by a $20B startup appropriation and HI reserves</span></div>
    <div class="kpi g"><b>{min(py2_6):.2f}–{max(py2_6):.2f}</b><span>months of outlays in reserve, Plan Years 2–6 (floor in bill: 0.4)</span></div>
    <div class="kpi"><b>${cap_cut / 1000:.1f}T</b><span>provider updates trimmed by the Aggregate Outlay Cap, all from 2030 on</span></div>
  </div>
  <div class="cols">
    <div>
      <h2>What the bill does</h2>
      <ul>
        <li><b>Covers essential services</b> (Medicare benefits as the base, plus pediatric, maternity, dental, hearing, vision and long-term care on a schedule) for all citizens and lawful residents.</li>
        <li><b>Keeps choice:</b> no networks, no prior authorization for essentials, supplemental private plans and HSAs for everything else.</li>
        <li><b>Caps spending:</b> an Aggregate Outlay Cap, Sector Targets, all-payer hospital budgets at Core CPI + 0.5 points, site-neutral payment, and an administrative cap of 7%.</li>
        <li><b>Drugs:</b> HTF negotiation, the HTF pays pharmacies directly with no PBM for covered drugs, e-prescribing, and a manufacturer payback if drug spending overshoots its target.</li>
        <li><b>Protects patients:</b> co-pays scaled to income with a 5% annual cap; $0 preventive care; no co-pay for up to 10 chronic conditions from Plan Year 3; no deposits; a free NHP Card, never required in an emergency.</li>
      </ul>
      <h2>Contribution schedules (gross pay, W-2 and 1099 alike)</h2>
      <table><tr><th>Payer share (employer or payer)</th><th>Individual share</th></tr>
      <tr><td>10.58% to $200k<br>17.25% to $500k<br>21.25% to $1M<br>25.25% above<br><i>about 11.9% effective</i></td><td>0% to 105% of poverty (~$16,758)<br>8% to $100k · 9.5% to $1M<br>12% to $10M · 15% above<br><i>about 6.9% effective</i></td></tr></table>
      <p style="margin-top:5px;font-size:7.8pt;color:{SLATE}">Marginal brackets, no cliffs, no AGI. 401(k)-type deferrals are excluded. Self-employed with no payer pay both shares. Retirees pay on pensions and IRA/401(k) distributions (6% to $100k, then the individual schedule), capped at 10% of Social Security benefits for recipients; Social Security itself is not taxed.</p>
    </div>
    <div>
      <h2>How it is paid for (2026, modeled)</h2>
      {stacked_bar(parts)}
      <ul style="margin-top:6px">
        <li><b>Medicare realignment:</b> HI payroll and Parts B/D general revenue redirected to the HTF; beneficiary premiums phase out by Plan Year 6.</li>
        <li><b>Medicaid/CHIP:</b> federal and State dollars through voluntary State Participation Compacts. A State shortfall triggers an automatic contribution adjustment, not a general-fund backfill.</li>
        <li><b>Employer MOE floor</b> (provisional): a payer owes the greater of its payer share or a declining share of prior health spending (100/90/75/50/25/0% over Plan Years 2–7); credited, not stacked.</li>
      </ul>
      <h2>Safeguards</h2>
      <ul>
        <li><b>Automatic adjusters:</b> a projected deficit above 3% of outlays raises rates by up to 0.5 point; reserve floor of 0.4 month rising to one month by Plan Year 8.</li>
        <li><b>Budget treatment:</b> off-budget, with a unified-budget display, public quarterly data, a Senate point of order against measures that add to HTF deficits, and annual GAO audits.</li>
        <li><b>Backstop:</b> a repaid Treasury advance of up to one month of outlays; no open-ended general-fund guarantee.</li>
        <li><b>Anti-raiding:</b> a separate companion joint resolution, not the bill, carries the constitutional protection.</li>
      </ul>
    </div>
  </div>
  <div class="foot"><span>Modeled estimates from public data (CBO, CMS, SSA, IRS, BEA). Not an official or independent score.</span><span>Page 1 of 2</span></div>
</section>
<section class="page">
  <div class="top"><img src="{logo_uri}" alt="AMERICA Act"><div class="tag"><b>THE MODELED NUMBERS</b><br>2026 = Plan Year 2, the first full-scope year</div></div>
  <div class="cols" style="margin-top:12px">
    <div><h2 style="margin-top:0">Annual HTF balance, $B</h2>{balance_chart(years, bal)}</div>
    <div><h2 style="margin-top:0">Central case, $B nominal</h2>
      <table><tr><th>Year</th><th>Inflows</th><th>Outlays</th><th>Balance</th><th>Reserve (months)</th></tr>{table}</table>
      <h2>Reserves, months of outlays</h2>{reserve_chart(years, months, floor)}
      <p style="font-size:7.4pt;color:{MUTED};margin-top:2px"><span style="color:{NAVY}">━</span> modeled reserves &nbsp; <span style="color:{GOLD}">━</span> floor in the bill (§5(g)(4))</p></div>
  </div>
  <div class="note"><b>Read this honestly.</b> These are the author's modeled estimates, not an official or independent score. The result <b>depends on the Aggregate Outlay Cap being enforced</b>: without it the ten-year balance is about {money(NO_CAP_TEN_YEAR_B)}. The plausible range is very wide, −${abs(RANGE_LOW_T):.1f}T to +${RANGE_HIGH_T:.1f}T over ten years. The balance is thin in 2029–2030 ({signed(bal[3])}B, {signed(bal[4])}B), and reserves stay below a flat one-month standard until 2032. Several inputs are analyst assumptions, not sourced figures; the workbooks mark each one.</div>
  <div class="cols">
    <div>
      <h2>Largest uncertainties</h2>
      <ul>
        <li>Repricing and induced demand when payment moves toward Medicare-level rates.</li>
        <li>How much of the employer maintenance-of-effort floor is actually collected.</li>
        <li>Whether States join the Compacts. The model assumes all do; a non-participation case has not yet been run.</li>
        <li>Savings realization from hospital budgets, drug pricing and administrative simplification.</li>
        <li>Not modeled: the drug payback, PBM and e-prescribing savings, and Sector Target reallocation (all upside or reallocation).</li>
      </ul>
    </div>
    <div>
      <h2>Open decisions for sponsors</h2>
      <p>{OPEN_DECISIONS} items are marked DECISION NEEDED in the bill. The most consequential:</p>
      <ul>
        <li>Medicaid base: historical State spending or a uniform per-resident amount.</li>
        <li>How employers are assigned to Plan Years 2–5.</li>
        <li>Whether to bar common ownership of a PBM and a pharmacy, insurer or manufacturer.</li>
        <li>Drug payback thresholds and the early reserve-floor path.</li>
        <li>Employer MOE design, still provisional.</li>
      </ul>
    </div>
  </div>
  <h2>Transition</h2>
  <div class="steps">
    <div class="step"><b>Plan Year 1</b>Stand up the HTF and National Health Portal; publish fee schedules; pilot hospital budgets. No contributions, no coverage changes.</div>
    <div class="step"><b>Plan Year 2</b>Medicare consolidates into the HTF; contributions begin; national global budgets; Employer MOE floor at 100%.</div>
    <div class="step"><b>Plan Years 3–4</b>Medicaid/CHIP and exchange cohorts join; dental, hearing and vision (Year 3), long-term care (Year 4).</div>
    <div class="step"><b>Plan Years 2–7</b>Private insurance for essentials phases out cohort by cohort; Medicare premiums and retiree contribution phase over Years 2–6; MOE floor ends in Year 7.</div>
  </div>
  <h2>Where to find the rest</h2>
  <p>Bill text (PDF), the Excel model and its sourced inputs, and the plain-language voter guide are at <b>americaact.com/resources</b>; the Markdown bill and the companion joint resolution are in the key-files zip there. Source and issue tracker: <b>github.com/erikpt/AMERICA-Act</b>.</p>
  <div class="foot"><span>Modeled estimates from public data (CBO, CMS, SSA, IRS, BEA). Not an official or independent score.</span><span>Page 2 of 2</span></div>
</section></body></html>"""
