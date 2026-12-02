# AMERICA Act Financials: One Page

> **Status: modeled estimate, not an official score and not independent.** Built from public data (CMS, BEA, SSA, IRS SOI, CBO, MedPAC, KFF). Calendar: 2026 = Plan Year 2, treated as fully phased in for modeling; the model does not phase coverage by cohort the way Section 4(f) of the bill does. An earlier version of this note used different timing and rate assumptions; the figures here replace it.

## Central case summary (billions, nominal)
| | 2026 | 2030 | Ten-year |
|---|---:|---:|---:|
| Total inflows | 5,379 | 5,952 | 62,284 |
| Total outlays | 5,405 | 5,947 | 60,838 |
| **Operating balance** | **−26** | **+4** | **+1,446** |
| Reserves, end of year | 249 | 356 | |
| Months of outlays | 0.55 | 0.72 | |

## Financing
1. **Contributions on gross pay, W-2 and 1099 alike.** Marginal rates per worker. Payer (employer) share 10.58% on pay to $200k, 17.25% to $500k, 21.25% to $1M, 25.25% above (about 11.9% of pay on average). Individual share 0% on the first $16,758 (105% of the one-person poverty line, 2026), 8% to $100k, 9.5% to $1M, 12% to $10M, 15% above (about 6.9% of pay on average). 401(k)-type deferrals are excluded from pay, and the self-employed exclude their own solo-401(k)/SEP/SIMPLE contributions up to the same limits. Employer plan contributions are also excluded. Contractors' payers pay the employer share; the contractor pays the individual share. Self-employed with no payer pay both. The model's central case charges a separate 1% on investment and pass-through income of households above $400,000 AGI. The bill now differs (§5(a)(2)(B)–(C)): active owners of S corporations and partnerships pay the labor rates on ordinary business income and guaranteed payments, and households above a bracketed $400,000 AGI pay the individual-share rates on net investment income in place of the 1%. Those changes are not in the central case. 2026: payer share $1,532B, individual share $892B, self-employed $119B, 1% non-wage $26B.
2. **Retiree contribution** on pensions, annuities and taxable retirement-account distributions (not Social Security or SSDI benefits): 6% (draft; a range of 6% to 7.5% is under consideration) to $100k, then the individual schedule; up-to-$100k portion capped at 10% of Social Security/SSDI benefits. Phased in over Plan Years 2–6, about $60B in 2030 at full phase-in, $73B by 2035.
3. **Medicare realignment:** HI payroll tax ($420B in 2026) and Parts B/D general revenue ($662B) move into the HTF. Beneficiary B/D premiums phase out by Plan Year 6 ($263B of premium, clawback and HI benefit-tax inflows in 2026, $92B by 2030).
4. **Medicaid and CHIP redirection:** federal plus State money, $1,095B in 2026, assuming every State joins a voluntary State Participation Compact.
5. **Employer MOE (provisional, credited not stacked):** a Payer owes the greater of its payer share or a declining share (100/90/75/50/25/0% over Plan Years 2–7) of its prior health spending. Counted above the payer share: $184B in 2026, $138B in 2027, $77B in 2028, $16B in 2029, about zero from 2030.
6. **Co-pays** ($75B in 2026, $69B in 2027 after the chronic-condition exemption in §4(d)(7)(D), which waives an assumed 10% of co-pay inflow from Plan Year 3; see the microsim note) and ACA premium tax credits ($112B in 2026; the bill starts redirecting these in Plan Year 3, so the model's 2026 figure is early).

## Cost side
- **Aggregate Outlay Cap (§5(j))** is a hard ceiling: prior-year outlays (adjusted for new enrollees and new benefits) × (1 + Core CPI + a phased increment). Overruns cut the Innovation Fund and part of CHEF first, then provider updates, starting with any sector over its target and then pro rata.
- **Savings** (administrative simplification, site-neutral payment, drug pricing, global hospital budgets) enter at analyst midpoints and phase in. Hospital repricing toward the new fee schedules is phased 20/40/60/80/100% over Plan Years 2–6, and induced demand from universal coverage is modeled as a cost.
- **Startup:** a one-time, non-repayable appropriation of up to $20B (§7(f)(2)), modeled as fully added to opening reserves.

## Check these first
| Change from central | Ten-year balance ($B) |
|---|---:|
| Central (excludes the owner and investment-income changes; see caveats) | +1,446 |
| Payer brackets −0.5 pt | +675 |
| Payer brackets +0.5 pt | +2,221 |
| No 12% / 15% individual tiers | +1,281 |
| 401(k) deferrals counted as pay | +2,686 |
| Retiree middle rate 7% instead of 6% | +1,523 |
| Chronic-condition waiver 5% / 20% (central 10%) | +1,484 / +1,370 |
| No enforced outlay cap | −908 |

## Read this with the caveats
- The headline result (+$1,446B) does not include the owner and investment-income changes in §5(a)(2)(B)–(C) or the automatic rate reduction in §5(g)(3). Those are modeled only as sensitivity ranges, not estimates: scenario S2b adds +$361–560B in 2026 and +$4.3–6.7T over ten years across low to high assumptions, with behavioral response unmodeled in those figures (model runs report, section 9).
- The balance is slightly negative in 2026 only (−$26B) and positive from 2027, but thin in 2029–2030 (+$12B, +$4B). Reserves meet the bill's floor (0.4 month in Plan Years 2–6, 0.75 in Plan Year 7, one month from Plan Year 8) but run about 0.55–0.73 month through 2030.
- The central case depends on the **enforced Aggregate Outlay Cap** (§5(j)). The cap cuts provider updates by $34B in 2030, rising to $832B in 2035 ($2.3T cumulative). Without an enforced cap the ten-year balance is about **−$908B**.
- Across the model's low/high input bounds the ten-year balance ranges from **−$17.3T to +$14.0T**. The biggest uncertainties are repricing and induced demand, the employer MOE residual, Medicaid redirection and savings realization.
- Several inputs are analyst assumptions with no public source: the MOE residual and its dispersion, the retiree 10%-of-Social-Security cap haircut, the IRA/pension overlap, the 1.16 retiree scale factor, the rural-adjustment size, the overlap haircut, the chronic-condition co-pay waiver share (10%). Cohort timing of coverage is not modeled.
- Not in the model: the added cost of dental, hearing, vision and long-term care benefits beyond current spending, State decisions not to join the Medicaid Compact (including the §25(c) rule that leaves Medicaid and CHIP enrollees and eligibles in a non-Compact State with the State program for the services it covered at enactment, plus an HTF-paid base tier of emergency screening and stabilization, communicable-disease, preventive and primary care), the limit on the chronic-condition exemption (0.15% of prior-year outlays, bracketed), behavioral and macroeconomic responses, and the automatic rate adjustments in the bill.
- Not modeled (upside or allocation only): the Drug and Device Safeguard payback (§5(h)(4)), PBM and e-prescribing savings (§5(h)(5)) and sector-target reallocation (§5(e)(6)).

Detail: download the [financial model (Excel)](https://americaact.com/downloads/AMERICA_Act_HTF_Model.xlsx) (Summary, Bridge and Assumptions sheets) and the [sourced inputs (Excel)](https://americaact.com/downloads/AMERICA_Act_Sourced_Inputs.xlsx). Year-by-year figures are in the [repository](https://github.com/erikpt/AMERICA-Act/tree/main/Financial%20Modeling/Staff%20Budget%20Scoring).
