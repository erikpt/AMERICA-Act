# AMERICA Act: Staff-Level Budget Scoring (Modeled), 2026–2035

> **Status: modeled estimate, not an official score.** This table replaces the earlier projection (2026 balance +$62B, ten-year +$5.1T), which assumed Plan Year 1 = 2026, an employer rate below the sourced figure, and no repricing or induced demand. The earlier numbers are retained as Scenario A in `Review/Excel/HTF_Model.xlsx`. In this model 2026 is Plan Year 2, the first full-scope year. Source: Scenario D, "Closing Package", Summary sheet.

Figures are nominal billions. This is an analyst model built from public data, **not a CBO score**.

## Ten-year totals (central case)
- **Inflows:** $62,284B
- **Outlays:** $60,838B (includes $135B of surge-fund top-ups)
- **Balance:** **+$1,446B**

## Year by year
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
| 2034 | 7,124 | 6,762 | 361 | 949 | 1,224 | 2.17 |
| 2035 | 7,447 | 6,950 | 497 | 1,446 | 1,722 | 2.97 |

![Operating balance and reserves](./images/UHAA_staff_HTF_balance.png)

![Cumulative balance](./images/UHAA_staff_budget_delta.png)

## Inflows by line
| Year | Payer share | Individual share | 1% non-wage | Self-employed | Retiree | Employer MOE above payer share |
|---:|---:|---:|---:|---:|---:|---:|
| 2026 | 1,532 | 892 | 26 | 119 | 0 | 184 |
| 2027 | 1,598 | 931 | 27 | 124 | 13 | 138 |
| 2028 | 1,664 | 969 | 28 | 129 | 28 | 77 |
| 2029 | 1,731 | 1,008 | 29 | 134 | 44 | 16 |
| 2030 | 1,799 | 1,048 | 30 | 139 | 60 | 0 |
| 2031 | 1,868 | 1,088 | 32 | 145 | 63 | 0 |
| 2032 | 1,939 | 1,129 | 33 | 150 | 65 | 0 |
| 2033 | 2,011 | 1,171 | 34 | 156 | 68 | 0 |
| 2034 | 2,085 | 1,214 | 35 | 161 | 70 | 0 |
| 2035 | 2,162 | 1,259 | 37 | 167 | 73 | 0 |

| Year | Medicare HI | Parts B/D gen. rev. | Premiums, clawback, HI benefit tax | Medicaid + CHIP | ACA credits | Co-pays |
|---:|---:|---:|---:|---:|---:|---:|
| 2026 | 420 | 662 | 262 | 1,095 | 112 | 75 |
| 2027 | 442 | 667 | 232 | 1,120 | 93 | 69 |
| 2028 | 464 | 751 | 197 | 1,155 | 88 | 71 |
| 2029 | 488 | 806 | 149 | 1,202 | 93 | 72 |
| 2030 | 513 | 847 | 92 | 1,248 | 100 | 74 |
| 2031 | 538 | 907 | 98 | 1,301 | 111 | 76 |
| 2032 | 564 | 965 | 105 | 1,357 | 120 | 77 |
| 2033 | 592 | 1,043 | 111 | 1,418 | 125 | 79 |
| 2034 | 617 | 1,126 | 118 | 1,485 | 132 | 81 |
| 2035 | 644 | 1,202 | 124 | 1,556 | 140 | 83 |

**Outlays:** the lines are in the CSV (outlays within the cap, cap reduction, surge top-up). The cap reduction is included inside "outlays within the cap".

## Sensitivities (ten-year balance, $B)
| Change from central | Ten-year |
|---|---:|
| Central (payer 10.58/17.25/21.25/25.25; retiree [6%]; chronic-condition waiver 10%) | +1,446 |
| Payer brackets −0.5 pt (the earlier closing package) | +675 |
| Payer brackets +0.5 pt | +2,221 |
| Without the 12% / 15% individual tiers | +1,281 |
| Without the 401(k) deferral exclusion | +2,686 |
| Retiree middle rate 7% instead of 6% | +1,523 |
| Chronic-condition co-pay waiver 5% / 20% (central 10%) | +1,484 / +1,370 |
| No chronic-condition exemption | +1,522 |
| Employee schedule 5/7/9.5% instead | −1,540 |
| Part B/D premiums kept permanently | +3,985 |
| No enforced outlay cap | −908 |
| Adverse / favorable input bounds | −17,267 / +14,020 |

## Notes
- **No federal budget view in this version.** The earlier "Federal Budget Impact vs. Baseline" table is withdrawn. A review found it double-counted roughly $600B a year of Medicare and Medicaid money that is redirected, not new. A correct federal view needs a CBO-style baseline that the model does not yet build.
- **Reserves** include the $20B startup grant and the HI Trust Fund balance. The $20B is counted whether or not it is spent in Plan Year 1; if it is not counted, minimum reserves fall from about 0.55 to 0.51 month (workbook, Policy_Levers, "No startup grant").
- **Chronic-condition exemption:** from Plan Year 3, 10% of co-pay inflow is waived (§4(d)(7)(D)). The 10% is an analyst assumption with no public source; the co-pay line is $69.0B in 2027 instead of about $76.7B.
- **Not modeled:** the Drug and Device Safeguard payback (§5(h)(4)), PBM and e-prescribing savings (§5(h)(5)) and sector-target reallocation (§5(e)(6)). They are upside or allocation only; totals stay inside the cap.
- **Static:** no macro feedbacks. Static scoring could differ materially under CBO's methods.
- Assumptions, sources and every judgment call: `Review/Excel/HTF_Model.xlsx`, sheet *Assumptions*; inputs in `Sourced_Inputs.xlsx`.

**Read these with the caveats:**
- The balance is slightly negative in 2026 only (−$26B) and positive from 2027, but thin in 2029–2030 (+$12B, +$4B). Reserves stay at or above the bill's floor in every year (0.4 month in Plan Years 2–6, 0.75 in Plan Year 7, 1.0 from Plan Year 8) but run only about 0.55–0.73 month through 2030, below a flat one-month standard until 2032.
- The result depends on the **enforced Aggregate Outlay Cap** (§5(j)), which cuts provider updates by $34B in 2030, rising to $832B in 2035 ($2.3T cumulative). Without an enforced cap the ten-year balance is about **−$908B**.
- Range across the model's low/high input bounds: **−$17.3T to +$14.0T** over ten years. The largest uncertainties are repricing and induced demand, the employer MOE residual, Medicaid redirection and savings realization.
- Analyst assumptions without a public source: the MOE residual and its dispersion, the retiree 10%-of-Social-Security cap haircut, the IRA/pension overlap, the 1.16 retiree scale factor, the rural-adjustment size, the overlap haircut, the chronic-condition co-pay waiver share (10%), and cohort timing of coverage (not modeled).
