# AMERICA Act Fiscal Appendix: Back-of-the-Envelope, 2026 and 2030

> **Status: modeled estimate, not an official score and not independent.** Built from public data (CMS, BEA, SSA, IRS SOI, CBO, MedPAC, KFF). Calendar: 2026 = Plan Year 2, the first full-scope year. The earlier version of this note (2026 balance +$62B, ten-year +$5.1T) is retained as Scenario A in `Review/Excel/HTF_Model.xlsx`; it assumed Plan Year 1 = 2026, an employer rate below the sourced figure, and no repricing or induced demand.

## Where the money comes from (billions)
| Inflow | 2026 | 2030 | Note |
|---|---:|---:|---|
| Payer share (employer) | 1,532 | 1,799 | 10.58 / 17.25 / 21.25 / 25.25% on gross pay by bracket |
| Individual share (employee) | 892 | 1,048 | 0 / 8 / 9.5 / 12 / 15% |
| Self-employed (SECA parity) | 119 | 139 | both shares; own qualified-plan contributions excluded |
| 1% non-wage contribution | 26 | 31 | |
| Retiree contribution | 0 | 60 | [6%] to $100k; phased in 2027–2030 |
| Employer MOE above payer share | 184 | 0.4 | credited, 100/90/75/50/25/0% over Plan Years 2–7 |
| Medicare HI payroll tax | 420 | 513 | |
| Medicare Parts B/D general revenue | 662 | 847 | |
| Premiums, State clawback, HI benefit tax | 263 | 92 | B/D premiums phase out |
| Medicaid and CHIP (federal + State) | 1,095 | 1,248 | |
| ACA premium tax credits | 112 | 100 | |
| Co-pays | 75 | 74 | after the chronic-condition exemption (10% waived from Plan Year 3) |
| **Total inflows** | **5,379** | **5,952** | |

![2026 funding build-up](./images/UHAA_funding_waterfall_2026.png)

![Inflows vs outlays, 2026 and 2030](./images/UHAA_reform_inflows_outflows.png)

## Where it goes
| | 2026 | 2030 |
|---|---:|---:|
| Outlays within the Aggregate Outlay Cap | 5,299 | 5,943 |
| Surge fund top-up | 106 | 4 |
| **Total outlays** | **5,405** | **5,947** |
| **Operating balance** | **−26** | **+4** |

Reserves: $249B at the end of 2026 (about 0.55 month of outlays), $356B at the end of 2030 (0.72 month). They include the HI Trust Fund balance and the $20B startup grant. A flat one-month reserve is not reached until 2032.

## Why this replaces the earlier appendix
The earlier appendix showed a +$62B balance for 2026. It assumed an employer share lower than the sourced figure, Medicare B/D of $750B (about $662B sourced), Medicaid of $950B (about $1,057B plus CHIP sourced), no repricing of hospital rates, no induced demand, and stacked employer MOE. Corrected, the bill's earlier draft (before the closing package) models at about −$662B in 2026 and −$5.4T over ten years (workbook Scenario C). The current bill raises the employer brackets, adds the 12%/15% individual tiers and the retiree contribution, phases out Medicare premiums, credits (rather than stacks) employer MOE on a slower glide, excludes self-employed plan contributions, and makes the outlay cap a hard ceiling.

## Read this with the caveats
- The balance is slightly negative in 2026 only (−$26B) and positive from 2027, but thin in 2029–2030 (+$12B, +$4B). Reserves meet the bill's floor (0.4 month in Plan Years 2–6, 0.75 in Plan Year 7, one month from Plan Year 8) but run about 0.55–0.73 month through 2030.
- The central case depends on the **enforced Aggregate Outlay Cap** (§5(j)). The cap cuts provider updates by $34B in 2030, rising to $832B in 2035 ($2.3T cumulative). Without an enforced cap the ten-year balance is about **−$908B**.
- Across the model's low/high input bounds the ten-year balance ranges from **−$17.3T to +$14.0T**. The biggest uncertainties are repricing and induced demand, the employer MOE residual, Medicaid redirection and savings realization.
- Several inputs are analyst assumptions with no public source: the MOE residual and its dispersion, the retiree 10%-of-Social-Security cap haircut, the IRA/pension overlap, the 1.16 retiree scale factor, the rural-adjustment size, the overlap haircut, the chronic-condition co-pay waiver share (10%). Cohort timing of coverage is not modeled.
- Not modeled (upside or allocation only): the Drug and Device Safeguard payback (§5(h)(4)), PBM and e-prescribing savings (§5(h)(5)) and sector-target reallocation (§5(e)(6)).

Full step-by-step bridge from the earlier model to this one: `Review/Excel/HTF_Model.xlsx`, sheet *Bridge*.
