# Adversarial audit: HTF_Model.xlsx / Sourced_Inputs.xlsx

Auditor's independent review, 2026-11-29. $ billions, calendar years. "Workbook" = `Review/Excel/HTF_Model.xlsx`.
All recomputation used my own code on copies in the session scratch directory (`.../scratchpad/audit/`: `mymodel.py`, `blockcheck.py`, `recalc.py`, `flips.py`, `bridge.py`, `exper.py`, `central.py`). `reference_model.py` was read but not imported. No deliverable or repo file was modified.

## Bottom line

- **The spreadsheet arithmetic is clean.** My independent model reproduces all 54 Engine blocks (5 series x 10 years) to 1.4e-10; a forced LibreOffice recalculation changes zero cached cells in either workbook; all 13 flags do what they claim; the repo replica ties to the repo CSV.
- **The headline is not.** The Summary's spread (D = +$234B / +$7.5T vs C = -$424B / -$3.7T) is driven by one legal reading (MOE), and both poles are extreme: D ignores the bill's credit sentence; C zeroes the MOE by ignoring the "greater of prior-year health spend" prong. On top of that there are six modeling choices worth >$50B/yr each, pulling in both directions, that the Assumptions sheet either does not list or mislabels as "per bill".
- **My corrected central case: 2026 balance about -$20B (range -$220B to +$70B); 10-year cumulative about -$1.6T (range -$4.0T to about -$0.3T).** Reserves fall below the one-month floor in 2026 and go negative within the window unless the §5(g) adjusters fire. Neither the repo's "+$62B, solvent throughout" nor the workbook's "-$424B as written" survives.

---

## 1. Formula audit (what I checked and what I found)

| Test | Result |
|---|---|
| Independent Python model from Inputs sheet raw values + Scenarios flag rows only; all 54 scenarios x IN/OUT/bal/cum/months x 10 yr | max abs diff 1.4e-10 |
| 2026 / 2030 / 10-yr for A..H | A 61.53 / 477.13 / 5,139.7; B 154.12 / 1,113.27 / 9,912.1; C -424.34 / -303.69 / -3,709.3; D 234.50 / 808.38 / 7,458.0; E -753.78 / -594.71 / -6,849.7; F 815.27 / 1,692.81 / 16,287.8; G 454.53 / 1,086.28 / 10,331.3; H 234.50 / 784.37 / 9,292.1 — all equal the Summary |
| Block-to-block formula consistency (every Engine block vs block A with row offset 56 and Scenarios column shifted) | 0 mismatches in 54 blocks |
| Within-block copy-across (cols E..L vs D) | 0 inconsistencies; col C differs only in the 4 intended seed rows (cap index, surge, CHEF rate, cumulative) |
| Scenarios: each parameter row points at its own Inputs row and the flag row equal to Inputs "Bridge group" | all 34 OK |
| Forced recalculation (strip cache with openpyxl, recalc in LibreOffice, diff every cell) | 0 cells differ, both workbooks |
| Flag flips on a copy (D with each of g1..g13 flipped, plus bound=+1/gm=0), recalculated in LibreOffice, compared with my model | all 14 match to the cent; every flag moves the result |
| Summary selector set to "D" on a copy | returns D's rows |
| Circularity | none (CHEF gate uses prior-year months; surge uses prior-year inflows) |
| Units | $B throughout; rates as fractions; ledger % divided by 100 at the Inputs layer; no $M/$B slips found |
| Phase-in tables vs §7(a)(6) | admin 30/60/90/120/150; drug 15/30/55/80; site 0/10/20/40/60; global 0/30/50/70/90 (as shares). Matches milestones; interpolation is the builders' |
| LibreOffice-only functions / hidden sheets / defined names | none; functions used are IF, MIN, MAX, AVERAGE, AND, CHOOSE, SUM, ABS, INDEX, MATCH, IFERROR, RANK, TEXT, SUMPRODUCT, COUNT, COUNTIF, ISERROR |

Findings from this section are A-13, A-14, A-19, A-20, A-21 below. None changes a number by itself.

---

## 2. Findings

Effects are on the operating balance; "+" means correcting the item raises the balance. Unless stated, sizes are from my model applied to Scenario C or D as indicated.

### A-01 — Both MOE poles are extreme; the Summary has no central MOE case
- **Severity:** Blocker (it is 139% of the 2026 spread and 150% of the 10-year spread between C and D).
- **Location:** Engine row "x.moe" (`=IF(stack=1, moeg, MAX(0, moeg - er))`); Inputs!A39; Scenarios g13; Bridge step 13; Assumptions #17.
- **What is wrong:**
  1. Scenario D (and the repo) add 5% -> 7.5% of payroll on top of a 10.6% employer payroll contribution. That requires reading the sentence "Credits avoid double-payment against employer AMERICA Act payroll liability" (§5(a)(5)(A)) out of the bill, and contradicts §3(11) (MOE "replaces prior employer premium spending") and the "(doubled)" label on the employer schedule. D is the aggressive pole, yet the Summary labels it "Sourced central".
  2. Scenario C credits in aggregate and uses only prong (i) (7.5% of payroll). Because the lowest employer bracket is 9.33% > 7.5%, prong (i) is fully credited for every employer, so aggregate vs per-employer does not matter there — that part is right. But the bill says "the **greater of** (i) 7.5% of payroll or (ii) the employer's inflation-adjusted prior-year spending on employee health benefits". For any employer whose health spend exceeds its payroll contribution, a residual remains after the credit. C sets it to exactly 0. Assumptions #17 acknowledges the prong only "under the additive reading"; it also applies under the credited reading.
  3. The gross MOE in D is also understated on its own terms: sum over employers of max(7.5% x payroll, health spend) is at least the ledger's own $1,209B of employer ESI contributions in 2026 (DER_ER_ESI_2026 = 8.99% of wages), not 5% x wages = $672B.
- **Evidence:** CMS NHE projections Table 16, 2026: employer contributions to private health insurance premiums 865 (private business) + 56 (federal) + 288 (state and local) = 1,209 (read from the file by a verification pass; agrees with ledger). State and local governments pay $288B against a wage bill on which 9.33% would yield roughly half that; many lower-wage private employers that offer coverage pay more than 10% of payroll (KFF 2026 employer share $8,132 single / $20,832 family, ledger rows KFF_ER_*).
- **Size:** my rough estimate of the per-employer residual is **$150–250B in 2026** (state/local roughly $150B, federal roughly $25B, private roughly $50–100B). This is an estimate, not a sourced number: I did not obtain government wage bills or a firm-level distribution. Each $100B of residual is +$98B in 2026 and +$1,256B over 10 years on C.
- **Fix:** replace the binary switch with three cases: additive (upper bound), credited with zero residual (lower bound), credited per employer with a prong-(ii) residual parameter (central, ranged). Stop calling D "central".

### A-02 — "Bill as written (strict)" is strict on one clause only
- **Severity:** Blocker (label misleads; sign of C's result is not robust to reading the rest of the bill equally strictly).
- **Location:** Scenarios!E5:E6; Summary!A7; Bridge title.
- **What is wrong:** C takes the adverse reading of the MOE credit but, elsewhere, readings the bill text does not support or that favor/penalize the balance:
  - carve-outs added on top of outlays although the bill says "within the HTF outlay cap (no increase in total outlays)" (A-03);
  - Medicaid MOE grown at the CMS current-law trend although §5(a)(4) says "equal to pre-Act levels, with state contributions indexed to Core CPI" (A-07);
  - ACA subsidies not redirected although §16(c) redirects them (A-05);
  - the whole of personal health care treated as Essential Services (A-04);
  - 2026 treated as a full steady-state operating year although §7(a) puts MOE, the Medicare consolidation and global budgets in Year 2 and §12 starts funding in FY2027 (A-12).
- **Size:** see individual findings; net of those items C moves from -$424B to roughly -$220B in 2026 before any MOE residual.
- **Fix:** rename C ("MOE credited, zero residual"), and present a central case built clause by clause.

### A-03 — Carve-outs are added on top of outlays, contrary to the bill text
- **Severity:** Major (10-year). Minor in 2026.
- **Location:** Engine rows chefr/chef/aff/wrk and `OUT = pre + chef + aff + wrk`; Bridge step 12 "Carve-outs per bill"; Assumptions #16 (bias labelled "Neutral").
- **What is wrong:** §14(e)(2): CHEF "is funded **within the HTF outlay cap (no increase in total outlays)**: 2% ... in Plan Year 2; **up to** 3% ... **up to** 4%". §4(b)(8): credits "administered within HTF outlay caps not to exceed 0.2%". §21(b)(2): "funded within HTF outlay caps up to 0.2%". The workbook adds all three as extra spending and at their ceilings. The step is titled "per bill"; it is the opposite of the bill's stated accounting. One can argue that money spent on CHEF must displace services or raise outlays, but that is a judgment against the text and biases the balance down; it is not "Neutral".
- **Size:** D: +$20.7B (2026), +$2,380B (10-yr). C: +$20.7B (2026), +$1,394B (10-yr). (Matches Bridge step 12 and Variance row 23.)
- **Fix:** default carve-outs to "inside outlays"; offer "additive" as a sensitivity; relabel.

### A-04 — Outlay base treats all personal health care as Essential Services
- **Severity:** Major.
- **Location:** Inputs!C85 (`phc_trend` = NHE x PHC share - VA/DoD/IHS); Inputs!A20; Variance row 10 ("Matches PHC share").
- **What is wrong:** §3(2) defines Essential Services as "initially based on those covered under Medicare as of 2026" plus listed additions (basic dental, hearing, vision, LTSS). PHC includes "Other non-durable medical products" (over-the-counter medicines and sundries), which no payer covers and which are almost entirely out-of-pocket. It also includes non-basic dental, non-medically-necessary eyewear and nursing-home room and board, whose coverage is at best partial.
- **Evidence:** CMS `NHE60-34.csv` (nhe-historical-projections-data.zip), 2026 projected: other non-durable medical products 144.4, of which out-of-pocket 138.1. Other 2026 OOP lines: dental 80.1, durable medical equipment 40.5, nursing care facilities 55.6 (read from the file by a verification pass).
- **Size:** removing only the OTC out-of-pocket line: **+$137B (2026), about +$1.8T (10-yr)** on either C or D. Part of the other three lines would add to this; I did not size them.
- **Fix:** subtract OOP non-durables from the base; add a ranged "non-covered share" for dental/DME/nursing-home OOP.

### A-05 — ACA premium tax credits are redirected by §16(c) but omitted from inflows
- **Severity:** Major.
- **Location:** Engine inflow rows; Inputs!C205 (`cbo_ptc26` = 112.3 is loaded but used only in the federal-view note).
- **What is wrong:** §16(c): "Federal Medicaid, **ACA subsidies**, and related flows are redirected to HTF". The workbook has no inflow line for it and Assumptions does not list the omission.
- **Evidence:** CBO Feb 2026 baseline, `annual_fy_2026-02.csv`, `proj_mand_premium_tax_credits` FY2026 = 112.336 (read from the CSV).
- **Size:** +$110B (2026), about +$1.2T (10-yr) if held flat in real terms (my assumption; I did not pull CBO's out-year PTC path).
- **Fix:** add the line with CBO's path. Note the "for participating states" qualifier.

### A-06 — Payroll growth uses HI tax-income growth, about 1 point a year above CBO's wage path
- **Severity:** Major (10-year only; 2026 unaffected).
- **Location:** Inputs!C91:L91 (`widx_src`); Assumptions #18 (says "~0.1pp/yr").
- **What is wrong:** the wage index is the growth of Trustees HI payroll-tax income: 419.6 -> 644.2, index 1.535 by 2035 (4.9%/yr). CBO's Feb 2026 wages-and-salaries path is 13,551.9 -> 19,121.2, index 1.411 (3.9%/yr). The model mixes Trustees wage growth with CBO Core CPI, and the proxy also carries Additional Medicare Tax bracket creep. The base it scales (employer + employee payroll, non-wage, SECA, and MOE) is the largest line in the model.
- **Evidence:** CBO `calendar_2026-02.csv`, variable `wages_and_salaries`: 2026 13,551.9; 2030 15,912.1; 2035 19,121.2. Trustees 2026 Table III.B4 payroll taxes 419.6 / 512.7 / 644.2 (both read from source).
- **Size:** using the CBO index: D **-$2,053B** over 10 years (2030 balance 808 -> 642); C **-$1,464B**. OMB's path (21,951 in 2035) would go the other way; it is an administration forecast.
- **Fix:** index the wage base to CBO wages and salaries; keep HI income as its own line.

### A-07 — Medicaid MOE grows at the CMS current-law trend; the bill indexes it to Core CPI
- **Severity:** Major (10-year, in a "strict" scenario); Minor on a moderate reading.
- **Location:** Engine row "x.mcd" (`Inputs!C86 + chip_incl x Inputs!C81`); Assumptions #21 (covers state opt-out only).
- **What is wrong:** §5(a)(4): redirected "on a maintenance-of-effort basis **equal to pre-Act levels**, with state contributions indexed to Core CPI and adjusted for enrollment". The workbook uses NHE projected Medicaid + CHIP: 1,095 -> 1,665.5 (4.8%/yr) versus Core CPI of about 2.3%.
- **Size:** strict (all of it at Core CPI): -$1,140B over 10 years. Moderate (state 35% share at CPI + 0.5% enrollment, federal at trend; the 35% split and 0.5% are my assumptions): -$298B.
- **Fix:** split federal/state; index the state share per the bill; state the federal rule assumed.

### A-08 — Provider-side admin savings and global-budget savings are double counted with repricing
- **Severity:** Major (10-year).
- **Location:** Inputs!E23 (`ss_admin` = 88.8), Inputs!E27 (`ss_global` = 48.8), Engine rows sa/sg; Assumptions #7 (labelled "Conservative") and #9.
- **What is wrong:** with repricing ON the HTF pays administered prices at 100% of Medicare. A fall in providers' billing costs then lowers providers' costs, not HTF outlays, unless rates are cut below Medicare. Deducting $88.8B of "provider-side" admin savings from outlays on top of an 8.1% repricing cut counts the same dollars twice. The global-budget central (48.8) averages a scale-up that applies Maryland's Medicare hospital effect to all payers after those payers have already been cut to Medicare rates; the builders flag this overlap as "NOT removed (aggressive)" but leave it in the central case.
- **Size:** setting provider admin savings to 0 and global budgets to the Medicare-only scale-up (20.9) when repricing is on: about -$19B (2026), about -$140B/yr by 2030, roughly **-$1.2T over 10 years** (C: admin line 935 + global difference about 285, times add-ons).
- **Fix:** when `reprice_on = 1`, zero the provider admin line and use the Medicare-only global-budget figure, as is already done for site-neutral.

### A-09 — Admin operations at 6% is near the adverse bound and is the third-largest swing
- **Severity:** Major (judgment, biases down).
- **Location:** Inputs!E30 (`admin_rate` central 0.06; low 0.015; high 0.07); Assumptions #13 ("Neutral").
- **What is wrong:** the central sits 4.5 points above the low bound and 1 point below the cap. The bill's 7% is a ceiling. CBO's single-payer work assumes about 1.5–1.8%; the ledger's own note says the $150B admin claim "holds only if the model ... cuts its own 6% load toward 2–3%". The savings netting (A-10) is then computed against this same 6%, so the choice suppresses both sides.
- **Size:** at 4%: +$95B (2026), +$1.2T (10-yr). At 3%: +$143B, +$1.8T. At 1.5%: +$214B, +$2.7T.
- **Fix:** central 3–4% with 1.5% / 7% bounds, or show two centrals.

### A-10 — Admin-savings netting uses a repo-based constant in sourced scenarios
- **Severity:** Minor.
- **Location:** Inputs!C140 (`ad23` = 300.9 = 6% x 85% x $5.9T) inside Inputs!D23:F23.
- **What is wrong:** the "payer pool" (372.1 - 300.9 = 71.2) uses the repo's base while sourced scenarios carry an admin load of about $285B (6% x 4,745). 372.1 is also a 2024 figure set against 2026 loads (2026 projected: net cost 376.9 + government administration 72.9 = 449.8).
- **Size:** -$3.5B (2026), about -$190B (10-yr) using the actual load; using 2026 payer-side totals would move it the other way. Moot if A-08 is accepted.
- **Fix:** compute the pool from the scenario's own admin outlay and same-year NHE.

### A-11 — Fourteen "raw ledger values" on Inputs are judgment ranges, not ledger values
- **Severity:** Major (misleading provenance; drives Bridge step 8, -$114B / -$2.6T).
- **Location:** Inputs rows 119–122, 136, 138, 141–142, 145–150; Inputs!A3 ("Every blue number below is a raw ledger value (with ID) ...").
- **What is wrong:** the values do not equal the ledger rows they cite: `adm_lo` 70 cites AD-22 (372.1); `adm_hi` 250 cites AD-19 (265.0); `drug_lo/hi` 20/60 cite DS-23 (45.6); `site_lo/hi` 20/60 and `sitep_lo/hi` 15/25 cite DS-40 (63.8); `urban_admin` 6 cites AD-28 (-209.5); `ad35_lo` 2 cites AD-35 (9.3); exemptions 1.03 / 2.0 and non-wage 20.3 / 25.1 come from notes text. The "evidence midpoints" are midpoints of "defensible ranges" written in `inputs_prices_savings_notes.md`. Column I discloses this row by row, but the sheet banner and the step name "Savings at evidence midpoints" do not.
- **Fix:** move these to a separately labelled "judgment ranges" block; rename the step.

### A-12 — Timeline: Year-2 revenue against Year-1 savings in "2026"
- **Severity:** Major (disclosed in Assumptions #1, but it shapes every 2026 headline).
- **Location:** Inputs!C43, C99:L99 (MOE path), C101:L104 (phase paths).
- **What is wrong:** 2026 carries the bill's Year-2 MOE rate, Year-2 Medicare consolidation, full repricing and full induced demand, but Plan-Year-1 savings milestones. If 2026 is treated as Year 2 consistently, savings phase one year further.
- **Size:** +$48B (2026), +$200B (10-yr) on either C or D. If 2026 is Year 1 as §7(a) describes it, there is no MOE, no Medicare redirection and no global budgets and the model's 2026 column does not describe any year of the bill.
- **Fix:** pick one calendar; label the first column as the bill's Year 2.

### A-13 — Scenario H silently freezes savings at Plan-Year-1 levels
- **Severity:** Minor (disclosed in Assumptions #3, not on the Summary).
- **Location:** Engine rows sa/sd/ss/sg: `IF(gm=0, <2026 phase, absolute $C>, <year phase>)`.
- **What is wrong:** H is described as "D with growth mode 0". It also drops all post-2026 savings phase-in, and applies the hospital-only §5(d)(1) cap to every HTF dollar. H's +$9.3T is therefore a different model, not D with one switch.
- **Fix:** say so in the Summary description, or split the two effects.

### A-14 — Bridge attribution is order dependent for 10-year effects
- **Severity:** Minor for 2026; Major for three 10-year step deltas.
- **Location:** Bridge!E6:H18.
- **Evidence (my recomputation; "reverse" = 13..1; "logic-first" = 13,10,11,12,9,8,7,1..6; Shapley from 4,000 random orders):**

| Step | 2026 workbook | 2026 reverse | 2026 logic-first | 2026 min..max | 10-yr workbook | 10-yr reverse | 10-yr logic-first | 10-yr min..max |
|---|---:|---:|---:|---|---:|---:|---:|---|
| 1 Payroll base | 34.6 | 24.1 | 27.0 | 24..35 | 1,562 | 1,053 | 1,132 | 536..1,609 |
| 2 Employer rate | -284.7 | -289.3 | -279.0 | -298..-276 | -3,585 | -3,619 | -3,576 | -3,754..-2,504 |
| 3 HI | 6.6 | 6.5 | 6.5 | 6.5..6.6 | 207 | 207 | 207 | 54..207 |
| 4 B/D | -87.9 | -86.1 | -86.1 | -88..-86 | 418 | 413 | 413 | 246..565 |
| 5 Medicaid | 145.0 | 142.1 | 142.1 | 142..145 | 2,485 | 2,476 | 2,476 | 1,588..2,485 |
| 6 Co-pay/non-wage/SECA | 177.3 | 187.0 | 173.8 | 174..191 | 2,190 | 2,307 | 2,185 | 1,306..2,359 |
| 7 Base + trend | 49.2 | 46.7 | 46.7 | 45..52 | **-312** | **-1,579** | **-1,579** | -2,078..45 |
| 8 Savings | -113.8 | -112.5 | -112.5 | -114..-112 | **-2,600** | **-1,358** | **-1,358** | -2,923..-857 |
| 9 Rural + add-ons | 54.2 | 63.3 | 63.3 | 38..79 | 1,847 | 1,786 | 1,786 | 1,050..1,988 |
| 10 Repricing | 432.3 | 444.8 | 443.0 | 432..445 | 5,253 | 5,366 | 5,249 | 4,386..5,756 |
| 11 Induced demand | -219.1 | -225.5 | -224.6 | -226..-219 | -2,767 | -2,720 | -2,661 | -2,918..-1,920 |
| 12 Carve-outs | -20.7 | -21.6 | -20.7 | -23..-19 | **-2,380** | **-1,425** | **-1,367** | -2,594..-1,268 |
| 13 MOE credited | -658.8 | -665.3 | -665.3 | -672..-652 | -11,167 | -11,757 | -11,757 | -12,184..-10,703 |

- **Reading:** 2026 deltas are stable (largest shift $9–13B, steps 6, 9, 10). Over 10 years, steps 7, 8 and 12 move by $1.0–1.3T depending on order: carve-outs look 70% larger when taken before the MOE step (CHEF steps up only when reserves exceed two months, which only happens before MOE is removed), and the split between "base + trend" and "savings" is arbitrary. No ordering changes the ranking of the top three (MOE, repricing, employer rate).
- **Fix:** state the order dependence on the Bridge and show a second ordering or Shapley values for the 10-year column.

### A-15 — Co-pay central is the high bound; bottom-up estimate leans high
- **Severity:** Minor.
- **Location:** Inputs!D16:F16 (Low 64.0, Central 90.6, High 90.6); Copay_Microsim rows 16–33.
- **Recomputation:** I reproduce 90.63 from the ledger rows. Per person: low schedule $170.3 (Rx $88.5), mid schedule $337.6 (Rx $143.6). **Rx fills are $42.1B of the $90.6B (46%)**; specialist visits $18.1B; mental health $11.8B.
- **What is wrong:**
  - "Rx $10 / $20 or price if lower" is ignored; at doubled and tripled schedules ($40 / $60 a fill) it binds on most generic fills. An illustrative haircut of 10 / 25 / 45 / 55% by tier (my assumption) removes about $10B.
  - The low tier is "≤ $75k individual / $150k household"; joint returns at $75–150k are put on the mid schedule. Moving the 7.0M joint returns at $75–100k and half of the 18.9M at $100–200k (my split) to the low schedule removes about $6B.
  - Persons per tax unit is uniform (2.14); joint filers dominate the upper tiers, which understates co-pays. My rough offset is about +$6B (assumed 3.0 persons per joint return, 1.45 otherwise).
  - The 5% cap is applied to tier averages and never binds; the Check "net <= cap" is therefore vacuous.
- **Size:** central about $75B rather than $90.6B: -$15B (2026), -$174B (10-yr).
- **Fix:** make the central the midpoint or an adjusted bottom-up, with 90.6 as High.

### A-16 — VA/DoD/IHS are subtracted on a total-NHE basis from a PHC base
- **Severity:** Minor.
- **Location:** Inputs rows 80–85.
- **Evidence:** CMS `NHE2024.csv`: VA 117.6 total vs 115.4 PHC; DoD 50.0 vs 47.0; IHS 6.7 vs 6.4. Sum 174.3 vs 168.8, so the subtraction is about $5.5B too large in 2024. "Other health insurance programs" 2026 is 213.4 total vs 201.2 PHC.
- **Size:** about -$6B (2026), -$77B (10-yr).
- **Fix:** use the PHC-block rows.

### A-17 — Medicare inflows cover about 81% of the Medicare spending the HTF absorbs
- **Severity:** Major if premiums continue and belong to the HTF; otherwise a disclosure gap. The bill is silent, so I do not put it in my central.
- **Location:** Engine rows hi/bd; Assumptions #28 (covers only the $47B).
- **Evidence (2026 Trustees Report, Tables III.B4, III.C4, III.D3, CY2026 intermediate):** HI, Part B and Part D expenditures 480.5 + 626.0 + 222.4 = 1,328.9. The workbook brings in HI payroll tax 419.6 + B/D general revenue 662.1 = 1,081.7. Not brought in: Part B premiums 174.8, Part D premiums 20.1, Part D payments from states 20.6, HI taxation of benefits 47.0, HI premiums 6.9, interest.
- **Size:** premiums alone +$191B (2026), about +$2.6T (10-yr) if retained and grown with B/D; taxation of benefits +$46B, +$590B.
- **Fix:** add a switch for premiums / state payments / benefit taxation and state the legal reading.

### A-18 — Effective employer rate held constant while thresholds are CPI-indexed
- **Severity:** Minor (biases 10-year down).
- **Location:** Inputs!E8; Engine row er.
- **What is wrong:** §5(c)(2) indexes thresholds to Core CPI; wages grow faster, so the effective rate drifts up. The ledger's own two points (10.465% nominal, 10.621% with thresholds deflated 14%) imply roughly +0.15 point by 2035.
- **Size:** my rough estimate +$100–150B over 10 years; not modeled.

### A-19 — Sensitivity table design
- **Severity:** Minor.
- **Location:** Summary!A17:L32.
- **What is wrong:** ranked on 2026 only, so `ss_site_post` and `ss_global` show zero swing (phase is 0 in 2026) although they move the 10-year figure by $108B and $634B. Five rows are one-sided because central equals a bound (`copay2026`, `seca2026`, `chip_incl`, `exempt`, `rural`). `moe_stack`, the largest driver, is not in the table at all. E/F use D (additive MOE) as the base, so "adverse" is not the worst case.
- **Fix:** add a 10-year rank; add the MOE reading; give the centrals real two-sided ranges.

### A-20 — Checks sheet is largely tautological
- **Severity:** Minor.
- **Location:** Checks!A5:E41.
- **What is wrong:** of 35 checks, 10 are "no error values"; #13 re-adds the same cells it tests; #14/#15 are a telescoping sum that cannot fail; #23 tests `reserves = months x outlays / 12` where months is defined as reserves / (outlays / 12); #24 tests `NHE x (PHC/NHE) = PHC`; #25 and #12 compare a cell with a copy of itself; #22 tests `MIN(a, b) <= b`. Column D shows tolerance "0" for checks 3, 4, 5, 16 and 21 whose formulas allow 0.05–0.5. The only substantive tests are the repo tie-outs (#1–#11) and input ordering (#19). Nothing checks sourced values against an independent total (for example inflows vs NHE by source of funds), and the independent comparison lives only in `verify.py`.
- **Fix:** add reconciliation checks (base vs NHE by payer; Medicare inflows vs Trustees income; implied employer burden vs current ESI) and show the true tolerances.

### A-21 — Smaller modeling points
- **Severity:** Minor.
- SECA is charged on the whole SE base at the wage-weighted employer rate and the full 7% with no <105% FPL exemption, and partnership income also sits in the 1% non-wage base (small overlap). DER_SECA_BASE is "Low" confidence in the ledger; central equals High.
- `wage2026` central is the Q1–Q3 2026 average (13,446.9); CBO's 2026 figure is 13,551.9 and OMB's 13,607. Using CBO's level adds about $18B a year in D.
- 2035 values for NHE-based series are extrapolated (disclosed).
- Surge fund as a balance (2% of the change in revenues after 2026) is a fair reading of "maintain a surge fund equal to 2% of annual HTF revenues"; rural bonus $0 is correct on the text (no rural payment provision); both are favorable relative to the repo and are disclosed.
- Induced demand is applied in full from 2026 while coverage phases in over Years 2–5; repricing is also applied in full from 2026. These roughly offset in 2026 (+432 vs -219) but both are steady-state numbers in a transition year.

### A-22 — Induced-demand rate divides a CBO dollar figure by the wrong base
- **Severity:** Major (about $60B/yr; also a sourcing error).
- **Location:** Inputs!E37 (`=ad09/ad04` = 272 / 6,600 = 4.12%), applied in Engine row "x.ind" to the PHC service base; Assumptions #11.
- **What is wrong:** the $272B is from CBO's Option 3 and CBO itself states it as 5.3% of personal health care (272 on a 5,154 PHC base). The workbook divides by total NHE (and by a rounded 6,600 taken from a third-party chart; CBO's baseline is 6,631) and then multiplies by a PHC base. The numerator and denominator came from secondary sources; the ledger marks AD-09 "Low" confidence. Option 3 also has zero cost sharing and pays 123% / 111% of Medicare, so it is not this bill. The nearest CBO design to the bill's co-pays is between Option 2 (realized use +4.0% of PHC) and Option 3 (+5.3%); neither pays 100% of Medicare.
- **Evidence:** CBO Working Paper 2020-08, Exhibits 11-2 and 12-2 (read from a Wayback copy of the PDF).
- **Size:** at 5.3%: about **-$62B (2026), about -$0.8T (10-yr)** (scaled from the workbook's own sensitivity row). At Option 2's 4.0% there is no change. A second issue: CBO's 272 already assumes provider admin savings are converted into more care, which reinforces the double count in A-08.
- **Fix:** cite the CBO paper; express the rate on PHC; use a 4.0–5.3% central range and say which option it maps to.

### A-23 — Repricing central averages a case the ledger itself rates "Low / likely overstated"
- **Severity:** Minor (offsetting errors).
- **Location:** Inputs!E35 (`=AVERAGE(pr44, pr45)/nb01`).
- **What is wrong:** PR-45 subtracts an $89.9B Medicaid hospital uplift based on a 78% base-rate ratio from 2010–11 data; on a net-payment basis Medicaid already pays hospitals 106–108% of Medicare (MACPAC; CBO), which points to PR-44 alone (9.1% of PHC, about +$50B a year for the balance). Against that, the central physician ratio (1.4) is above CBO's 129% (about -$30B), the private-insurance base includes Medigap ($38B) and Marketplace plans priced with employer-plan ratios, the uninsured are paid below Medicare today, and commercially priced drugs, dental and other professional services are left out. I could not net these to a single number; 8.1% is not obviously biased. It is static: CBO attributes about a fifth of the spending difference between its rate scenarios to reduced supply, and the ledger's own PR-47 implies a hospital operating margin of about -15%.
- **Fix:** document the choice; carry a supply-response haircut.

---

## 3. Source audit (20 inputs)

Verification was done by opening the primary file or PDF (downloads and extraction scripts are under the session scratch directory, `src_nhe/`, `src_tr/`, `src_wage/`, `src_prices/`). "Read" is the number in the source.

| # | Input (ledger ID) | Workbook | Read | Source opened | Verdict |
|---|---|---:|---:|---|---|
| 1 | Wages and salaries 2026 Q1–Q3 SAAR (DER_WS_2026) | 13,446.9 | 13,335.2 / 13,453.2 / 13,552.2, mean 13,446.9 | BEA `NipaDataQ.txt`, series A034RC, https://apps.bea.gov/national/Release/TXT/NipaDataQ.txt | Agree (proxy; CBO CY2026 = 13,551.9) |
| 2 | NIPA wages 2023 (BEA_A034RC_2023) | 11,735.1 | 11,735.1 | `NipaDataA.txt`, same site | Agree |
| 3 | OMB wages 2026 (OMB_WS_2026) | 13,607 | 13,607 | OMB FY2027 Analytical Perspectives Table 1-1, https://www.whitehouse.gov/wp-content/uploads/2026/04/ap_1_assumptions_fy2027.pdf | Agree |
| 4 | SSA net compensation 2023 (SSA_NETCOMP_2023) | 11,103.2 | 11,103.24; 173,670,935 earners; median 43,222.81 | Wayback copy of ssa.gov netcomp.cgi?year=2023 (snapshot 2026-10-28) | Agree (ssa.gov itself not tried) |
| 5 | Effective employer rate (DER_EMP_RATE_2026) | 10.6214% | 10.6214% uniform-in-bin; 10.6170% at bin averages; nominal thresholds 10.4646% | Independent recomputation from the 59-bin SSA table | Agree. True value 10.617–10.621% |
| 6 | Exempt wage share, individual test (DER_SSA_LT105_INDIV) | 2.0%, 36.3M | 2.009%, 36.30M | Same SSA table | Agree |
| 7 | Exempt wage share, household test (MEPS_WORKERS_<105) | 1.03% | not recomputed | MEPS HC-256 microdata | Could not verify |
| 8 | SOI returns and AGI by tier (SOI_*) | 160.6M; 103.7 / 43.378 / 10.956 / 2.5788M | 160,602,107; 103.689 / 43.378 / 10.956 / 2.579M; AGI totals match | IRS Pub 1304 TY2023 Table 1.4, https://www.irs.gov/pub/irs-soi/23in14ar.xls | Agree |
| 9 | SECA base (DER_SECA_BASE) | 573.9 | SE tax 81.087; 81.087 / (0.153 x 0.9235) = 573.9 | Table 3.3, https://www.irs.gov/pub/irs-soi/23in33ar.xls | Agree on arithmetic; method ignores the OASDI cap (ledger says so). The $101B-type revenue is model output (657.6 x 17.62% = 115.9 in 2026) |
| 10 | 1% non-wage (DER_NONWAGE_1PCT) | 20.3–25.1 (TY2023), central 26.0 in 2026 | not reconstructed from SOI columns; ledger's own component rows sum to 2,029.8 and 480.2 | Table 1.4 | Could not verify against source; internal arithmetic holds |
| 11 | HI payroll tax (MCR-011..056) | 419.6 (2026), 512.7 (2030), 644.2 (2035) | same | 2026 Trustees Report Table III.B4, https://www.cms.gov/oact/tr/2026 | Agree |
| 12 | HI trust fund (MCR-010 / 015) | 255.7 end-2025; 261.9 end-2026 | same | Table III.B4 | Agree |
| 13 | Medicare B/D general revenue (MCR-147..165) | 662.1 (2026), 847.4 (2030), 1,201.9 (2035) | 478.9 + 183.2; 639.1 + 208.3; 949.2 + 252.7 | Tables III.C4, III.D3 (calendar year; Part D net of state payments) | Agree. 2026 Part B includes a $5.8B payment-date shift (footnote 7) |
| 14 | NHE and PHC (NHE-008.., NHE-152..) | 6,017.4 / 5,152.2 (2026); share 85.62% | 6,017.448 / 5,152.237; all 2026–2034 values match | `NHE60-34.csv`, https://www.cms.gov/files/zip/nhe-historical-projections-data.zip | Agree |
| 15 | Medicaid + CHIP (NHE-072, NHE-540) | 1,057.1 + 37.9 | 1,057.071; 37.9 | Same file; projections Table 17 | Agree |
| 16 | VA / DoD / IHS (NHEP-036/030/042; NHE-088) | 117.6 / 50.0 / 6.7 (2024); other programs 213.4 (2026) | same, but these are total-NHE amounts; PHC amounts are 115.4 / 47.0 / 6.4 | `NHE2024.csv` | Agree on values; wrong basis (A-16) |
| 17 | PHC 2024 and PHI net cost (NB-01, NB-02) | 4,510.2; 176.5 | same | nhe-tables.zip Tables 2 and 20 | Agree |
| 18 | Core CPI path (CPI-012..021) | 3.135 / 2.576 / 2.357 / 2.278 / 2.259 ... 2.267 | same | CBO `calendar_2026-02.csv`, `core_cpiu_pct_change` | Agree |
| 19 | NHE growth 2025–2034 (CPI-132) | 5.45% | 5.45% is 2024 -> 2034 (ten growth years); 2025 -> 2034 is 5.25% | Computed from `NHE60-34.csv` | Agree on number; period label is off by one year (Variance row 25 only) |
| 20 | Employer ESI contributions 2026 (DER_ER_ESI_2026) | 1,209 | 865 + 56 + 288 | NHE projections Table 16 | Agree |

Prices and savings inputs (repricing 8.1% and its RAND / MedPAC / CBO inputs, induced demand 4.1% from CBO, admin pools, Maryland 4.1%, site-neutral and drug ranges) are reported in section 3b.

### 3b. Prices and savings inputs

CBO PDFs were read from Wayback copies (cbo.gov returned 403). The Mercatus brief the ledger cites for induced demand was not reachable; the CBO primary replaces it.

| # | Input (ledger ID) | Workbook | Read | Source opened | Verdict |
|---|---|---:|---:|---|---|
| 21 | Induced demand numerator (AD-09) | 272 | 272 = Option 3 "total increase in supply" (gross demand 591 less 319 unmet) | CBO Working Paper 2020-08 (pub. 56811), Exhibits 11-2, 12-2 | Agree on the number |
| 22 | Induced demand denominator (AD-04) | 6,600 (from a Voronoi chart) | baseline NHE 2030 = 6,631; CBO states the 272 as **5.3% of personal health care** (PHC base 5,154) | Same, Exhibit 1-1 and memo lines | **Disagree** on the rate: 4.1% is a share of NHE applied to a PHC base (A-22) |
| 23 | Induced demand high (AD-35) | 9.3% (2.0–19.3%) | "2.0% to 19.3% (median 9.3%)" | Cai et al., PLOS Medicine 2020, PMC6961869 | Agree |
| 24 | CBO single-payer admin rate (AD-06) | 1.5% | 1.49–1.76% across options (Option 3: 1.60%) | CBO 56811, Exhibit 14-1 | Agree |
| 25 | Urban admin 6% (AD-28 note) | 6% | "6 percent of claims"; 3% sensitivity | Blumberg et al., Urban / Commonwealth Fund, Oct 2019, methods appendix | Agree |
| 26 | Commercial / Medicare price ratios behind PR-35..45 | hospital 1.8 / 2.2 / 2.54; physician 1.2 / 1.4 / 1.6 | RAND 254%; CBO (pub. 57422) hospital 223%, physician 129%; MedPAC Mar 2026 PPO clinician 147% | RAND RR-A1144-2; CBO 57422; MedPAC | Agree on sources; the central ratios are judgment (hospital consistent with CBO, physician on the high side) |
| 27 | PHI hospital and physician spending 2024 (PR-28, PR-29) | 558.9; 505.1 | same | CMS NHE Tables 7, 8 | Agree |
| 28 | Medicaid offsets (PR-42, PR-43) | 37.5; 0–89.9 | fee index 0.75 (KFF table of Urban data, secondary); hospital base rate 78%, net payment 106% of Medicare (MACPAC 2017, 2010–11 data); CBO: Medicaid pays hospitals 108% of Medicare with supplemental payments | KFF; MACPAC; CBO 56811 pp.47–48 | Arithmetic holds; averaging PR-44 with PR-45 is not supported (A-23) |
| 29 | Net repricing 8.13% of PHC | (411.7 + 321.7) / 2 / 4,510.2 | recomputed 8.13% | ledger arithmetic | Agree on arithmetic |
| 30 | Payer-side admin pool (AD-20, AD-21) | 306.0 + 66.1 = 372.1 | same | CMS NHE Table 2 (and AMA PRP) | Agree |
| 31 | Admin "defensible range" $70–250B | midpoint 160 | low end is the model's own artifact (372.1 - 300.9); high end has no computing row and rests on total-system estimates (Shrank $265B waste; McKinsey $265B, secondary only). CBO's payer-only saving is $406–416B in 2030 at a 1.5–1.8% load | notes file; CBO 56811 | Not a sourced number (A-11) |
| 32 | Maryland 4.1% (CG-21) and scale-ups (CG-34, CG-36) | 76.7; 20.9 | 4.1% = Medicare FFS hospital spending growth vs comparison group over 4.5 years (not annual, not all-payer); national hospital 1,870.5, Medicare hospital 510.1 | RTI final evaluation p.ES-2; NHE projections Table 6 | Agree on numbers; CG-34 extends a Medicare-only effect to all payers |
| 33 | Site-neutral ranges | 20–60 standalone; 15–25 with repricing | CBO Dec 2024 Option 16: $156.9B over 2025–2034 (Medicare federal); CRFB commercial $458B NHE over ten years; "15–25 on top of repricing" has no source row | CBO; CRFB | Standalone range traceable; the with-repricing range is judgment |
| 34 | Drug range $20–60B | central 40 | H.R.3 Title I about $456B over 2020–2029 (federal budget effect, not NHE) | CBO letter, Dec 10 2019 | Judgment bracket around a federal-only figure |
| 35 | Rural high bound (RU-28) | 68 | = 10% x 13.56% x 0.95 x $5,300B; the 0.95 is unsourced | USDA ERS; CMS fact sheet | Arithmetic only |


---

## 4. File quality

- Opens and recalculates cleanly; no error values; no hidden sheets, rows or columns; no defined names; one data validation (Summary!B36 list = `Scenarios!$C$4:$BD$4`), working; one chart on Bridge, present after recalculation.
- All formulas use functions available in Excel. `SUMPRODUCT(ABS(range - range))` and `SUMPRODUCT(--ISERROR(range))` are array-style but valid in Excel without array entry.
- File metadata shows LibreOffice as the producing application; README says so.
- Cached values are current (forced recalculation: zero differences).
- Hard-coded numbers: 786 formulas contain literals; those I inspected are structural (plan-year numbers in the phase interpolation, `/4`, `/12`, `/100`, `/1000`). Summary selector uses fixed row offsets (+10, +46, +50 ...) into Engine blocks; correct today, fragile if a row is inserted.
- Provenance problem in A-11. Tolerance labels in A-20. Engine row 14 (SECA) has no key in column A, so the selector and any lookup by key skip it; it is inside the payroll subtotal, so totals are right.
- `Sourced_Inputs.xlsx`: 61 formulas (IF only), ledger sheets are values. Not separately audited beyond the forced-recalculation diff and the 20 inputs above.

---

## 5. Bias check

Direction is the effect of the workbook's choice on the balance relative to a neutral reading. Sizes are on C unless noted; 2026 / 10-year.

| Choice | Direction | Size |
|---|---|---|
| MOE additive (D, "central") | Up | +$659B / +$11.2T vs credited-zero |
| MOE credited with zero residual (C) | Down | -$150–250B / -$1.9–3.1T (my estimate) |
| Carve-outs on top of outlays, at ceilings | Down | -$21B / -$1.4T (C), -$2.4T (D) |
| All PHC counted as Essential Services | Down | at least -$137B / -$1.8T |
| ACA subsidies not redirected | Down | -$110B / -$1.2T |
| Admin operations 6% | Down | -$95B / -$1.2T vs 4% |
| Medicare premiums, state payments, benefit taxation excluded | Down (if they belong to the HTF) | up to -$240B / -$3.2T |
| Induced demand 4.1% (CBO states 5.3% of PHC for the option cited; literature median 9.3%) | Up | +$62B / +$0.8T vs 5.3%; +$277B / +$3.6T vs 9.3% |
| Wage growth from HI tax income | Up | 0 / +$1.5T (C), +$2.1T (D) |
| Provider admin + global-budget savings stacked on repricing | Up | +$19B / about +$1.2T |
| Medicaid at current-law trend | Up | 0 / +$0.3T to +$1.1T |
| Co-pays at the high estimate | Up | +$15B / +$0.2T |
| Year-2 revenue with Year-1 savings | Down | -$48B / -$0.2T |
| VA/DoD/IHS on total-NHE basis | Up | +$6B / +$0.1T |
| Rural bonus $0; surge as a balance | Up vs repo, neutral vs text | disclosed |
| Repricing at 8.1% in full from 2026, no supply response | Up in 2026 | not sized |
| Employer rate constant | Down | 0 / about -$0.1T |

**Net:** relative to C, the items I can size net to about +$200B in 2026 and about -$0.3T over 10 years before the MOE residual, and about +$400B / +$2.1T with a $200B residual. Relative to D, the same corrections net to about -$255B in 2026 and about -$9T over 10 years. So C is biased down by roughly $400B in 2026 and $2T over ten years; D is biased up by roughly $250B in 2026 and $9T over ten years.

**Most defensible central case:** MOE credited per employer with a prong-(ii) residual; ACA subsidies redirected; OTC products out of the base; provider admin savings zero and global budgets at the Medicare-only scale-up while repricing is on; CBO wage growth; state Medicaid share CPI-indexed; co-pays $75B; carve-outs additive and admin at 6% left as the builders have them (both lean adverse); induced demand left at 4.1% (leans favorable). Reason: it follows each clause of the bill as written instead of one, and removes the two double counts.

---

## (i) Five things most likely to embarrass the author

1. Calling additive MOE "Sourced central" and zero MOE "Bill as written (strict)" when the bill's "greater of prior-year health spend" prong makes both wrong, and the ledger already holds the $1,209B figure that shows it.
2. A bridge step named "Carve-outs per bill" that adds $1.4–2.4T of outlays the bill says are "within the HTF outlay cap (no increase in total outlays)".
3. Counting $138B a year of over-the-counter products as HTF-paid Essential Services while leaving out $112B a year of ACA subsidies that §16(c) redirects.
4. A banner stating every blue input is a raw ledger value when the savings "evidence midpoints" are midpoints of ranges from a notes file and cite ledger IDs that hold different numbers.
5. An induced-demand rate described as "CBO Option 3" that was taken from a secondary brief and a chart site and divides by the wrong base (CBO prints 5.3% of personal health care, the workbook uses 4.1%); and ten-year totals driven by a wage index growing a point a year faster than CBO's.

## (ii) Corrected headline table

My model, starting from C's structure. "Corrections" = A-04 (OTC only), A-05, A-06, A-07 (moderate), A-08, A-15, A-16. Carve-outs additive, admin 6% and induced demand 4.1% unless stated (the first two lean adverse, the third favorable; A-22 at 5.3% would lower every corrected row by about $62B in 2026 and $0.8T over ten years).

| Case | 2026 balance | 2030 balance | 10-yr cumulative | Min reserve months |
|---|---:|---:|---:|---:|
| Workbook A (repo) | +62 | +477 | +5,140 | 0.64 |
| Workbook D ("central") | +235 | +808 | +7,458 | 1.13 |
| Workbook C ("as written") | -424 | -304 | -3,709 | -5.23 |
| Corrections, MOE residual 0 | -217 | -324 | -4,044 | -5.75 |
| Corrections, MOE residual $100B | -119 | -207 | -2,846 | -3.93 |
| **Audit central: corrections, MOE residual $200B** | **-21** | **-90** | **-1,649** | **-2.11** |
| Corrections, MOE residual $250B | +28 | -31 | -1,050 | -1.21 |
| Audit central with admin 4% | +72 | +24 | -466 | -0.33 |
| Audit central with carve-outs inside outlays | -1 | +53 | -261 | -0.01 |

The MOE residual is my estimate and the largest uncertainty in this table. In every corrected case reserves are below the one-month floor in 2026, so the §5(g)(4) adjusters (up to +0.5 point payroll and +0.5 point MOE, roughly $100–130B a year) would fire; neither the workbook nor this table models them.

## (iii) What I could not verify

- The size of the prong-(ii) MOE residual (no employer-level data; government wage bills not pulled).
- MEPS-derived inputs (utilization per person, exempt shares, the 1.03% household exemption): microdata not re-run.
- The 1% non-wage base against SOI columns (only the ledger's internal arithmetic).
- SSA figures against ssa.gov directly (Wayback copy only).
- CBO's out-year premium-tax-credit path; Medicaid federal/state split (35% assumed); persons per return by filing status (assumed).
- The household-test exemption and MEPS shares aside, the following secondary-only or unopened items: KFF Medicaid fee index (KFF table of Urban data), McKinsey $265B, Himmelstein $600B, ledger rows PR-17..19, DS-07..16, DS-19/20, DS-24..28.
- Workers' compensation 2026 and other third-party recoveries (§10(b), (d)) as potential inflows.
- Whether Part B/D premiums survive under the bill (text is silent).
- `Sourced_Inputs.xlsx` beyond the recalculation diff and the inputs listed.
