# Model runs for the open DECISION NEEDED markers

Branch `model-runs` (worktree `/private/tmp/claude-501/-Users-erikpitti-source-repos-erikpt-UniversalHealthAccessAct/7fbce8ce-c510-4e9d-a757-a0cb31f052fb/scratchpad/wt-model`), commits `8858bbb` and the follow-up commit for `dcc_meps.py`. Not pushed. Bill_Text.md was not edited.

All figures are $ billions, nominal. 2026 = Plan Year 2 (PY2). "Months" = end-of-year reserves / (that year's outlays / 12), as in the workbook.

## 0. Central case reproduced

`reference_model.py` and the rebuilt `HTF_Model.xlsx` (Scenario D) both give the expected numbers. `verify.py` returns OVERALL PASS (141 scenarios; the largest difference between the reference model and the workbook is 4.7e-11; Checks 58/58 PASS).

| | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 10-yr |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Balance | -26.4 | 33.9 | 56.4 | 12.5 | 4.4 | 86.4 | 162.1 | 258.1 | 361.2 | 497.4 | 1,446.0 |
| Reserves | 249.3 | 283.2 | 339.6 | 352.0 | 356.4 | 442.8 | 604.9 | 863.1 | 1,224.3 | 1,721.7 | |
| Reserve months | 0.55 | 0.63 | 0.73 | 0.73 | 0.72 | 0.87 | 1.14 | 1.58 | 2.17 | 2.97 | |
| Revenue from +1 pt on every rate §5(g)(2) moves | 214.7 | 232.8 | 254.1 | 278.2 | 295.6 | 307.2 | 318.7 | 330.5 | 342.8 | 355.4 | |

Without the cap (Scenario G), the ten-year total is -908.3. The revenue per point is the change in model inflows from +1 point on all four Payer rates, all nonzero individual rates and the Retirement Income rate. It is lower than "wages x 2%" because a higher Payer share reduces the credited Employer MOE residual.

### What changed in the model code
- `nj_share` (group 8, central 0) was added to both `reference_model.py` and `build_model.py`. For the non-Compact share it does two things. It removes that share of the federal + State Medicaid + CHIP inflow. It also removes that share of Medicaid + CHIP personal health care from HTF outlays, because the HTF no longer pays first. The removed outlays are Medicaid NHE less the Medicaid net cost of insurance (NHE-392..400), plus CHIP. They also include the Medicaid-to-Medicare uplift already netted in central repricing: (PR-42 + 0.5 x PR-43) / (NB-09 - NHE-390) = 9.3%, phased like repricing. The proportional share of savings and of the rural add-on is removed as well. A new Engine row `nj` holds this amount. Scenario D is unchanged.
- New scenarios: ST25, ST50, ST100 (non-participation) and H50, H100 (grant sizes). H2 ($225B) already existed.
- `Review/build/decision_runs.py` computes the floor headroom and stress tests, sizes the automatic adjustment, runs the step paths and runs the grant sizes.
- `Review/build/dcc_meps.py` is the MEPS microsimulation for marker #3.
- How the automatic adjustment is sized (this is not in the Engine). For each year it is the smallest top-up that keeps end-of-year reserves at the floor, divided by the revenue per point. This assumes perfect foresight and a full-year effect, and ignores the 90-day lag. The points shown are therefore a lower bound on what a real mid-year trigger would need.

---

## 1. State non-participation (§25, Shortfall paragraph)

The model measures non-participation as the share of State Medicaid/CHIP State funds that are in non-Compact States. It assumes those States' share of federal Medicaid/CHIP money equals their share of State funds.

### Case A: faithful to §25(c). The State keeps its program as first payer and the HTF pays second.

| Not joining | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 10-yr | Min months | Adjustment to hold the bill floor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0% (D) | -26.4 | 33.9 | 56.4 | 12.5 | 4.4 | 86.4 | 162.1 | 258.1 | 361.2 | 497.4 | 1,446.0 | 0.55 | 0 |
| 25% | -14.6 | 41.5 | 67.3 | 32.3 | 23.3 | 102.7 | 175.4 | 267.9 | 366.0 | 494.8 | 1,556.6 | 0.61 | 0 |
| 50% | -2.9 | 49.2 | 78.3 | 52.1 | 42.2 | 118.9 | 188.8 | 277.6 | 370.8 | 492.2 | 1,667.2 | 0.68 | 0 |
| 100% | 20.7 | 64.5 | 100.2 | 91.8 | 93.3 | 165.4 | 229.7 | 311.8 | 395.5 | 502.6 | 1,975.4 | 0.83 | 0 |

At 100% non-participation, inflows fall by 1,095 (2026) to 1,556 (2035), and outlays fall by 1,142 to 1,562. The HTF comes out slightly ahead. There are two reasons. In the model the State Contribution grows only by Core CPI, while Medicaid costs grow at the CMS trend. The HTF also pays Medicare rates, which are above Medicaid rates (the 9.3% uplift). From 2033 on, the gain shrinks because the Aggregate Outlay Cap binds in both cases.

**Under §25(c) as drafted, the model shows no shortfall, so the automatic adjustment is not needed.** This is the surprising result. Non-participation is not a revenue risk in this model, provided the State actually keeps paying first.

### Case B: adverse. The State shrinks or ends its program, so the HTF pays first and receives nothing.
Under §25(c), a State that keeps Medicaid pays first. But nothing requires it to keep Medicaid. Its residents are Covered Individuals either way. Outlays are as in D, and inflows fall by the non-joining share of the Medicaid + CHIP inflow.

| Not joining | 2026 | 2027 | 2028 | 2029 | 2030 | 10-yr | Adjustment needed to hold the bill floor (pts, 2026-2035) |
|---|---|---|---|---|---|---|---|
| 25% | -300.1 | -246.0 | -232.3 | -288.1 | -307.7 | -1,788.5 | 0.95, 1.06, 0.93, 1.06, 1.06, 1.38, 1.01, 0.34, 0.08, 0 |
| 50% | -573.9 | -525.8 | -521.0 | -588.6 | -619.8 | -5,023.0 | 2.23, 2.26, 2.07, 2.14, 2.12, 2.44, 2.07, 1.42, 1.16, 0.83 |
| 100% | -1,121.4 | -1,085.6 | -1,098.5 | -1,189.6 | -1,243.9 | -11,491.9 | 4.78, 4.67, 4.34, 4.30, 4.23, 4.56, 4.20, 3.56, 3.33, 3.02 |

At 25%, the adjustment needed (about 0.9 to 1.4 pts) exceeds the normal 0.5-pt limit but fits within the [1.5]-pt shortfall limit. At 50% or more it exceeds 1.5 pts, so §5(j) pro rata cuts would have to cover the rest. In the 100% case the cuts would run about $1.1T/yr.

**Approximations, stated plainly:**
- The federal share is proportional to State funds. Real FMAPs range from 50% to about 77%. If the States that decline have low FMAPs, the federal loss is smaller than shown, and the reverse also holds.
- The State Contribution is indexed by Core CPI only. §25(b) also adjusts for population, which the model omits; this understates the Compact's value to the HTF a little.
- The Medicaid PHC proxy (NHE Medicaid less Medicaid net cost of insurance) still contains Medicaid's share of government administration, which is small. LTSS sits on both sides. The model does not phase LTSS to PY4, and Medicaid LTSS is about 33% of Medicaid PHC (LTSS-014).
- The second-payer wraparound for Essential Services a State plan does not cover is not modeled. Each 1% of non-joiners' Medicaid PHC that the HTF pays as wraparound costs about $10.4B x share (2026).
- Medicaid enrollees in non-Compact States pay no HTF co-pays. The co-pay offset is not reduced, which slightly overstates Case A.
- Cohort timing is ignored. Medicaid enrollees join in PY3 under the bill; the model has full scope from 2026.

**Recommendation:** Keep the [1.5]-pt shortfall limit. The real exposure is Case B. Consider a §25(c) condition so that a non-Compact State is not relieved of first-payer duty by cutting eligibility: for example, the HTF pays second only for enrollees at the State's Base Year eligibility levels, or a maintenance-of-eligibility requirement for non-Compact States. Confidence is medium on Case A's direction and low on its size. Both depend on the CPI-only State Contribution and on the 9.3% uplift.

---

## 2. Marker #6: §5(g)(4) reserve floor

Central modeled reserves are 0.55, 0.63, 0.73, 0.73 and 0.72 months in PY2-6, 0.87 in PY7 and 1.14 in PY8. **The bill's bracket note ("about 0.5 to 0.6 month in PY2-6 and about 0.8 month in PY7") is stale and should be updated to these numbers.**

The stress test is the 60 single-input Low/High runs from the tornado analysis.

| Floor path | Central headroom 2026 | Smallest central headroom (year) | Central adjustment needed | Tornado runs breaching in PY2-6 | Tornado runs needing more than 0.5 pt | Worst single-input adjustment |
|---|---|---|---|---|---|---|
| **Bill: 0.4 PY2-6, 0.75 PY7, 1.0 PY8+** | 0.15 mo ($69B) | $59B (2031) | 0 | 15 | 12 | 1.18 pts |
| 0.4 PY2-6, 0.75 PY7-8, 1.0 PY9+ | $69B | $59B (2031); 2032 headroom rises from $77B to $209B | 0 | 15 | 12 | 1.18 |
| 0.5 PY2-6, 0.75 PY7, 1.0 PY8+ | 0.05 mo ($24B) | $24B (2026) | 0 | 15 | 10 | 1.11 |
| 0.5 PY2-3, 0.6 PY4-6, 0.75 PY7, 1.0 PY8+ | $24B | $24B (2026) | 0 | 19 | 6 | 1.11 |
| 0.25 PY2-4, 0.5 PY5, 0.75 PY6, 1.0 PY7+ (round 2) | $137B | -$69B (2031): breaches | 0.05 (2030), 0.17 (2031) | 38 | 14 | 1.28 |
| Flat 1.0 from PY2 | -$201B: breaches | | 0.94 (2026) | 57 | 56 | 2.16 |

The single-input cases that need more than 0.5 pt on the bill path include: wage base Low, distribution adjustment Low, premiums Low, SECA Low, ACA Low, OTC Low, admin rate High, surge High, repricing rate Low, slow repricing, induced demand High, and carve-outs additive. In those cases the 0.5-pt adjuster limit binds before the floor level does. Moving between 0.4 and 0.5 barely changes the count of breaching runs (15 vs 15). The tight years are PY7 and PY8 (2031: 0.87 vs 0.75; 2032: 1.14 vs 1.0), not PY2-6.

**Recommendation:** Keep **0.4 month in PY2-6 and 0.75 in PY7** and remove the brackets. Then choose one of two options for PY8. Keep 1.0 from PY8; the central case holds it with $77B to spare. Or move to 0.75 in PY7-8 and 1.0 from PY9 for more margin in 2032. A 0.5 early floor leaves only $24B of central headroom in 2026, about 0.4% of outlays, so ordinary forecast error would trigger the adjuster in year one. Confidence: high that the central case holds the bill path; low on how robust it is (12 of 60 single-input stresses exceed the 0.5-pt adjuster).

---

## 3. Marker #9: §5(m)(1) Transition Ratio steps and cap

Text: rate = Medicare rate x [1 + share x (Transition Ratio - 1)]. The Transition Ratio is a provider's Base Schedule Year all-payer payments / Medicare-priced payments, with a floor of 1. The share is [80/60/40/20/0]% in PY2-6.

In the model, the share is applied to the aggregate net repricing (central 8.1% of the service base). So a step path maps directly to the share of the gap closed.

| Share of excess still paid (PY2, PY3, ...) | Balance 2026 | 2027 | 2028 | 2029 | 2030 | 10-yr | Min months | Months 2026-2031 |
|---|---|---|---|---|---|---|---|---|
| **Bill 80/60/40/20/0** | -26.4 | 33.9 | 56.4 | 12.5 | 4.4 | 1,446.0 | 0.55 | 0.55 0.63 0.73 0.73 0.72 0.87 |
| 90/70/50/30/10/0 | -65.2 | -3.5 | 20.0 | -22.8 | -32.0 | 1,061.3 | 0.35 | 0.46 0.46 0.49 0.42 0.35 0.43 |
| 100/75/50/25/0 | -104.0 | -22.2 | 20.4 | -4.8 | -13.4 | 1,141.1 | 0.31 | 0.38 0.33 0.36 0.34 0.31 0.43 |
| 75/50/25/0 | -7.0 | 71.3 | 111.3 | 83.3 | 77.5 | 2,102.7 | 0.60 | 0.60 0.76 0.98 1.13 1.25 1.53 |
| 60/40/20/0 | 51.2 | 108.7 | 129.1 | 82.9 | 77.1 | 2,215.2 | 0.74 | 0.74 0.98 1.23 1.37 1.48 1.75 |
| 50/25/0 | 90.0 | 164.7 | 202.1 | 143.9 | 139.5 | 2,851.5 | 0.83 | 0.83 1.20 1.62 1.87 2.10 2.48 |
| Immediate | 283.9 | 258.2 | 227.7 | 171.2 | 169.1 | 3,384.2 | 1.32 | |

- Any path slower than 80/60/40/20 breaches the [0.4] floor: 0.35 and 0.31 months.
- Part of the post-2030 difference comes from the cap ratchet. Lower early outlays lower the §5(j) ceiling for later years, so some of the long-run "gain" is cap cuts to provider updates, not repricing alone.
- **Transition Ratio cap:** this cannot be estimated from the model. A cap needs the distribution of provider-level all-payer/Medicare ratios (for example, RAND hospital-level prices combined with HCRIS payer mix). Neither is in the ledgers. What the model can give is the amount at stake. Payments above Medicare during the transition are 310 (2026), 224, 171, 159 and 165 (2030). A cap saves the fraction f of that excess lying above the cap. As an illustration only: f = 10% gives about $31B in 2026; 25% gives about $78B; 50% gives about $155B. Because aggregate all-payer ratios are only modestly above 1, a cap at 1.5 probably binds on a minority of high-price providers, and 1.25 on more. This direction is an inference, not a modeled result.
- Caveat: the provider-level floor at 1 raises Medicaid-heavy providers to Medicare rates at once in PY2. The model phases the net. This understates PY2-5 cost by an amount it cannot measure.

**Recommendation:** Keep **80/60/40/20/0**. It is the slowest path that holds the [0.4] floor. 75/50/25/0 would add about $657B over ten years and reach 1.0 month by 2029, but it brings the provider revenue cut forward. At full repricing, PR-47 puts the implied hospital all-payer margin at about -14.9%. On the cap: do not set a number from this model. If wanted, write in a cap of [1.5] and require the Secretary to publish the Transition Ratio distribution before PY1, so it can be scored. Confidence: high on the step sensitivities (mechanical in the model); none on the size of the cap.

---

## 4. Marker #11: §7(f)(2) startup appropriation (non-repayable grant)

| Grant | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | Years below 1.0 month |
|---|---|---|---|---|---|---|---|---|
| $20B (bill) | 0.55 | 0.63 | 0.73 | 0.73 | 0.72 | 0.87 | 1.14 | 6 |
| $50B | 0.62 | 0.69 | 0.80 | 0.80 | 0.78 | 0.92 | 1.20 | 6 |
| $100B | 0.73 | 0.80 | 0.90 | 0.90 | 0.88 | 1.02 | 1.30 | 5 |
| $225B | 1.01 | 1.08 | 1.17 | 1.16 | 1.13 | 1.27 | 1.53 | 0 |
| No grant (all of it spent in PY1) | 0.51 | 0.58 | 0.69 | 0.69 | 0.68 | 0.83 | 1.11 | 6 |

The 2026-2030 operating balances are identical in every case (-26.4, 33.9, 56.4, 12.5, 4.4). The grant only shifts reserves, dollar for dollar, and its cost falls on the general fund. The model has no interest on reserves.

Caveat: the model treats the whole grant as unspent opening reserve. In practice the grant pays for PY1 build-out, and PY1 costs are not modeled. If it is fully spent, the "no grant" row applies. That still holds the 0.4 floor, with 0.11 month to spare in 2026.

**Recommendation:** Keep **$20B** with the 0.4 floor. Go to **$50B** only if the early floor is raised to 0.5 (headroom of about $54B in 2026 instead of $24B). $225B is the price of a one-month floor from PY2. It buys reserve months, not solvency. Confidence: high (simple arithmetic on the model).

---

## 5. Marker #3: §4(d)(7)(D) chronic-condition co-pay exemption

Method: `dcc_meps.py`. AHRQ MEPS 2024 public files (HC-256 FYC; HC-254A/D/E/F/G events; HC-254I event-condition links; HC-255 conditions; downloaded from https://meps.ahrq.gov/mepsweb/data_stats/download_data_files_detail.jsp?cboPufNumber=HC-255 and the sibling pages).
1. Each 2024 event is priced at the bill's §4(d) schedule. The tier comes from family income with Single/Joint thresholds, floored at the HHS 2024 poverty guideline. Rx co-pays are capped at the paid amount.
2. The exemptions are applied: under 19, and preventive visits.
3. The hospital-day maximum and the 5%-of-Co-Pay-Income family cap are applied.
4. The model then measures the drop when the co-pays on events linked to a condition are waived. "Protocol" = linked office/OP visits + linked Rx fills.

The MEPS total co-pays are $71.3B after the cap. That matches the model's 2026 co-pay offset of $74.7B.

| Condition | Adults (M) | Protocol waiver, $B/yr | Share of co-pays | Adds linked ER + hospital nights | All services for these people (ceiling) |
|---|---|---|---|---|---|
| Diabetes, insulin users | 7.7 | 1.78 | 2.5% | 1.87 | 5.11 |
| Diabetes, all | 27.9 | 4.11 | 5.8% | 4.24 | 14.58 |
| Heart failure (I50) | 1.5 | 0.11 | 0.2% | 0.18 | 1.03 |
| ESRD | not estimable (see below) | | | | |
| COPD (J44) | 2.6 | 0.16 | 0.2% | 0.22 | 1.91 |
| Asthma (J45) | 15.1 | 1.05 | 1.5% | 1.11 | 9.03 |
| HIV | 0.5 | 0.04 | 0.1% | 0.04 | 0.28 |
| Schizophrenia/bipolar (F20, F31) | 3.4 | 0.98 | 1.4% | 1.07 | 2.70 |
| Coronary artery disease (I25) | 7.0 | 0.49 | 0.7% | 0.60 | 4.71 |
| Hypertension (I10) | 60.6 | 3.18 | 4.5% | 3.44 | 26.92 |
| **Insulin-dependent diabetes + heart failure** | 9.0 | **1.90** | 2.7% | 2.05 | 5.86 |
| 7 conditions (all diabetes, HF, COPD, asthma, HIV, SMI, CAD) | 47.8 | 6.96 | 9.8% | 7.47 | 26.30 |
| Same 7 + hypertension | 85.4 | 10.11 | 14.2% | 10.86 | 39.61 |

- **ESRD:** MEPS suppresses N18 (CKD), E10 and B20 codes in the public file, and the survey excludes institutional settings. Dialysis has no co-pay under §4(d), because it is an unlisted service, so ESRD protocol co-pays are nephrology visits and Rx. ASSUMPTION: $200-$1,000 per patient per year (bracketed by the per-person insulin-diabetes protocol and all-service values above) x 808,000 people living with ESKD gives **$0.16-0.81B**. The 808,000 figure is from the USRDS 2023 ADR via NIDDK: https://www.niddk.nih.gov/health-information/health-statistics/kidney-disease.
- **Three named conditions together: about $2.1-2.7B/yr**, roughly 3-4% of co-pays.
- The model's current central assumption (`dcc_share` 10%, about $7.7B in 2027) matches a broad list of about 7 conditions that leaves out hypertension. On the three named conditions, it overstates the cost by about 3x.

Caveats:
- Values are at 2024 MEPS utilization, and MEPS covers only the civilian noninstitutionalized population.
- Linking is by MEPS condition-event links; protocol content is not defined by any rule yet.
- Tax Unit is approximated by the MEPS CPS family, and Joint is used if anyone in the family is married.
- Type 1 diabetes codes are suppressed, so diabetes counts may be low.
- Behavior is not modeled: waiving co-pays raises use. The CBO induced-demand inputs do not cover this.

**Recommendation:** Keep **[10]** as the maximum. Add a dollar limit tied to outlays rather than a count, for example **total certified cost not more than [0.15%] of prior-Plan-Year HTF outlays (about $8B in PY3)**. This matches the model's central 10% and the 7-condition list. Exclude conditions as prevalent as hypertension unless the limit is raised, since hypertension alone uses almost half of it. Confidence: medium for each condition (sourced microdata, standard method); low for ESRD (assumption).

---

## 6. Marker #5: S-corp/partnership owner minimum (§5(a)(2)(B))

**The model does not have the data to size this.**
- What exists: SOI TY2023 net income less loss is $707.9B for S corporations (SOI_Scorporatio_all) and $283.2B for partnerships (SOI_Partnership_all). Of that, $544.0B and $248.4B are on returns with AGI over $500k. Wage_Dist is W-2 wages only (SSA), and the 1% non-wage line already covers pass-through income above $400k AGI.
- What is missing:
  1. The split between active (material participation) and passive owners' distributive share.
  2. How much active owners already take as W-2 reasonable compensation; that is inside SSA wages and cannot be separated.
  3. Gross income, with losses shown separately; the SOI figures are net.
  4. The labor share of active income.
  5. A behavioral response.
- Sources that would fill these: SOI partnership and S-corporation returns data (Forms 1065/1120-S, owner-level K-1 statistics) and Treasury/JCT estimates of S-corp wage underpayment.
- Arithmetic ceiling only (not an estimate): each 10 percentage points of distributive share deemed Covered Compensation adds at most $99B of base (2023 $). At the closing-package marginal rates that is between about $18B (10.58% + 8%) and $40B (25.25% + 15%) a year. The real figure is lower, because the ceiling includes passive owners, owners already paid W-2 wages, and losses that would offset.

**Recommendation:** Leave the minimum as a policy choice, or direct Treasury to report the active-owner data before PY1. Do not score it from this model.

---

## Reproduce

```sh
WT=/private/tmp/claude-501/-Users-erikpitti-source-repos-erikpt-UniversalHealthAccessAct/7fbce8ce-c510-4e9d-a757-a0cb31f052fb/scratchpad/wt-model
SP=/private/tmp/claude-501/-Users-erikpitti-source-repos-erikpt-UniversalHealthAccessAct/7fbce8ce-c510-4e9d-a757-a0cb31f052fb/scratchpad
PY=$SP/venv/bin/python
cd $WT/Review/build
$PY reference_model.py                 # central case (D) and named scenarios
$PY build_inputs.py && $PY build_model.py && $PY verify.py   # rebuild HTF_Model.xlsx; expect OVERALL: PASS (needs LibreOffice)
$PY decision_runs.py                   # markers #6, #9, #11 and the non-participation tables (output saved in $SP/decision_runs_out.txt)
cd $SP && $PY -I $WT/Review/build/dcc_meps.py meps meps_dl   # marker #3 (MEPS files in $SP/meps and $SP/meps_dl; output in $SP/dcc_out.txt)
```
In the workbook, the non-participation cases are Scenarios ST25, ST50 and ST100, and the grant cases are H50, H100 and H2.

---

## 7. Marker #5 revised: active-owner PARITY (Batch 5). This is a revenue SENSITIVITY, not an estimate.

**The rule tested:** active owners (those who perform services or materially participate) pay contributions at the labor rates on all of their S-corp and partnership income. That means both the employer-equivalent share and the individual share, with no haircut and no floor. Passive owners stay under the 1% non-wage charge above $400k AGI.

**How it was run:** as an outside calculation in `decision_runs.py` (section 7), not as an Engine switch. The added revenue is pure inflow, because pass-through income is not employer health spending, so it does not interact with outlays or the MOE residual. Adding a row to the Engine would add verification risk and give nothing extra.

**Inputs:**
- **Base:** SOI TY2023 Table 1.4 net income less loss: S corp $707.9B, partnership $283.2B. By AGI band: >$500k $792.4B, $200-500k $171.8B, <$200k $26.9B.
- **Scaling:** scaled to 2026 by the model's wage factor (1.1459), then grown with the CBO wage index.
- **Combined marginal rates (employer-equivalent + individual):** these are bounds per band, not a distribution.

  | AGI band | Low | High |
  |---|---|---|
  | >$500k | 30.75% | 37.25% |
  | $200-500k | 20.08% | 26.75% |
  | <$200k | 18.58% | 20.08% |

- **1% non-wage charge:** parity replaces it on active income. The sensitivity subtracts 1% of active income in the >$500k band (low) or in the >$200k bands (high).

| Active share | Share already in base | Added base 2026 | Added revenue 2026 | 2030 | 10-yr added (on top of D's 1,446) | Min reserve months (D: 0.55) | Equivalent across-the-board rate cut, pts (2026) |
|---|---|---|---|---|---|---|---|
| 30% | 30% / 50% / 70% | 239 / 170 / 102 | 66-81 / 47-58 / 28-35 | 78-95 / 56-68 / 33-41 | 795-973 / 568-695 / 341-417 | 0.70-0.73 / 0.66-0.68 / 0.62-0.63 | 0.31-0.38 / 0.22-0.27 / 0.13-0.16 |
| 50% | 30% / 50% / 70% | 398 / 284 / 170 | 110-135 / 79-97 / 47-58 | 130-159 / 93-113 / 56-68 | 1,325-1,622 / 946-1,158 / 568-695 | 0.80-0.85 / 0.73-0.77 / 0.66-0.68 | 0.51-0.63 / 0.37-0.45 / 0.22-0.27 |
| 70% | 30% / 50% / 70% | 557 / 398 / 239 | 155-189 / 110-135 / 66-81 | 182-222 / 130-159 / 78-95 | 1,855-2,270 / 1,325-1,622 / 795-973 | 0.90-0.97 / 0.80-0.85 / 0.70-0.73 | 0.72-0.88 / 0.51-0.63 / 0.31-0.38 |
| 90% | 30% / 50% / 70% | 716 / 511 / 307 | 199-243 / 142-174 / 85-104 | 233-286 / 167-204 / 100-122 | 2,385-2,919 / 1,703-2,085 / 1,022-1,251 | 0.99-1.09 / 0.87-0.94 / 0.74-0.78 | 0.93-1.13 / 0.66-0.81 / 0.40-0.49 |

The grid spans **$28-243B in 2026** and **$341B-$2.9T over ten years**. No single cell is the estimate.

**Effect on the automatic adjuster.** The added base raises the yield of each adjuster point, so the same revenue as today's +1 pt needs only 1/(1 + 2 x added base / 214.7) pt. That works out to about **0.98 to 0.94 pt (a 0.9% to 6.2% cut)** across the grid. The last column shows the bigger effect: the added revenue equals a permanent across-the-board cut of **0.13 to 1.13 pts** on every rate the adjuster moves.

**Assumptions, not in the ledgers:**
1. **The active/passive split of S-corp and partnership income.** No ledger row has it.
2. **The share already in the base.** This parameter, as framed, is likely wrong for S corps. SOI S-corp net income is the K-1 share *after* officer wages are deducted at the entity, so W-2 wages are not inside the $707.9B. The S-corp overlap is close to 0, and the 50-70% rows understate S-corp revenue. For partnerships, guaranteed payments and general partners' SE income are probably already in the model's SECA base ($573.9B, DER_SECA_BASE). There the overlap is real and its size unknown.
3. **Net of losses.** The base is net income less loss. Parity would charge profitable owners on gross positive income, while losses only offset an owner's own income, so the base is understated by the loss column (not in the ledger).
4. **Rates.** The marginal rates are band bounds; stacking on owners' existing W-2 wages is not modeled.
5. **No behavioral response.** The sensitivity ignores reclassification to passive, conversion to C corporations at the 21% corporate rate, and retained earnings. All of these would lower revenue.
6. **Timing.** Full effect from 2026 is assumed, with no cohort timing.

**Data that would resolve these:**
- IRS SOI individual tabulations that split Schedule E partnership/S-corp income into nonpassive and passive, with gross income and loss shown separately (SOI Table 1.4 source: https://www.irs.gov/pub/irs-soi/23in14ar.xls; the passive/nonpassive split was not checked there).
- SOI S-corporation return data (officer compensation on Form 1120-S) and SOI partnership data (guaranteed payments, SE earnings), to measure the overlap with wages and SECA.
- Treasury/JCT microsimulation with owner-level K-1 linkage, which is the only way to get stacking and behavioral response.

I have not verified which SOI tables publish the passive/nonpassive split, so treat this as where to look, not a citation.

---

## 8. Is Case A a fair proxy for the §25 carve-out (Batch 4)?

**The rule:** in a non-Compact State, the HTF pays nothing for people enrolled in, or eligible under pre-Act rules for, Medicaid/CHIP. Everyone else in the State is covered normally.

**Verdict: yes, Case A is a fair proxy. It overstates the HTF result slightly, by the lost co-pay offset. It understates it by an unquantified amount for eligible-but-unenrolled people.** The coverage-gap population is already in Scenario D and needs no addition. One drafting point (dual eligibles) could change the result by a lot and needs a decision.

| Item | Case A as modeled | Carve-out rule | Effect on Case A |
|---|---|---|---|
| Medicaid/CHIP enrollees' care, LTSS included | HTF avoids their Medicaid PHC plus the Medicare-rate uplift | Same: the State is the only payer | No difference |
| Second-payer wraparound | Not modeled (HTF cost of 0) | Does not exist | No difference. Case A already behaves like the carve-out. |
| Inflows | Loses that share of federal and State Medicaid/CHIP | Same | No difference |
| Co-pay offset | Unchanged: HTF still credited with co-pays from these enrollees | Enrollees are not HTF patients, so no co-pays | **Case A overstates the HTF.** MEPS 2024 at the bill schedule: people with any Medicaid in 2024 would pay $12.0B of $71.3B in co-pays (16.9%); $7.1B excluding dual eligibles. Overstatement is about **$7-13B x the non-joining share** per year (about $12.6B x share in 2026, scaling the 16.9% to the model's $74.7B). At 100% non-joining, the 10-yr total falls from 1,975 to about 1,830-1,890 (rough: the offset grows with Core CPI, about 11.4x the 2026 value over ten years). |
| Eligible but not enrolled under pre-Act rules | HTF pays (their current spending is in the base) | HTF pays nothing | **Case A understates the HTF.** Not quantified: there is no sourced count of eligible-unenrolled people by State in the ledgers. In practice, retroactive Medicaid eligibility shifts much of this care to the State either way. |
| Coverage-gap uninsured (non-expansion States, below 100% FPL, not eligible) | HTF covers them | HTF covers them | **No difference, and already in D.** Their current spending is in the PHC base, and the cost of new coverage falls within the induced-demand line (CBO Option 3, 5.3% of PHC). Adding them again would double count. |
| Dual eligibles (Medicare + Medicaid) | HTF pays their Medicare-covered care; avoids only Medicaid spending | **Ambiguous.** "Enrolled in Medicaid" read literally would also cut duals out of HTF Medicare-equivalent coverage | Drafting fix needed (see below). |

**Coverage-gap scale, context only (not added to the model):**
- KFF counts **1.2 million** uninsured adults in the coverage gap in the 10 non-expansion States. This is 2024 ACS data applied to 2025 eligibility, published July 27, 2026: https://www.kff.org/medicaid/issue-brief/the-coverage-gap-uninsured-poor-adults-in-states-that-do-not-expand-medicaid/
- In MEPS 2024, adults 19-64 below 100% FPL spend on average **$1,025** a year if uninsured all year (n = 233, small sample) and **$10,095** if on Medicaid without Medicare (n = 737). The Medicaid group includes disabled adults, so it overstates the cost of newly covered gap adults.
- **ILLUSTRATIVE upper bound:** 1.2M x about $9,100 ≈ $10.9B/yr (2024 $) of added care. This sits inside the existing induced-demand line rather than on top of it.

**Dual eligibles drafting point:** 12.1M people in MEPS had both Medicare and Medicaid in 2024. Recommend that the carve-out cover only services Medicaid/CHIP would pay under the State plan, with the HTF staying first payer for Medicare-covered services, as Medicare is today. Case A already assumes this. A literal reading that removes duals from the HTF entirely would strip Medicare-equivalent coverage from about 12M people.

**Shortfall paragraph:** under the carve-out, the Case B risk (a State shrinking its program and the HTF picking up the cost) shrinks. Eligibility is frozen at pre-Act rules, so people the State drops stay outside the HTF. The fiscal exposure moves from the HTF to the dropped enrollees, who lose coverage instead. That is a policy consequence the author should see stated.

**Reproduce:**
```sh
cd $WT/Review/build && $PY decision_runs.py          # section 7
cd $SP && $PY -I $WT/Review/build/carveout_meps.py meps meps_dl $WT/Review/build/dcc_meps.py
```

---

## 9. Owner and investment-income options S0-S3. These are SENSITIVITIES, not estimates.

### Comparison (added revenue relative to S0, the central case, $B)

Ranges run from the low to the high assumption case. "No behav." means no behavioral response; "behav-mid" applies the response explained below.

| Scenario | Added 2026: no behav. | Added 2026: behav-mid | Added 2035: no behav. | Added over 10 yrs (D = 1,446): no behav. / behav-mid | Lowest reserve months (D = 0.55) | Constant rate cut that keeps reserves at or above the central path (pts) | Constant rate cut that holds the 0.4/0.75/1.0 floor (pts) | Share of added liability on returns under $200k AGI |
|---|---|---|---|---|---|---|---|---|
| **S0** central (1% non-wage charge) | 0 | 0 | 0 | 0 | 0.55 | 0 | 0.04 | n/a |
| **S1** work parity | 125-363 | 112-328 | 177-513 | 1,505-4,360 / 1,342-3,936 | 0.83-1.36 | 0.50-1.36 (behav-mid 0.44-1.24) | 0.54-1.42 | 6% (low) to 6.5% (high) |
| **S2** S1 + income is income | 446-635 | 389-559 | 629-895 | 5,351-7,616 / 4,674-6,704 | 1.54-1.96 | 1.58-2.18 (behav-mid 1.40-1.95) | 1.63-2.24 | 9.4-10.5% |
| **S2b** S2 above $400k AGI only | 361-560 | 313-492 | 509-790 | 4,328-6,716 / 3,757-5,904 | 1.35-1.80 | 1.32-1.97 (behav-mid 1.16-1.77) | 1.37-2.04 | about 2-4% (S1 part only) |
| **S3** literal owner-only | 154-603 | 139-559 | 217-851 | 1,849-7,238 / 1,667-6,709 | 0.90-1.89 | 0.61-2.19 (behav-mid 0.55-2.05) | 0.65-2.26 | 6% |

- Each "cut" is the number of points that can come off every Payer rate, every nonzero individual bracket and the Retirement Income rate, held constant for 2026-2035. The revenue per point is the model's row ($214.7B in 2026), plus the added base times the share of rates it bears.
- The two largest ranges come from assumptions, not data: the active share (for S1 and S3) and the S3 portfolio ratio for partnerships (0.25 to 2.07).
- The mid case (S1 218, S2 523, S2b 440, S3 303 in 2026, no behavior) is one cell of the grid, **not the estimate**.

### Sources actually opened
- **IRS SOI, Table 1.4, All Returns: Sources of Income, Adjustments, and Tax Items, by Size of AGI, TY2023:** https://www.irs.gov/pub/irs-soi/23in14ar.xls. The columns used are now in `Review/working/data/soi_ty2023_t14_sources_by_agi.csv` and include: taxable and tax-exempt interest, ordinary dividends, capital gain distributions, Schedule D net gain and loss, rent+royalty net income and loss, partnership and S-corp net income and loss with return counts, and estate/trust. This table has **no passive/nonpassive split** and **no age**.
- **IRS SOI partnership Table 5, Partnerships with Income (Loss) Allocated to Partners, TY2023:** https://www.irs.gov/pub/irs-soi/23pa05.xlsx. Income allocated to individual general partners is $110.7B, and to individual limited partners $436.7B. The general-partner share, **20.2%**, is used as the *floor* of the partnership active share, since LLC members who work are often reported as limited partners. Separately stated items (interest, dividends, royalties, capital gains, §1231 and rental) are 2.07x ordinary business income plus guaranteed payments, for all partners together.
- **IRS SOI partnership Table 1, TY2023:** https://www.irs.gov/pub/irs-soi/23pa01.xlsx. This was used to check the Table 5 totals.
- **IRS SOI S-corporation table, Returns of Active Corporations, Form 1120S, TY2017** (the newest file linked on the SOI S-corporation page I opened): https://www.irs.gov/pub/irs-soi/17co24ccr.xlsx. Portfolio plus rental income distributed to shareholders is 0.204x trade-or-business net income. Officer compensation of $293.2B is deducted before the $480.0B of business income, so S-corp K-1 income on Table 1.4 already excludes owners' W-2 pay.
- **CBO Working Paper 2012-09**, Dowd, McClelland and Muthitacharoen, "New Evidence on the Tax Elasticity of Capital Gains." Preferred persistent elasticity -0.79, transitory -1.2. Read through the archived page http://web.archive.org/web/2021id_/https://www.cbo.gov/publication/43334, because cbo.gov returned 403.
- **Not opened or not found:** any SOI table that splits Schedule E partnership/S-corp income into passive and nonpassive, or any SOI table by age. The SOI by-age tables (from information returns) linked on the AGI page are TY1998 only. I did not fill either gap with a figure.

### Method
- **Unit of calculation.** Every return in a SOI AGI bin is treated as the bin average. Incomes are scaled to 2026 with the model's wage factor (1.1459) and charged at the 2026 schedules. The individual schedule is 0% up to $16,758, then 8% / 9.5% / 12% / 15% at $100k / $1M / $10M. The Payer schedule is 10.58% / 17.25% / 21.25% / 25.25% at $200k / $500k / $1M.
- **Stacking.** Added income is stacked at the top of AGI. Growth from 2026 to 2035 follows the CBO wage index; capital income is more volatile than that.
- **Removing S0's 1% charge.** Each scenario removes the 1% charge on the income it moves to labor rates, using the lesser-of rule above $400k.
- **S1:**
  - **Base:** active owners' partnership and S-corp income from Table 1.4. Guaranteed payments are included in partnership income.
  - **Active shares:** S corp 50 / 70 / 90% (assumption). Partnership 20.2% (SOI floor) / 40 / 60% (assumption).
  - **Overlap:** the share of active partnership income already in the model's SECA base is set at 50 / 25 / 0% (assumption).
  - **Losses:** the low case uses income net of losses; mid and high use gross net income.
  - **Payer share:** charged per owner from $0 in low and mid, and stacked on AGI in high.
- **S2:** S1 plus a §1411-style NII base for everyone at the individual schedule only:
  - **Included:** taxable interest, ordinary dividends, capital gain distributions, net Schedule D gain, rent+royalty net, estate/trust net, and passive owners' pass-through income.
  - **Excluded, with reasons:**
    - Tax-exempt interest, because §1411 excludes it and it is not in AGI.
    - Pension, IRA and annuity distributions, because §1411 excludes qualified-plan distributions; nonqualified annuities cannot be separated in Table 1.4, and these are already charged under §5(a)(6).
    - §121 home-sale gain within the exclusion, which is not reported on Schedule D anyway.
    - Ordinary gains on non-capital property (Form 4797), which are mostly active business assets.
    - Social Security.
  - **Bracket overlap:** NII and S1 business income are each priced as the top slice, which slightly overstates S2 where both are present.
- **S2b:** labor rates apply only to the lesser of NII or AGI over $400k.
- **S3:** S1 plus active owners' separately stated items (interest, dividends, capital gains, rents) at both labor shares. The partnership ratio is 0.25 (assumption) / 1.0 (assumption) / 2.07 (the SOI all-partner ratio). The S-corp ratio is 0.204 (SOI TY2017).

### Behavioral response
- **Capital gains:** realizations scale by (new rate / current rate)^ε, with ε = -0.79 for behav-mid and -1.2 for behav-high (CBO WP 2012-09). The current rate is the statutory long-term capital gains rate plus NIIT plus 1%, by AGI: 15% / 18.8% / 24.8%. No response is applied below $100k AGI.
- **Shifts out of the business base** (to C corporations, retained earnings or passive status): 0 / 10 / 25% of the added business base. **ASSUMPTION; no cited elasticity.**
- **Shifts out of other NII** (into tax-exempt bonds, deferral and similar): 0 / 5 / 15%. **ASSUMPTION.**
- Behavior lowers S2 by about 13-25%, and S1 and S3 by about 7-27%. Not modeled: the federal income-tax revenue lost from lower realizations, and timing effects such as realizing gains before the effective date.

### Who pays: S2, added liability, 2026 $B, mid case, no behavior

| Band | <$100k | $100-200k | $200-500k | $500k-1M | $1-10M | >$10M |
|---|---|---|---|---|---|---|
| S2 mid | 19.2 | 36.8 | 69.5 | 53.5 | 183.1 | 161.3 |

- Returns under $200k AGI carry **9-11% of S2's added liability** and **16% of S2's added NII base** (SOI). Their share is lower than their base share because of the exemption amount and the 8% bottom rate.
- **Retirees: not supportable from SOI**, which has no age split in the tables available. MEPS 2024 proxy (`nii_meps.py`):
  - People 65+ hold **43%** of reported interest, dividends, sales and trust/rent income.
  - People 65+ or receiving Social Security, pension or IRA income hold **56%**.
  - People 65+ in families under $200k hold **25%**.
- **Low confidence:** MEPS reports only $948B of these items and top-codes them. Its under-$200k share is 51%, against 16% in SOI, so MEPS badly overstates lower incomes. The retiree share is probably overstated too, by an unknown amount.
- The political risk is real either way: most interest and dividend income of middle-income households belongs to retirees. S2b removes nearly all of the under-$200k exposure and keeps about 80-88% of S2's revenue.

### Distortions: rental income under S0-S3

| Person | S0 | S1 | S2 | S3 |
|---|---|---|---|---|
| Active partner in a rental partnership | 1% above $400k AGI on rental income (rental income is separately stated, not ordinary business income) | **Same as S0.** S1 reaches only ordinary business income and guaranteed payments, so a pure rental partnership pays nothing more. Any management fee taken as a guaranteed payment pays labor rates. | Individual schedule (8-15%) on rental income, the same as everyone else | **Both labor shares (about 18.6% to 40%) on all rental income** |
| Passive investor in the same partnership | 1% above $400k | 1% above $400k | Individual schedule (8-15%) | 1% above $400k |
| Individual owning rental property directly | 1% above $400k (Schedule E rental is NII) | 1% above $400k | Individual schedule (8-15%) | 1% above $400k |

- **S3** creates a wedge of up to about 39 points between the working owner and both the passive investor in the same entity and the direct owner. That rewards holding property directly or reclassifying as passive. The anti-conversion backstop would be tested hardest here.
- **S2** treats all three the same on rental income. It is the only option that is neutral across entity form and participation. Its cost is that it also reaches ordinary savers above $16,758 of total covered income.
- **S1** is neutral between a passive partner and a direct owner. It leaves the working rental owner at 1% unless the bill treats rental as a trade or business, which §1411 does only for real-estate professionals.

**Confidence.** The SOI bases are high-confidence for TY2023. The active shares, partnership overlap, S3 portfolio ratio and shift assumptions are not in any ledger and drive most of the range. A credible point estimate needs SOI or Treasury microdata linking K-1s to owners, with material-participation status, Form 8960 lines and age.

**Reproduce:**
```sh
cd $WT/Review/build && $PY decision_runs.py | sed -n '/=== 9/,$p'
cd $SP && $PY -I $WT/Review/build/nii_meps.py meps
```

---

## 10. National replacement vs Compact; the unmodeled carve-out pieces

### CORRECTION: what each earlier case assumed

| Case (section) | Federal Medicaid/CHIP money for non-joining States | State share | HTF outlays for their Medicaid/CHIP people |
|---|---|---|---|
| Case A (sec 1, ST25/50/100) | **Lost** (not redirected) | Lost | HTF avoids their Medicaid/CHIP PHC (State pays first) |
| Case B (sec 1, "adverse") | **Lost** | Lost | HTF pays everything (State cut or dropped its program) |
| National replacement (10a, new) | **Redirected to the HTF in every State** | Lost only for non-joiners | HTF pays everything (outlays as in D) |

The 4.2-4.8-point figure (Case B at 100%) is **not** the exposure for a national replacement, because Case B also removed the federal money. For a national replacement only the State share is at risk. At 100% non-joining that needs **+1.51 pts** (to hold the floor) to **+1.78 pts** (to hold the central path) as a constant rate increase. The year-by-year figures are below.

### 10a. National replacement

- **Definition:** federal Medicaid/CHIP matching for Essential Services ends in every State, and the certified federal amounts go to the HTF. The HTF covers all Medicaid/CHIP-eligible residents (outlays = D). The State Contribution comes only from Compact States.
- **State share used:** the State Medicaid piece the model already carries (the 2026 State share indexed by Core CPI), plus 28.7% of CHIP. The 28.7% is the CHIP State share in CY2024 NHE (NHEP-024 / (NHEP-018 + NHEP-024)); the model's Medicaid line does not split CHIP.
- **Rate basis:** the same revenue-per-point row as before ($214.7B in 2026, $355.4B in 2035; +1 pt on every Payer rate, nonzero individual bracket and the Retirement Income rate). Each figure is the smallest **constant** change over 2026-2035 that holds (a) the 0.4/0.75/1.0 floor or (b) reserves at or above the central path. A negative number means room to cut.

| Not joining | State share lost = windfall to non-joining States, $B 2026 → 2035 | Balance 2026 / 2030 / 2035 | 10-yr (D = 1,446) | Min months | Pts to hold floor | Pts to hold central path |
|---|---|---|---|---|---|---|
| 0% | 0 | -26.4 / 4.4 / 497.4 | 1,446.0 | 0.55 | -0.04 | 0.00 |
| 10% | 38.3 → 47.3 | -64.7 / -37.8 / 450.0 | 1,018.7 | 0.31 (2030) | **+0.12** | **+0.18** |
| 25% | 95.8 → 118.4 | -122.2 / -101.0 / 379.0 | 377.7 | -0.33 | **+0.35** | **+0.45** |
| 50% | 191.5 → 236.7 | -217.9 / -206.4 / 260.6 | -690.6 | -1.59 | **+0.73** | **+0.89** |
| 100% | 383.0 → 473.5 | -409.4 / -417.2 / 23.9 | -2,827.1 | -4.57 | **+1.51** | **+1.78** |

**Same runs with the S2b owner and investment-income SENSITIVITY added as inflow** (section 9, low and high cases, no behavioral response). These are not estimates.

| Not joining | 10-yr: S2b low / S2b high | Min months: low / high | Pts to hold floor: low / high | Pts to hold central path: low / high |
|---|---|---|---|---|
| 0% | 5,774 / 8,162 | 1.35 / 1.80 | -1.37 / -2.04 | -1.32 / -1.97 |
| 10% | 5,347 / 7,735 | 1.27 / 1.71 | -1.24 / -1.91 | -1.19 / -1.85 |
| 25% | 4,706 / 7,094 | 1.14 / 1.58 | -1.04 / -1.71 | -0.99 / -1.66 |
| 50% | 3,638 / 6,026 | 0.93 / 1.37 | -0.70 / -1.39 | -0.66 / -1.35 |
| 100% | 1,501 / 3,889 | 0.50 / 0.95 | -0.01 / -0.73 | +0.09 / -0.69 |

Even S2b's low case roughly covers a national replacement in which *no* State pays its share: the result is back at about the central path. With behavioral response, S2b is about 12-13% lower at the mid elasticities and about 25% lower at the high ones (section 9).

**What else changes**
- **Windfall:** non-joining States keep their State share, $383B (2026) to $474B (2035) at 100%, scaled by the share.
- **Admin:** under national replacement the State Medicaid administration that Compact States would shed continues in non-joining States, outside the model.
- **Behavior:** the free-rider incentive is strong. Joining costs a State its State share and gains it nothing its residents don't get anyway.

### 10b. The unmodeled pieces of the carve-out (Case A, State pays first; wt-bill `decision-edits` §25(c)(2)-(6))

**Method.** `carveout_tier_meps.py` uses MEPS 2024 for non-Medicare Medicaid/CHIP enrollees (any Medicaid in 2024, no Medicare): 66.0M weighted people. Duals keep full HTF coverage under (c)(7)(A). Eligible-but-unenrolled people cannot be identified in MEPS, so they are not included, which understates the base tier.

| Piece | Source and treatment | 2026 $B at 100% not joining: low / high |
|---|---|---|
| Base tier: preventive visits and vaccinations ($19.7B in MEPS 2024) + primary-care visits ($6.5B) | MEPS paid amounts x 1.333 to HTF rates (Medicaid-to-Medicare physician fee index 0.75, ledger PR-25) | included below |
| Base tier: emergency care | Low: ER visits ($15.6B) at x1.0. High: plus inpatient stays admitted through the ER ($39.5B) at x1.282 (PR-26 base-rate 78%; net payment ~106% gives the low) | included below |
| Base tier: communicable-disease control | Low: 0. High: all MEPS events linked to infectious-disease conditions (CCSR INF*; $7.9B), an upper bound | included below |
| **Base tier total** | Grown 2024→2026 by PHC (NHE-152 / NB-01 = 1.142) | **57.8 / 132.3** |
| Emergency delivery | 3,628,934 US births in 2024 (CDC NCHS FastStats, https://www.cdc.gov/nchs/fastats/births.htm) x 40% financed by Medicaid (KFF, 2024, https://www.kff.org/medicaid/issue-brief/medicaid-coverage-for-women/) x emergency share 50% / 100% (**ASSUMPTION**; under EMTALA active labor is an emergency, scheduled deliveries are not; no sourced split was opened) x $10,329 per birth stay (MEPS 2024 mean, **n = 52, low precision**) x hospital uplift 1.0 / 1.282 | **8.6 / 22.0** |
| HTF admin and innovation on these outlays | x 1.07 (model rates) | |
| State reimbursement (primary care + emergency delivery) | State share 50% / 10%. 50% is the maximum State share at the 50.00% FMAP floor (KFF FY2027 FMAPs: 50.00% in 10 States up to 77.32% in Mississippi, https://www.kff.org/medicaid/state-indicator/federal-matching-rate-and-multiplier/). 10% is expansion adults at the 90% match, from statute; I did not open a source for it. | **-9.3 / -3.2** |
| **Net HTF cost** | | **61.8 / 161.8** |
| Lost co-pay offset | Carved-out people pay no HTF co-pays. MEPS: $7.08B of $71.3B, scaled to the model's co-pays, grown by Core CPI | **7.4** |
| Individual share from carved-out people | Already in Case A and in D (contributions are charged on all wages); no change. For scale, MEPS puts this group's 2024 wages at $718B. | 0 |

Non-joining States are assumed to have enrollees, births and costs in proportion to their share of State funds. The added outlays are put outside the Aggregate Outlay Cap, which is conservative; inside the cap they would instead force §5(j) cuts.

**Case A updated** (10-yr balance, $B; min reserve months):

| Not joining | Earlier Case A | Updated, low | Updated, high |
|---|---|---|---|
| 25% | 1,556.6; 0.61 | 1,340.9 (-216); 0.57 | 1,025.1 (-532); 0.41 |
| 50% | 1,667.2; 0.68 | 1,235.8 (-432); 0.59 | 604.2 (-1,063); 0.06 (breaches 0.4) |
| 100% | 1,975.4; 0.83 | 1,112.5 (-863); 0.61 | -150.6 (-2,126); -0.81 |

**Read this way:**
- The earlier finding that non-participation *helps* the HTF under the carve-out holds only in the low case.
- In the high case, which includes inpatient stays admitted through the ER, infectious-disease care and 100% emergency deliveries, the carve-out costs the HTF up to $2.1T over ten years at 100% non-joining.
- The swing comes mostly from how "emergency care" in (c)(3)(A) is read. If it ends at ER screening and stabilization, the cost is near the low case. If it includes the admission that follows, the cost is near the high case.
- A drafting clarification there is worth more than any other parameter in this section.

**Data limits:**
- MEPS covers only the civilian noninstitutionalized population and under-reports hospital spending, so all MEPS-based amounts are likely understated.
- The emergency share of deliveries and the reimbursement mix by eligibility category are assumptions.
- Services missing from a frozen State plan, which the HTF pays under (c)(2), are not quantified.

**Reproduce:**
```sh
cd $SP && $PY -I $WT/Review/build/carveout_tier_meps.py meps meps_dl $WT/Review/working/data/carveout_base_tier_meps2024.csv
cd $WT/Review/build && $PY decision_runs.py | sed -n '/=== 10a/,$p'
```

---

## 11. Carve-out on the author's narrow reading of §25(c)(3)(A)

**What changed from section 10b:**
- "Emergency care" is now ER screening and stabilization only. The inpatient admission that follows is paid by the State, so the inpatient stays admitted through the ER ($39.5B in MEPS 2024) are removed from the high case.
- Base-tier services carry the normal §4(d) co-pays, so the lost-co-pay offset ($7.4B at 100%) is dropped. This slightly favors the HTF, because carved-out people pay no HTF co-pays on the services the State pays.
- The State repays its FMAP share of primary care and emergency delivery within 90 days. No timing effect is modeled.
- Everything else is as in 10b: MEPS 2024 non-Medicare Medicaid/CHIP enrollees, the same price uplifts, the same delivery count and cost, and costs scaled by the share of State funds.

| 2026 $B, 100% not joining | Low | High |
|---|---|---|
| Base tier: preventive + primary visits (x1.333), ER visits (x1.0 / x1.282), communicable-disease events (0 / all linked, x1.282) | 57.8 | 74.4 (10b: 132.3) |
| Emergency delivery: 50% / 100% emergency share (ASSUMPTION), $10,329 per birth stay (MEPS, n = 52) | 8.6 | 22.0 |
| State reimbursement: 50% / 10% State share | -9.3 | -3.2 |
| **Net HTF cost** (with admin and innovation, x1.07) | **61.8** | **99.9** (10b: 161.8) |
| Lost co-pays | 0 (10b: 7.4) | 0 (10b: 7.4) |

| Not joining | Case A (sec 1) | 10b, low / high | **11 (narrow), low / high** |
|---|---|---|---|
| 25% | 1,556.6; 0.61 mo | 1,340.9; 0.57 / 1,025.1; 0.41 | **1,361.5; 0.57 / 1,241.2; 0.55** |
| 50% | 1,667.2; 0.68 | 1,235.8; 0.59 / 604.2; 0.06 | **1,277.0; 0.60 / 1,036.5; 0.49** |
| 100% | 1,975.4; 0.83 | 1,112.5; 0.61 / -150.6; -0.81 | **1,195.0; 0.65 / 713.9; 0.24** |

Each cell gives the ten-year balance ($B) and the minimum reserve months. With the narrow reading, the 0.4-month floor holds at 25% and 50% non-joining in both cases. At 100% it holds in the low case and is breached in the high case (0.24 months).

**What drives the range now.** I swung one input at a time from a midpoint (100% not joining, 2026 net cost $B). No single assumption dominates; the four swings are about the same size:

| Assumption | Net cost, low → high |
|---|---|
| ER and hospital price uplift (1.0 to 1.282) | 73.6 → 83.1 |
| Communicable-disease scope (none to all linked events) | 72.9 → 83.9 |
| Emergency share of deliveries (50% to 100%) | 74.6 → 82.1 |
| State reimbursement share (50% to 10%) | 73.5 → 83.3 |

Each moves the 2026 net cost by about $8-11B. The ER share of emergency-condition spending, which was the large driver before, is now fixed by the text. The stable core is about $58B of preventive, primary-care and ER-visit spending that the HTF bears in every case. The main data gap is still that MEPS understates hospital spending and cannot identify eligible-but-unenrolled people, so these costs are likely understated.

**Reproduce:** `cd $WT/Review/build && $PY decision_runs.py | sed -n '/=== 11/,$p'`
