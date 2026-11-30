# Canonical facts for public documents (round 3, Bill_Text.md on branch review-fixes)

Source of every number: `Review/Excel/HTF_Model.xlsx` (Summary sheet, Scenario D) and `Review/Excel/Sourced_Inputs.xlsx`.
Calendar: model year 2026 = Plan Year 2, the first full-scope year. Plan Year 1 has no flows. All $ nominal billions unless stated.
These are the author's modeled estimates from public data, not an independent or official score. Use ranges and the word "modeled". Never say "independent", "stable from day one", "pays for itself", "surplus every year" or "guaranteed".

## Bill parameters (as drafted)
- Payer (employer) share, marginal per individual per Payer, on gross pay (W-2 and 1099 alike): 10.58% to $200k; 17.25% to $500k; 21.25% to $1M; 25.25% above. Effective about 11.9% of Covered Compensation.
- Individual (employee) share, marginal on aggregate gross pay: 0% to 105% of one-person FPL ($16,758 in 2026); 8% to $100k; 9.5% to $1M; 12% to $10M; 15% above. Effective about 6.9%. No cliff.
- Covered Compensation = gross pay before pre-tax deductions, excluding qualified-plan elective deferrals (401(k)/403(b)/457/SIMPLE) and employer plan contributions.
- 1099: the payer pays the employer share on gross payments; the contractor pays the individual share on net earnings. Self-employed with no payer pay both (SECA parity).
- Retiree contribution: pensions, annuities, taxable IRA/401(k) distributions. 0% to the Exemption Amount; [6%] to $100k; then the individual schedule above. Where the person draws Social Security/SSDI the up-to-$100k portion is capped at 10% of those benefits. Social Security and SSDI benefits themselves are not taxed. Phase-in 0/25/50/75/100% over Plan Years 2-6. About $60-70B/yr at full phase-in.
- Medicare Part B/D beneficiary premiums phase out: 100/75/50/25/0% in Plan Years 2-6. State Part D clawback and HI share of Social Security benefit taxation continue.
- Employer MOE (PROVISIONAL, credited not stacked): a Payer owes the greater of its Payer share or a declining percentage (100/90/75/50/25/0% in Plan Years 2-7) of its base-year health spending.
- Aggregate Outlay Cap (§5(j)): hard ceiling on all HTF outlays; overruns cut Innovation Fund/CHEF, then provider updates pro rata.
- Chronic-condition co-pay exemption (§4(d)(7)(D)): up to [10] MAC-listed conditions from Plan Year 3; Sector Targets (§5(e)(6)); Drug and Device Safeguard payback (§5(h)(4)); e-prescribing and PBM rules (§5(h)(5)); NHP Card (§5(i)(4)); no advance payment (§6(b)).
- Startup appropriation: $20B one-time, non-repayable (§7(f)(2)).
- Reserve floor (§5(g)(4)): [0.4] month PY2-6, [0.75] PY7, one month from PY8.
- Self-employed and contractor net earnings exclude the individual's own solo-401(k)/SEP/SIMPLE contributions up to the deferral limits (same as W-2 deferrals). Employer plan contributions are excluded from Covered Compensation.
- Co-pay tiers (Co-Pay Income): Low <= $75k single / $150k joint; Mid to $200k / $400k; High to $500k / $1M; Very High above (tripled). Annual co-pay cap 5% of Co-Pay Income. NHP assigns the tier.

## Central-case result (Scenario D, modeled; round 5)
| $B | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2026-35 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Total inflows | 5,378.8 | 5,452.3 | 5,622.1 | 5,771.2 | 5,951.7 | 6,227.4 | 6,503.4 | 6,806.6 | 7,123.6 | 7,446.9 | 62,284.0 |
| Total outlays | 5,405.2 | 5,418.4 | 5,565.7 | 5,758.8 | 5,947.3 | 6,141.0 | 6,341.4 | 6,548.4 | 6,762.4 | 6,949.5 | 60,838.1 |
| Operating balance | -26.4 | 33.9 | 56.4 | 12.5 | 4.4 | 86.4 | 162.1 | 258.1 | 361.2 | 497.4 | 1,446.0 |
| Reserves | 249 | 283 | 340 | 352 | 356 | 443 | 605 | 863 | 1,224 | 1,722 | |
| Months of outlays | 0.55 | 0.63 | 0.73 | 0.73 | 0.72 | 0.87 | 1.14 | 1.58 | 2.17 | 2.97 | |

Inflow lines, 2026 / 2030 / ten-year: payer share 1,532 / 1,799 / 18,389; individual share 892 / 1,048 / 10,708; non-wage 1% 26 / 30 / 312; self-employed 119 / 139 / 1,423; retiree 0 / 60 / 483; employer MOE above payer share 184 / 0.4 / 415; Medicare HI payroll 420 / 513 / 5,282; Parts B/D general revenue 662 / 847 / 8,976; premiums + clawback + HI benefit tax 262 / 92 / 1,488; Medicaid + CHIP 1,095 / 1,248 / 12,938; ACA credits 112 / 100 / 1,114; co-pays (after the chronic-condition exemption) 75 / 74 / 756.

Honest framing: the balance is slightly negative in 2026 only (-$26B, covered by the $20B grant and opening HI reserves), positive from 2027, and thin in 2029-2030 (+$12B, +$4B); reserves stay at or above the bill's floor in every year of the central case.
- Reserves are about 0.55-0.73 month in PY2-6 (below a flat one-month standard until 2032).
- The central case depends on the enforced Aggregate Outlay Cap, which cuts provider updates by $34B (2030) rising to $832B (2035), $2.3T cumulative. Without an enforced cap the ten-year result is -$908B.
- Range: adverse bounds -$17.3T ten-year; favorable bounds +$14.0T. Largest uncertainties: repricing/induced demand, MOE residual, Medicaid redirection, savings realization.
- Sensitivities (ten-year, $B): payer +/-0.5 pt about +/-780 (payer +1 pt +1,554); without 12%/15% individual tiers +1,281; without deferral exclusion +2,686; employee schedule 5/7/9.5 instead -1,540; premiums kept permanently +3,985; retiree middle rate 7% instead of 6% +77; chronic-condition co-pay waiver 5% / 10% (central) / 20% = +1,484 / +1,446 / +1,370, none = +1,522; $50B repayable advance +1,396 (no reserve gain); a $225B grant would hold ~1 month floor from PY2.
- Not modeled (upside or allocation only): the Drug and Device Safeguard payback, e-prescribing and PBM savings, and sector-target reallocation.
- Unsourced inputs (analyst assumptions): MOE residual and its dispersion, retiree 10%-of-SS cap haircut, IRA/pension overlap, 1.16 retiree scale factor, rural-adjustment size, overlap haircut, chronic-condition waiver share (10%), cohort timing of coverage (not modeled).

## Retired claims (remove everywhere)
- "7% of all pay" employee contribution; "employer doubled share"; "5%-9.5% band"; "Employer MOE >= 7.5% of payroll".
- "$693B 2026 surplus", "$62B Year-1 balance", "$370B savings", "$5,389B outlays / $5,451B inflows" (repo's own prior model; reproduced as Scenario A, 2026 +$61.5B, ten-year +$5.14T, but it assumed Plan Year 1 = 2026, undersized employer rate, no repricing, no induced demand).
- Any statement that projections are independent, that the system is stable from day one, or that the bill is "fully paid for" without the cap/MOE/phase-out caveats.
- Prior financing described as "four pillars" is now: contributions (payer, individual, self-employed, retiree), Medicare realignment, Medicaid/CHIP redirection, and co-pays/other.
