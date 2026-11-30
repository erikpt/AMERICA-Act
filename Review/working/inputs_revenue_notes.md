# Revenue-side input ledger: notes

Companion to `inputs_revenue.csv` (363 rows, 9 UNVERIFIED). All row IDs below refer to that file. Retrieved 2026-11-29.

**Data vintages.** BEA NIPA flat files were last modified 2026-11-25. IRS SOI TY2023 tables are from Pub. 1304 (March 2026). TY2023 is the latest year SOI has published by AGI size. The SSA wage distribution is for 2023. ssa.gov blocks automated fetches, so it was read from a Wayback copy of the ssa.gov page. No 2024 or 2025 distribution could be retrieved. Other vintages:

- 2026 OASDI Trustees Report
- CMS NHE 2024 historical tables (Dec 2025) and NHE 2025–34 projections (Jun 2026)
- MEPS 2024 Full-Year Consolidated file HC-256 (Aug 2026, updated 2026-11-23)
- KFF EHBS 2026 (2026-10-22)
- HHS 2026 poverty guidelines

**Blocked sources.** cbo.gov, jct.gov, ssa.gov and the CMS Trustees Report tables block automated access. Figures from those sources are either UNVERIFIED or taken from a named secondary source (Med confidence).

---

## (a) Effective employer rate and AMERICA payroll revenue

**What the model implies.** Employer MOE of $665.3B at 5% gives a payroll base of **$13,306B** (`MODEL_BASE`). That base matches real 2026 NIPA wages and salaries: **$13,447B**, the Q1–Q3 2026 SAAR average (`DER_WS_2026`). OMB projects $13,607B (`OMB_WS_2026`).

The implied employer rate is (2,617 − 7% × 13,306) / 13,306 = **12.67%** (`MODEL_EMP_RATE`).

**What the real wage distribution gives.** Source: SSA 2023 net compensation, 173.7M earners and $11,103B in wages. The four employer brackets are applied as per-worker marginal rates: 9.33% up to $200k, 16% for $200–500k, 20% for $500k–1M, and 24% above $1M.

Wages above a threshold T are computed as Σ n_bin × (avg_bin − T). Bins sit wholly above T, except for the one bin that straddles T, where earners are assumed to be spread evenly. The SSA bins break exactly at $200k, $500k and $1M, so the nominal case needs no interpolation.

| Share of total wages in bracket | Nominal 2023 thresholds | Thresholds deflated to 2026 wage level (÷1.1416) |
|---|---:|---:|
| ≤ $200k @ 9.33% | 87.80% | 86.05% |
| $200k–500k @ 16% | 7.12% | 8.23% |
| $500k–1M @ 20% | 2.14% | 2.42% |
| > $1M @ 24% | 2.94% | 3.30% |
| **Effective employer rate** | **10.46%** | **10.62%** |

- The deflator is F = 72,800.33 × (75,246.70 / 72,025.07) / 66,621.80 = 1.1416. That is the actual 2025 AWI grown by the Trustees' 2025→26 AWI growth, divided by the 2023 AWI (`DER_F_2023_2026`).
- Check on the 2023 figures: 6.79M earners were at or above $200k, 0.99M at or above $500k, and 0.23M at or above $1M (`SSA_N_GE*`).
- **Alternative reading ("AGI").** The bill keys the brackets to "AGI", which could mean tax-unit AGI. I tested this with SOI TY2023: for each AGI bin, take the schedule's average rate at the bin's mean AGI and apply it to that bin's wages. The result is **11.03%** (`DER_EMP_RATE_AGI`).
- Even under the AGI reading, applying the top marginal rate to all wages of high-AGI households would not plausibly reach 12.7%. Only 14.4% of return wages are on returns with AGI over $500k, and 36% are on returns with AGI over $200k (`SOI_WAGES_*`).

**Employee side.** The model applies 7% to the whole base. Under the bill, people in households below 105% of FPL owe 0%. MEPS 2024 puts **10.9M wage earners** in families below 105% FPL. They earn **1.03% of wages**. Exempting them costs about $9–10B, which is immaterial.

An individual-earnings test would instead exempt 36.3M low earners holding 2.0% of wages (`DER_SSA_LT105_INDIV`). The household test is what the bill says.

**Recomputed payroll revenue, 2026 ($B):**

| Case | Base | Employer rate | Employer $ | Employee 7% net of <105% FPL | **Total** | vs model 2,617 |
|---|---:|---:|---:|---:|---:|---:|
| Model base, per-worker brackets | 13,306 | 10.62% | 1,413 | 922 | **2,335** | **−282** |
| NIPA 2026 W&S, per-worker | 13,447 | 10.62% | 1,428 | 932 | **2,360** | −257 |
| W-2 (SSA net comp) basis, per-worker | 12,723 | 10.62% | 1,351 | 881 | **2,233** | −384 |
| Model base, AGI-keyed brackets | 13,306 | 11.03% | 1,467 | 922 | **2,389** | −228 |

- The W-2 basis is SSA 2023 net compensation scaled by NIPA wage growth from 2023 to 2026: 11,103 × 13,447 / 11,735.
- It is relevant because NIPA wages include amounts that never appear on a W-2: imputed items, non-filers' wages and misreporting adjustments. A payroll levy collects on W-2 wages. SOI return wages are lower still ($10,204B in TY2023) because pre-tax deferrals are excluded.

**Bottom line.** Payroll revenue is overstated by roughly **$230–380B a year, with $260–280B as the central estimate**. The gap comes almost entirely from the employer rate: about 10.6%, not 12.7%.

**Possible origin of the $2,617B (not confirmed).** It is close to a flat 16.33% (9.33% + 7%) applied to about $16.0T. That is roughly total compensation of employees, which runs $16.3T in 2026 (`DER_COMP_2026`). If that is how the figure was built, the payroll line and the MOE line use different bases: compensation for one and wages for the other.

**Not in the model's inflow table** (each is a separate addition):

- **SECA.** Net SE earnings are about $574B in TY2023. This is derived from $81.1B of SE tax, so it is Low confidence and an understatement above the cap. At roughly 17.6% combined, that is about **+$100B** if not already in the base.
- **1% non-wage contribution, AGI over $400k.** The base is $2.03–2.51T in TY2023, giving **+$20–25B** (`DER_NONWAGE_1PCT`). The range runs from AGI over $500k up to the whole $200–500k bin. It ignores the $25k de minimis and the Form 8960 definition.

## (b) Tax units and AGI vs the microsim

Source: IRS SOI TY2023, Table 1.4 / Table 1.2.

| AGI tier | Microsim units | SOI returns | Microsim avg AGI | SOI avg AGI |
|---|---:|---:|---:|---:|
| < $75k (incl. no-AGI) | 78.0M | **103.7M** | $45,000 | **$30,947** |
| $75k–200k | 39.0M | **43.4M** | $120,000 | **$119,528** |
| $200k–500k | 10.4M | **11.0M** | $280,000 | **$287,872** |
| > $500k | 2.6M | **2.58M** | $1,200,000 | **$1,449,652** |
| **Total** | 130M | **160.6M** | AGI $14.2T | **AGI $15.29T** |

- **Low tier.** The microsim understates units by 25.7M and overstates average AGI. Real low-tier units are poorer, so the 5%-of-AGI cap (about $1,550 at $30.9k) binds more often. Their utilization is also higher: MEPS shows ER, inpatient-night and Rx rates rising as income falls.
- **The 160.6M returns** include dependent filers, who would sit inside a parent's household under a household test. They also exclude non-filers. Both points argue for tabulating co-pays by household (MEPS family) rather than by return.
- **Household thresholds.** The low tier is ≤$75k for an individual and ≤$150k for a household. There are 6.97M joint returns at $75–100k, and an unknown share of the 18.9M joint returns at $100–200k fall at or below $150k. All of these move to low-tier co-pays, which shrinks the mid tier. SOI bins do not split at $150k, so that share is unquantified.
- **Net effect on co-pays.** Holding the model's per-unit co-pays constant, the real counts give about $64B instead of $55.2B. The household reclassification pushes the figure back down. Either way, co-pays are under 1.2% of inflows and not consequential.
- **Utilization inputs.** Per-person rates by FPL group are in rows `MEPS_U*`. No ambulance data was available (UNVERIFIED).
- **Exempt utilization.** Preventive visits are 24% of office-based plus outpatient visits, and pediatric visits are 13.7%; together they are 34.3%. Of primary-care MD visits, 57% are preventive.

## (c) Employer ESI spending vs the 7.5% MOE

| Measure | $B | % of 2026 NIPA wages ($13,447B) |
|---|---:|---:|
| Employer ESI premiums 2026 (NHE projections: private 865 + federal 56 + state/local 288) | **1,209** | **8.99%** |
| Employer ESI premiums 2024 (NHE actual, all employers) | 1,047 | — |
| NIPA employer group health contributions 2025 | 1,028 | 7.92% of 2025 wages |
| Bill full-rate MOE, 7.5% × model base | 998 | 7.42% |
| Model Year-2 MOE at 5% | 665 | 4.95% |
| Employer payroll contribution (recomputed, about 10.6%) | ~1,413 | ~10.5% |

- **The "greater of" clause.** §5(a)(5)(A) sets MOE at the greater of 7.5% of payroll or prior-year inflation-adjusted health spending, per employer. Summed across employers, that is at least max(Σ7.5% × payroll, Σspend), which is at least **$1.21T**.
- So the model's $998B at full rate understates MOE as the bill is written. The model's own §7(a) phase-in (5% → 6.25% → 7.5%) only makes sense if clause (ii) is phased in too. The bill text in §5(a)(5) does not say that.
- **Total employer burden.** If MOE and the employer payroll contribution are additive, employers pay about 7.5–9% plus about 10.6%, or **18–20% of wages**. That compares with about **9% today**, an increase of roughly $1.2–1.4T a year.
- **Tax exclusion.** The JCT income-tax expenditure for the ESI exclusion is $240B in FY2026 (`JCT_ESI_EXCL_FY2026`, via CRFB). Payroll-tax effects are excluded.

## (d) The most consequential model assumption

1. **Whether MOE is additive to the employer payroll contribution.** §5(a)(5)(A) says: "Credits avoid double-payment against employer AMERICA Act payroll liability." Read literally, MOE paid is credited against employer payroll liability. Recomputed employer payroll (about 10.6%) exceeds the 7.5% MOE, so MOE would then add little or no net revenue. The model counts the two as separate inflows.
   - That puts **$665B (Year 2) to about $1.0–1.2T (full rate)** of inflows at risk.
   - This is a drafting ambiguity, not a data question. Of all the inputs here, it can move the operating balance the most.
2. **The employer effective rate.** The model implies 12.7%; the real distribution gives 10.6% (11.0% under the AGI reading). The cost is **−$230 to −$380B a year**, about −$280B centrally. That alone turns the Year-1 operating balance of +$62B into roughly −$220B.
3. **The payroll base definition.** Using NIPA wages rather than W-2 wages adds about $100B a year of employer and employee revenue that a payroll levy would not collect.
4. **Smaller items, roughly offsetting:**
   - SECA possibly omitted: about +$100B
   - 1% non-wage contribution omitted: +$20–25B
   - HI payroll: model $413B vs $403.2B actual in 2025 (CRS); plausible for 2026, and the 2026 Trustees projection is UNVERIFIED
   - HI opening balance: model about $225B vs **$255.7B** at end-2025 (CRS)
   - Medicare Parts B+D general revenue: model $750B vs **$571.7B** in 2025 (CRS, 422.9 + 148.8). This is outside this ledger's scope but is a further −$180B on the inflow side.
   - Co-pays: ±$10B
