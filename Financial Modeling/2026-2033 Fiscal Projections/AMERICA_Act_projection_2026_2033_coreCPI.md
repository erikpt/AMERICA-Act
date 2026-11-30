# AMERICA Act Multi-Year Projection (2026–2033), Closing Package

> **Status: modeled estimate, not an official score.** This table replaces the earlier projection (2026 balance +$62B, ten-year +$5.1T), which assumed Plan Year 1 = 2026, an employer rate below the sourced figure, and no repricing or induced demand. The earlier numbers are retained as Scenario A in `Review/Excel/HTF_Model.xlsx`. In this model 2026 is Plan Year 2, the first full-scope year. Source: Scenario D, "Closing Package", Summary sheet.

**Dollars:** nominal billions. **Outlay growth:** capped per §5(j) at prior-year outlays × (1 + Core CPI + the phased increment); the cap is a ceiling, not a target.

## HTF finances
| Year | Inflows ($B) | Outlays ($B) | Balance ($B) | Cumulative ($B) | Reserves ($B) | Months of outlays |
|---:|---:|---:|---:|---:|---:|---:|
| 2026 | 5,379 | 5,405 | -26 | -26 | 249 | 0.55 |
| 2027 | 5,452 | 5,418 | 34 | 8 | 283 | 0.63 |
| 2028 | 5,622 | 5,566 | 56 | 64 | 340 | 0.73 |
| 2029 | 5,771 | 5,759 | 12 | 76 | 352 | 0.73 |
| 2030 | 5,952 | 5,947 | 4 | 81 | 356 | 0.72 |
| 2031 | 6,227 | 6,141 | 86 | 167 | 443 | 0.87 |
| 2032 | 6,503 | 6,341 | 162 | 329 | 605 | 1.14 |
| 2033 | 6,807 | 6,548 | 258 | 587 | 863 | 1.58 |

Full line-by-line inflows and outlays are in `AMERICA_Act_projection_2026_2033_coreCPI.csv`.

![Inflows vs outlays](./images/UHAA_projection_lines.png)

![2026 inflow stack](./images/UHAA_inflow_stack_2026.png) ![2033 inflow stack](./images/UHAA_inflow_stack_2033.png)

## What drives the path
- **Contributions:** payer share 10.58 / 17.25 / 21.25 / 25.25% by bracket; individual share 0 / 8 / 9.5 / 12 / 15%; retiree contribution at [6%] to $100k, phased in 2026–2030 (about $60B in 2030, $73B by 2035); self-employed qualified-plan contributions are excluded from net earnings.
- **Employer MOE (credited, not stacked):** glide 100/90/75/50/25/0% over Plan Years 2–7, counted above the payer share only as a transition floor: $184B in 2026, $138B in 2027, $77B in 2028, $16B in 2029, about zero from 2030.
- **Medicare premiums phase out** by Plan Year 6 (inflows from that line fall from $263B to $92B by 2030); State clawback and the HI benefit tax continue.
- **Co-pays:** a chronic-condition exemption (§4(d)(7)(D)) waives an assumed 10% of co-pay inflow from Plan Year 3 (unsourced analyst assumption), so co-pays are $75B in 2026 and $69B in 2027.
- **Startup:** $20B one-time, non-repayable, counted in opening reserves.

**Read these with the caveats:**
- The balance is slightly negative in 2026 only (−$26B) and positive from 2027, but thin in 2029–2030 (+$12B, +$4B). Reserves stay at or above the bill's floor in every year (0.4 month in Plan Years 2–6, 0.75 in Plan Year 7, 1.0 from Plan Year 8) but run only about 0.55–0.73 month through 2030, below a flat one-month standard until 2032.
- The result depends on the **enforced Aggregate Outlay Cap** (§5(j)), which cuts provider updates by $34B in 2030, rising to $832B in 2035 ($2.3T cumulative). Without an enforced cap the ten-year balance is about **−$908B**.
- Range across the model's low/high input bounds: **−$17.3T to +$14.0T** over ten years. The largest uncertainties are repricing and induced demand, the employer MOE residual, Medicaid redirection and savings realization.
- Analyst assumptions without a public source: the MOE residual and its dispersion, the retiree 10%-of-Social-Security cap haircut, the IRA/pension overlap, the 1.16 retiree scale factor, the rural-adjustment size, the overlap haircut, the chronic-condition co-pay waiver share (10%), and cohort timing of coverage (not modeled).
- Not modeled (upside or allocation only): the Drug and Device Safeguard payback (§5(h)(4)), PBM and e-prescribing savings (§5(h)(5)) and sector-target reallocation (§5(e)(6)).
