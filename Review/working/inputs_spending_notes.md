# Spending & Program Baseline Inputs: Model Assumptions vs. Sourced Figures

Ledger: `Review/working/inputs_spending.csv` (1,407 rows; 5 UNVERIFIED). Retrieved 2026-11-29.

## Vintages used
- **CMS NHE.** Historical data through 2024 (released Dec 2025). Projections for 2025–2034 (released June 2026; CMS page modified 2026-06-24). Source files: `nhe-historical-projections-data.zip` (NHE60-34.csv) and `nhe-projections-tables.zip`.
- **Medicare Trustees.** 2026 Annual Report, dated 2026-06-09, intermediate assumptions.
- **CBO baseline.** February 2026 baseline (*The Budget and Economic Outlook: 2026 to 2036*). The figures come from CBO's official open-data repo `US-CBO/cbo-data`, because cbo.gov returns HTTP 403 to automated fetches. A CBO page mentions a later trade-policy re-estimate through 2026-07-31. That update does not change the health lines used here.
- **Other sources.**
  - MACPAC MACStats, Feb 2026 (FY2024 CMS-64 data).
  - CMS/Mathematica LTSS brief, 2025-10-17 (CY2023 data).
  - NAIC Health Industry Analysis, 2025 annual results.
  - SEC 10-K XBRL data for six insurers (FY2025 10-Ks).
  - Census P60-291 (CY2025 data).
  - BLS series CUUR0000SA0L1E.
  - GAO-25-106885 (FEHB).

## Assumption checks

| Model assumption | Model value | Sourced value | Diff | Verdict |
|---|---:|---:|---:|---|
| 2026 NHE ("85% × $5.9T") | $5,900B | **$6,017.4B** (CMS 2025–34 projection, CY2026) | −$117B (−2.0%) | Model is low. $5.9T sits between CMS 2025 ($5,662B) and 2026 ($6,017B). |
| 85% "essential" share | 85% | Personal health care / NHE = **85.6%** (2026), 85.4% (2024) | ~0 | The share matches PHC almost exactly, but see the caveats below. |
| Medicare Parts B/D general-revenue redirection | $750B | **$662.1B** (Part B govt contribution $478.9B + Part D $183.2B, CY2026, Trustees III.C4/III.D3) | **+$88B overstated (+13%)** | Model is high. $750B falls between general revenue ($662B) and total B+D spending ($848B). Premiums ($194.9B) and state clawback ($20.6B) are separate. The 2026 Part B figure already includes about $5.8B pulled forward by a payment-date shift. CY2027 general revenue is $667.3B. |
| Medicaid MOE (federal + state) | $950B | **$1,057.1B** NHE Medicaid CY2026 (+$37.9B CHIP). Sponsor split: federal $691B + state $399B = $1,090B. MACPAC FY2024 actual: $957.4B. CBO federal FY2026: $707.9B. | −$107B (−10%) Medicaid only; −$145B with CHIP | Model is low. $950B is roughly the FY2024 actual, so it is two years stale. |
| Medicare HI payroll tax | $413B | **$419.6B** (CY2026, Trustees III.B4). CY2025 actual: $403.2B. | −$6.6B (−1.6%) | Agrees. The model also leaves out $47.0B of HI income from taxation of Social Security benefits in 2026. |
| HI trust fund opening balance | ~$225B | **$255.7B** at end of 2025 (actual); $261.9B at end of 2026 (projected) | −$31B to −$37B | Model is conservative. Depletion is projected for Q2 2033. |
| Baseline federal health outlays, 2026 | $2,306B | **$2,132.3B** CBO FY2026 major health programs, gross (Medicare $1,286.9B + Medicaid $707.9B + CHIP $25.2B + PTC $112.3B). Net of Medicare offsetting receipts: $1,908.3B. | **+$174B gross / +$398B net overstated** | Model is high. |
| Baseline growth | 5%/yr | CBO gross CAGR FY2026–35 = **5.24%** | +0.24pp | Growth agrees; the level is wrong. |
| Baseline 10-yr total (2026–35) | $29,004B | **$26,749.9B** gross; $23,644.8B net | **−$2.25T gross / −$5.36T net** | Model is high. |

## Most consequential discrepancy
**For HTF solvency: the Medicare Parts B/D general-revenue line ($750B vs. $662B).**
- It is an inflow with no offsetting outlay change. On its own it is 140% of the +$62B Year-1 operating surplus, so it flips Year 1 to about −$26B.
- The NHE understatement is larger in gross terms: about −$100B more essential spend at 85%, and about −$108B once the model's ~8.6% admin/innovation/surge load is added. But it is partly offset by the Medicaid MOE also being understated by about $107B, if the MOE captures actual Medicaid spending.
- Illustrative Year-1 net if all four inflow/base corrections are applied together: +62 − 108 − 88 + 107 + 7 ≈ **−$20B**.

**Largest absolute error: baseline federal health outlays.** They are overstated by $174B in 2026 and $2.25T over 10 years even on CBO's gross basis. That overstatement feeds straight into the $14.7T "net federal fiscal improvement," because Δ = receipts + baseline eliminated − outlays.

## Caveats and other findings
1. **The 85% base already excludes admin.** If "85% × NHE" is meant to be personal health care (the shares match to 0.6pp), the base already excludes:
   - net cost of insurance: $376.9B in 2026, of which PHI $207.0B
   - government administration: $72.9B

   Subtracting "admin efficiency" ($30B in Year 1, $150B at steady state) and "insurer net income" ($10B in Year 1, $30B at steady state) from that base is then a **double count**. Those dollars are not in it.
2. **The 85% base may include programs the bill excludes.** PHC also contains VA ($117.6B), DoD ($50.0B) and IHS ($6.7B) spending (CY2024; $174B combined), which the bill keeps outside the HTF. It also contains out-of-pocket non-durables ($144B in 2026), which are probably non-essential. These push the other way, so the net effect on the "essential" base is ambiguous until "essential" is defined.
3. **The $150B admin saving is aggressive.** It equals 72% of the 2026 PHI net cost of insurance ($207.0B). NAIC statutory health filers report an admin expense ratio of 11.2% (2024) and 10.3% (2025), with implied admin expenses of about $132B and $138B.
4. **The $30B "insurer profit" saving does not match statutory data.** NAIC health-blank filers earned **$9.3B (2024) and $6.0B (2025)**. The six largest public insurers earned $32.9B (2024) and $20.0B (2025) enterprise-wide, but that total includes PBM, pharmacy and care-delivery profits (Optum, CVS retail, Evernorth). Those are not insurance profits the HTF would capture.
5. **Bill §2 claim ("administrative overhead and insurer profits exceeding $30 billion annually ... as of 2024").** The claim is true but understates the figure badly. Big-6 net income alone was $32.9B in 2024, and PHI net cost of insurance was $176.5B in 2024.
6. **The growth cap is tighter than the historical trend.** Comparison with Core CPI:

   | Period | NHE growth | Hospital growth | Core CPI | NHE gap |
   |---|---:|---:|---:|---:|
   | 2010–2024 | 5.13%/yr | 5.14%/yr | 2.53%/yr | +2.6pp |
   | 2025–2034 projected (CMS NHE; CBO Core CPI) | 5.45% | 5.17% | 2.47% | +3.0pp |

   - **Core CPI.** CBO projects Core CPI of 3.1% in 2026, falling to about 2.26–2.27% from 2030 onward. The latest BLS 12-month Core CPI is 2.56% (Sep 2026).
   - **Caps vs. trend.** CPI+2.5pp (Years 1–2) is about 0.5pp below trend. CPI+1.0pp and CPI+0.5pp are about 2–2.5pp below the historical and projected trend, so the savings depend entirely on enforcement.
   - **Index mismatch.** CMS's own projection deflator is headline CPI-U, not Core CPI.
7. **LTSS scale.** Figures for sizing the bill's LTSS coverage:
   - Total LTSS was $563.7B in 2023 (CRS expanded definition), with 14.4% paid out of pocket.
   - Medicaid LTSS was $228.6B in 2023 (CMS/Mathematica T-MSIS; HCBS 63.8%), or $257.0B on the CRS NHEA basis.
   - NHE nursing care plus home health is $449B in 2026.

   If LTSS is inside the 85% PHC base, current spending is counted. Neither figure prices induced demand from first-dollar LTSS coverage or substitution for unpaid family care (not in NHE). The model is silent on this.
8. **Model logic outside my scope.** The budget-view "receipts" include Medicare HI payroll ($5.28T over CY2026–35 per Trustees). That is existing revenue already financing baseline Medicare, so counting it as a federal improvement is a further overstatement.
9. **Population basis.** CMS uses 344M people in 2026 and 65M aged 65+. The CBO Census basis is 339.8M and 63.3M. The CBO 65+ count grows 16.5% from 2026 to 2035 (to 73.7M).
10. **Coverage.** Census counted 26.7M uninsured in CY2025 (7.9%). CMS projects 31.6M in 2026 after the enhanced PTCs expired and OBBBA took effect. Medicaid enrollment falls from 84.3M (2024) to 78.2M (2028) in the CMS projection.

## UNVERIFIED rows (5)
- CBO pub. 62539: uninsured counts for 2026 and 2036, and total federal health subsidies. cbo.gov returned 403 and only a search snippet was seen.
- VA total VHA FY2026 budget. Not retrieved; NHE VA and CBO account-level rows are used instead.
- KFF federal/state Medicaid share. Not opened; MACPAC Exhibit 16 is used instead.
