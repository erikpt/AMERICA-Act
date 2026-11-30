# Co-pay Microsimulation and Reform Financials

> **Status: modeled estimate, not an official score and not independent.** Built from public data (CMS, BEA, SSA, IRS SOI, CBO, MedPAC, KFF). Calendar: 2026 = Plan Year 2, the first full-scope year. The earlier version of this note (2026 balance +$62B, ten-year +$5.1T) is retained as Scenario A in `Review/Excel/HTF_Model.xlsx`; it assumed Plan Year 1 = 2026, an employer rate below the sourced figure, and no repricing or induced demand.

## Co-pay revenue
The bill's co-pays (§4(d)) key on **Co-Pay Income**, not AGI. Tiers: Low up to $75k single / $150k joint; Mid to $200k / $400k; High to $500k / $1M; Very High above (co-pays tripled). Annual co-pays are capped at 5% of Co-Pay Income, and the NHP assigns each person's tier.

| Estimate | 2026 co-pays ($B) | Basis |
|---|---:|---|
| Earlier repo estimate | 55.2 | 130M tax units, undocumented per-unit co-pays |
| Sourced bottom-up, unadjusted | 90.6 | Bill schedules × MEPS 2024 utilization × IRS SOI TY2023 tax units (high case) |
| **Central used in the model, 2026** | **74.7** | Bottom-up less a prescription "price if lower" haircut and joint-return reclassification |
| Central after chronic-condition exemption, 2027 | 69.0 | 10% of co-pay inflow waived from Plan Year 3 (§4(d)(7)(D)); the 10% is an unsourced analyst assumption (5% / 20% bounds) |

The 2026 central estimate is an adjustment of the bottom-up figure using analyst shares, not a sourced number. Known simplifications: MEPS averages by income group, no behavioral response, ambulance and vision excluded (understates), the $500 hospital-day cap ignored (overstates). Co-pays count as provider revenue, so the model treats them as an offset to outlays.

## Financials
Inflows, outlays and balance are in `Financials.md` and `Staff Budget Scoring/`. In short: balance −$26B in 2026, +$4B in 2030, +$1,446B over ten years (modeled central case), which depends on the enforced Aggregate Outlay Cap.

## Read this with the caveats
- The balance is slightly negative in 2026 only (−$26B) and positive from 2027, but thin in 2029–2030 (+$12B, +$4B). Reserves meet the bill's floor (0.4 month in Plan Years 2–6, 0.75 in Plan Year 7, one month from Plan Year 8) but run about 0.55–0.73 month through 2030.
- The central case depends on the **enforced Aggregate Outlay Cap** (§5(j)). The cap cuts provider updates by $34B in 2030, rising to $832B in 2035 ($2.3T cumulative). Without an enforced cap the ten-year balance is about **−$908B**.
- Across the model's low/high input bounds the ten-year balance ranges from **−$17.3T to +$14.0T**. The biggest uncertainties are repricing and induced demand, the employer MOE residual, Medicaid redirection and savings realization.
- Several inputs are analyst assumptions with no public source: the MOE residual and its dispersion, the retiree 10%-of-Social-Security cap haircut, the IRA/pension overlap, the 1.16 retiree scale factor, the rural-adjustment size, the overlap haircut, the chronic-condition co-pay waiver share (10%). Cohort timing of coverage is not modeled.
- Not modeled (upside or allocation only): the Drug and Device Safeguard payback (§5(h)(4)), PBM and e-prescribing savings (§5(h)(5)) and sector-target reallocation (§5(e)(6)).

Workbook: `Review/Excel/HTF_Model.xlsx`, sheet *Copay_Microsim*.
