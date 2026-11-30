# Bill Review — AMERICA Act of 2026, Integrated Draft v3 — Sections 1–12

Scope: §§1–12 of `Bill_Text.md` (lines 1–371). §§13–21 and the global cross-reference audit are covered by another reviewer; constitutional questions are flagged here, not analyzed (legal reviewer). Line numbers are from `Bill_Text.md` as of commit 52b2b49.

Conventions:
- **Severity.** Blocker = the provision cannot be implemented or scored as written, or two provisions directly conflict on a core term. Major = the outcome changes materially depending on interpretation, or the stated policy will not follow from the text. Minor = drafting, clarity, or low-dollar issues.
- **[verify]** marks an external fact or citation I am not fully certain of.
- Numerical examples use only rates in the bill. Where the bill is silent (for example, the employee rate between 5% and 9.5%), the assumption is stated.

---

## A. Timing, effective date, and "Plan Year"

### B1-01 — "Plan Year" is never defined; four different year vocabularies
- **Cite:** §5(d)(1) L165–170; §5(k)(1) L201; §5(l)(2) L215; §7(a) L253–256, §7(a)(6) L261–264; §7(f) L287–288; §7(g) L291–302; §10(c) L344–347; §12 L370.
- **Severity:** Blocker. **Type:** gap / contradiction.
- **Text:** "Beginning in plan year 2" (L165); "Plan Years 1–2" (L166); "Year 1" / "Year 2" / "Years 3–4" (L253–255); "the start of Year 3" (L344); "Plan Year 3" (L291, L347); "FY 2027" (L370).
- **Why it matters:** Every phase gate, rate step, MOE step, sunset, and reserve rule depends on when Plan Year 1 begins and whether a plan year is a federal fiscal year (Oct–Sep), a calendar year (the basis for payroll, tax returns, AGI, and MA/Medigap/ACA contract years), or a year counted from the effective date. "Year 1" in §7(a) and "Plan Year 1" in §5/§7(a)(6) may or may not be the same thing. A one-quarter misalignment between a fiscal-year Plan Year and calendar-year insurance contracts leaves enrollees in a coverage gap or with double coverage for that quarter (see B1-67).
- **Fix:** Add a definition to §3: "Plan Year 1 means the calendar year beginning January 1, [2028]; each subsequent Plan Year is the succeeding calendar year." Then replace every "Year N" and "start of Year N" with "Plan Year N", and use calendar years for all contribution, co-pay, and AGI rules.

### B1-02 — §12 effective date and "FY 2027" cannot both hold
- **Cite:** §12 L370.
- **Severity:** Blocker. **Type:** contradiction.
- **Text:** "This Act takes effect **180 days** after enactment. Funding mechanisms and co‑pay rules begin in **FY 2027**."
- **Why it matters:** FY2027 runs Oct 1, 2026 – Sep 30, 2027. For the Act to take effect before FY2027 begins, it would have had to be enacted by about April 4, 2026. As of this review (Nov 2026) FY2027 has already started. Any enactment from here on means funding "begins" in a fiscal year that started before the Act was in force: either retroactive taxation, or a fiscal-year start that falls mid-year. Payroll withholding also needs 6–12 months of lead time for IRS forms, employer systems, and Circular E.
- **Fix:** Separate the dates: (a) the administrative provisions take effect on enactment; (b) contributions apply to wages paid after December 31 of the first calendar year that begins at least 12 months after enactment; (c) co-pays apply to services furnished on or after the first day of Plan Year 1. Drop the "FY 2027" reference.

### B1-03 — Contributions start before coverage replaces premiums (double payment in Years 1–5)
- **Cite:** §12 L370; §5(a)(1) L133–140; §4(b)(3) L103; §7(a)(1)–(4) L253–256.
- **Severity:** Blocker. **Type:** contradiction / perverse-incentive.
- **Text:** Funding begins "FY 2027" (L370). Private insurance is phased out "Years 2–5" (L256). "Employers and individuals transition over five years" (L103). Employer MOE begins Year 2 (L254).
- **Why it matters:** The text imposes the employer payroll contribution (9.33% on the first $200k) and the employee contribution (5–9.5%) from FY2027. But in Year 1 the HTF is still being built and only piloting global budgets, so private premiums still fund almost all care for the under-65 population. Example: a $60,000 employee costs the employer $5,598 a year in AMERICA contributions on top of the employer's existing premium share. The worker pays $3,000–$5,700 on top of their premium share. In Years 2–5, the private phase-out and the 5% → 7.5% MOE overlap with ongoing premiums. Nothing ties a payer's contribution liability to that payer's population having moved onto the HTF.
- **Fix:** Phase contributions in with coverage. Either (a) no AMERICA contributions until the first Plan Year in which the HTF is primary for that population, or (b) a dollar-for-dollar credit for employer and employee premiums paid for essential-services coverage during transition. Put an explicit transition table in §7.

### B1-04 — No date on which an individual's HTF coverage begins, and no enrollment mechanism
- **Cite:** §4(a) L98; §7(a) L253–256; §7(g)(2) L293.
- **Severity:** Blocker. **Type:** gap.
- **Text:** "Every U.S. citizen and Lawful Resident shall be eligible for Essential Services under the HTF." (L98)
- **Why it matters:** "Eligible" is not "covered from date X." The bill never says when the currently uninsured, the privately insured, Medicaid enrollees, or traditional Medicare beneficiaries start receiving HTF-paid care. §7(g)(2) refers to "automatic enrollment" for MA enrollees only, and no enrollment process, identifier, or point-of-service eligibility check exists for anyone else. Providers cannot tell whether to bill the HTF, a private insurer, or the patient as a Visitor (§4(c)).
- **Fix:** Add §4(f) "Coverage Effective Dates" with a cohort table (for example: uninsured and Medicaid in PY2; traditional Medicare in PY2; MA in PY3; employer and individual market by cohort in PY2–PY5). Add automatic enrollment using SSA/IRS/USCIS data, a national beneficiary identifier, real-time eligibility verification for providers, and presumptive eligibility at point of care.

---

## B. Financing — §5(a)

### B1-05 — Employer MOE: 7.5% in §5 vs. the 5.0/6.25/7.5% phase-in in §7; "or" vs. "greater of"
- **Cite:** §5(a)(5)(A) L154; §7(a)(2)–(3) L254–255; §3(11) L55.
- **Severity:** Major. **Type:** contradiction.
- **Text:** §5: "remit the **greater of**: (i) **7.5% of payroll**, or (ii) … prior‑year spending" (L154). §7: "begin Employer MOE at **5.0%** … **6.25%** … Year 3 and **7.5%** … Year 4" (L254–255). §3(11): "calculated as a percentage of payroll **or** prior‑year employer health spend" (L55).
- **Why it matters:** §5 has no transition language, so a court could read 7.5% as applying from the effective date. It is also unclear whether the §7 phase-in reduces only prong (i) or also the prior-spend prong (ii). If prong (ii) applies in full in Year 2, the phase-in gives nothing to employers whose prior spending exceeds 7.5% of payroll, which is most large employers that offer coverage. Separately, the definition's "or" suggests employer choice.
- **Fix:** In §5(a)(5)(A)(i), write "the applicable percentage under §7(a) (5.0% in PY2, 6.25% in PY3, 7.5% in PY4 and thereafter)." State whether prong (ii) is phased in at the same ratio. Conform §3(11) to "the greater of."

### B1-06 — "Credits avoid double‑payment" is undefined, and either reading creates a large problem
- **Cite:** §5(a)(5)(A) L154.
- **Severity:** Blocker. **Type:** ambiguity.
- **Text:** "Credits avoid double‑payment against employer AMERICA Act payroll liability."
- **Why it matters:** There are two plausible readings:
  - **(a) The MOE is creditable against the employer payroll contribution.** The employer rate on every dollar of wages is at least 9.33%, which already exceeds 7.5%. Prong (i) therefore never produces any additional liability, and the MOE matters only through the prior-spend prong (ii). The headline "7.5% of payroll" MOE raises $0.
  - **(b) The MOE is additive, and "credits" means something else**, for example credit for premiums still paid during transition. Then the total employer burden is at least 16.83% of payroll before any prior-spend top-up.

  The gap between the readings is roughly 7.5% of covered payroll. On a US wage base on the order of $10T+ [verify], that is around $750B a year: the single largest scoring ambiguity in the bill.
- **Fix:** State the intent explicitly. For example: "The Employer MOE is in addition to the employer payroll contribution under paragraph (1). An employer may credit against the Employer MOE, but not against the payroll contribution, premiums paid during the transition period for essential-services coverage of its employees."

### B1-07 — Employer payroll brackets are keyed to "AGI", which is not a payroll concept
- **Cite:** §5(a)(1)(A) L134–138; §3(7) L51.
- **Severity:** Blocker. **Type:** ambiguity / gap.
- **Text:** "Up to $200,000 **AGI**: 9.33% employer; $200,001–$500,000: 16% …"
- **Why it matters:** AGI is an annual, after-the-fact, tax-unit figure. It includes a spouse's income and investment income, and is known only when the return is filed. An employer withholding each pay period cannot know an employee's AGI. If it is applied literally:
  - The employer rate on a $50k employee would jump to 16% because the employee's spouse earns $300k.
  - Employers would need spousal income data, which is a privacy problem and a hiring-discrimination incentive.
  - A worker with two employers creates a stacking problem, because each employer applies the brackets separately.
- **Fix:** Key the employer brackets to "wages paid by the employer to the employee during the calendar year", per employer, the way the FICA wage base works. If household-level progressivity is wanted, put it on the employee side and reconcile it on Form 1040, as the Additional Medicare Tax does under IRC §3101(b)(2) [verify citation].

### B1-08 — "Employer portion (doubled)": doubled relative to what?
- **Cite:** §5(a)(1)(A) L134.
- **Severity:** Minor. **Type:** ambiguity.
- **Text:** "**Employer portion (doubled).**"
- **Why it matters:** There is no base rate to double. If a court treats "doubled" as operative, it might double the listed rates (giving 18.66% / 32% / 40% / 48%). That is unlikely but possible.
- **Fix:** Delete "(doubled)" or move it to explanatory material.

### B1-09 — The employee rate schedule is unspecified (only a 5% floor and a 9.5% ceiling)
- **Cite:** §5(a)(1)(B) L139.
- **Severity:** Blocker. **Type:** gap.
- **Text:** "Employee marginal rates are **capped at 9.5%** and **may not fall below 5%** for individuals/households at or above 105% of FPL."
- **Why it matters:** The provision gives bounds but no brackets. Nobody can withhold, and CBO cannot score. Revenue on employee wages anywhere in 5–9.5% differs by about 4.5% of payroll. "Capped at 9.5%" also reads like the ACA affordability construct (a percentage of income) rather than a marginal statutory rate. Under that reading, the employee contribution is an average-rate cap and the B1-32 interaction changes.
- **Fix:** Insert an explicit bracket table keyed to wages (per B1-07), with a household reconciliation on the 1040. State whether 9.5% is a top marginal rate or a cap on total contribution as a share of income.

### B1-10 — 105%-of-FPL cliff, and a household test applied to per-paycheck withholding
- **Cite:** §5(a)(1)(B) L139; §3(13) L57.
- **Severity:** Major. **Type:** perverse-incentive / ambiguity.
- **Text:** "…may not fall below 5% for individuals/households at or above 105% of FPL; those below 105% FPL owe 0%."
- **Why it matters:**
  - If the 5% floor applies to all wages once 105% of FPL is crossed, the result is a hard cliff. At the 2025 single-person guideline of $15,650 [verify current year], 105% is about $16,433, so one extra dollar triggers about $822 of liability. The marginal rate at the boundary is effectively infinite, and just above it, it is negative in net income terms.
  - FPL depends on household size, which the employer does not know.
  - The text does not say whether the FPL test uses current-year or prior-year income.
- **Fix:** Make the employee rate 0% on wages up to 105% of FPL and 5% on the excess, with a phase-in band (for example 105–150% of FPL). Determine it on the annual return, with withholding at a flat default rate and a refund mechanism.

### B1-11 — Is the existing Medicare HI payroll tax retained on top of the AMERICA contribution?
- **Cite:** §5(a)(3)(A) L148.
- **Severity:** Major. **Type:** ambiguity.
- **Text:** "The **Medicare Hospital Insurance (HI) payroll tax** and the existing HI Trust Fund balance are **consolidated** into the HTF."
- **Why it matters:** "Consolidated" could mean HI receipts (2.9%, plus the 0.9% Additional Medicare Tax) continue and are credited to the HTF, or that HI is repealed and replaced by the AMERICA contribution. That changes revenue by about 2.9–3.8% of payroll and the top combined marginal wage rate by the same amount (see B1-85).
- **Fix:** State: "Sections 3101(b), 3111(b), and 1401(b) of the Internal Revenue Code of 1986 are repealed with respect to remuneration paid after [date]" [verify the exact subsections], or alternatively "…shall continue and shall be appropriated to the HTF."

### B1-12 — The contributions are never actually enacted as taxes: no IRC amendments, collection authority, or tax administration
- **Cite:** §5(a)(1)–(2) L133–145; §5(a)(2)(B) L144.
- **Severity:** Blocker. **Type:** gap.
- **Text:** "AMERICA Act Payroll Contribution …" (L133); "HHS and Treasury shall issue rules to treat reasonable compensation…" (L144).
- **Why it matters:** There is no IRC chapter imposing the contribution. The bill does not provide a withholding requirement, deposit rules, return filing, penalty and interest cross-reference (IRC subtitle F), definitions of "wages" (it should cross-reference IRC §3121(a)), or appropriation of receipts to the HTF. HHS has no tax-administration authority. The Employer MOE and ADHC have the same problem. Origination Clause (Art. I §7): if the vehicle starts in the Senate, revenue provisions are vulnerable. **[legal reviewer flag]**
- **Fix:** Add a Title (for example "Revenue Provisions") amending the IRC: a new chapter for the AMERICA payroll contribution (modeled on chapter 21), a SECA analog (modeled on chapter 2), a §1411-style non-wage contribution, and an Employer MOE excise. Give Treasury/IRS sole administration. Appropriate receipts to the HTF, the way SSA §1817(a) [verify] does for HI.

### B1-13 — No budget authority for HTF outlays, no borrowing authority, and no insolvency rule
- **Cite:** §3(1) L45; §5(b) L158; §5(g) L184–188; §7(f)(2) L287.
- **Severity:** Blocker. **Type:** gap.
- **Text:** The HTF "pays qualified providers" (L45). The only appropriation language is an *authorization* for $50B of startup costs (L287).
- **Why it matters:** There is no language making the HTF a trust fund with permanent, indefinite appropriation of its receipts for benefit payments, as Medicare's trust funds have. Without it, every claim payment depends on annual appropriations, which is a shutdown risk for the entire health system. There is also no rule for when reserves hit zero. The Antideficiency Act (31 U.S.C. §1341) would bar payment beyond available balances. The 0.5-point automatic adjusters are far too small to close a real gap.
- **Fix:** Add: "There are hereby appropriated to the HTF, out of any money in the Treasury not otherwise appropriated, amounts equivalent to 100 percent of the receipts under [revenue title]… Amounts in the HTF are available without fiscal year limitation for benefit payments and administrative expenses." Add Treasury borrowing authority with a repayment rule, or a general-fund backstop. Add explicit budget treatment (on- or off-budget, PAYGO, and whether this is a reconciliation vehicle; Byrd-rule exposure is likely [verify]).

### B1-14 — Medicare, Medicaid, CHIP, and ACA titles are not amended or repealed; Part B/D premiums are unresolved
- **Cite:** §5(a)(3) L147–149; §5(a)(4) L151; §5(b) L158; §10(c) L343–347.
- **Severity:** Blocker. **Type:** gap.
- **Text:** "Medicare Parts B and D general revenue contributions are **redirected** to the HTF, with beneficiary protections maintained." (L149)
- **Why it matters:** SSA Titles XVIII, XIX, and XXI continue to confer individual entitlements and define the payments states and CMS must make. "Redirected" does not repeal any of them. Several things are unresolved:
  - Whether Part B premiums (about 25% of Part B cost, deducted from Social Security checks) and Part D premiums continue, end, or are redirected.
  - What "beneficiary protections maintained" protects.
  - Whether the Part A/B deductibles and 20% coinsurance are replaced by §4(d) co-pays.
  - ACA pieces still in force: premium tax credits (IRC §36B), the employer mandate (IRC §4980H), and the individual market reforms.
- **Fix:** Add a conforming-amendments title that sunsets benefit entitlements under Titles XVIII/XIX/XXI as of each cohort's HTF coverage date, ends Part B/D premiums (or states that they continue and are credited to the HTF), repeals or sunsets §36B and §4980H, and amends SSA §1862(b) (Medicare Secondary Payer) for consistency with §10(b).

### B1-15 — Stand-alone Part D prescription drug plans (PDPs) are not addressed
- **Cite:** §5(a)(3)(B) L149; §7(g) L290–310.
- **Severity:** Major. **Type:** gap.
- **Text:** §7(g) covers MA and Medigap only.
- **Why it matters:** Many beneficiaries are in stand-alone PDPs [verify counts]. There is no wind-down date, no contract non-renewal, no formulary transition, and no continuity rule for drugs. Part D also has no single national formulary (formularies are plan-specific), so "pharmaceuticals covered under Medicare as of 2026" (§3(2)) has no single referent.
- **Fix:** Add §7(g)(10) on PDP wind-down that mirrors MA. Have HHS publish a national HTF formulary by PY1, with the 12-month continuity protection for existing regimens.

### B1-16 — HI Trust Fund is transferred in Year 1, but HI flows are consolidated in Year 2
- **Cite:** §7(f)(1) L286; §7(a)(2) L254; §5(a)(3)(A) L148.
- **Severity:** Blocker. **Type:** contradiction.
- **Text:** "**Upon HTF establishment**, the Secretary of the Treasury shall transfer the **full balance** of the Medicare Hospital Insurance Trust Fund to the HTF" (L286) vs. "Year 2. Consolidate Medicare HI and Parts B/D flows into HTF" (L254).
- **Why it matters:** If the HTF is established in Year 1, Part A claims for that year still fall on the HI Trust Fund under Title XVIII, which would then be empty. Read literally, Part A benefit payments stop under the Antideficiency Act.
- **Fix:** Transfer the HI balance at the moment the HTF assumes Part A liabilities (Year/PY2), or provide that the HTF pays Part A claims as agent for the HI Trust Fund from the transfer date onward.

### B1-17 — SECA vs. pass-through: about 32 points of rate arbitrage at the top
- **Cite:** §5(a)(2)(A)–(C) L143–145.
- **Severity:** Major. **Type:** perverse-incentive.
- **Text:** SE income bears "combined employer+employee AMERICA Act rates equivalent to W‑2"; distributions bear "1.0% AMERICA Act non‑wage health contribution" above $400k AGI.
- **Why it matters:** At the top, labor income bears 24% + up to 9.5% = 33.5%, while distributions bear 1%. Example (assuming the employee rate is 9.5%): an S-corp owner with $1M of economic labor income who pays themselves "reasonable compensation" of $150k and takes $850k as distributions.
  - **Distributions route:** about $150k × 18.83% = $28.2k, plus 1% × $850k = $8.5k, for **≈ $36.7k**.
  - **Wages route:** $1M as wages costs $18,660 + $48,000 + $100,000 (employer) + $95,000 (employee) = **≈ $261.7k**.

  The roughly $225k a year difference will drive a large shift to S-corp and partnership structures. The "reasonable compensation" standard is historically hard to enforce. Limited partners are also excluded from SECA under IRC §1402(a)(13), so partnership income may escape entirely unless addressed.
- **Fix:** Either (a) apply the full SECA-parity rate to all active pass-through income of material participants, with a statutory floor such as the greater of reasonable compensation or X% of distributive share, or (b) narrow the gap by setting the non-wage rate close to the W-2 combined rate above a threshold. Address the limited-partner exclusion explicitly.

### B1-18 — The 1.0% non-wage contribution: threshold vs. excess, the de minimis cliff, CPI-indexing a rate, and the NIIT overlap
- **Cite:** §5(a)(2)(C) L145.
- **Severity:** Major. **Type:** ambiguity.
- **Text:** "For AGI **above $400,000**, net investment income and pass‑through distributions are subject to a 1.0% … **indexed to Core CPI**, with de minimis exemptions under $25,000."
- **Why it matters:**
  - **Threshold vs. excess.** It is unclear whether the 1% applies to all NII once AGI exceeds $400k (a cliff) or only to the portion above $400k, as the NIIT does under §1411.
  - **De minimis cliff.** "Under $25,000" of what? If NII is $24,999 the taxpayer owes $0; at $25,001 they owe about $250.
  - **Indexing a rate.** "Indexed to Core CPI" applied to a *rate* would make it 1.03%, 1.06%, and so on, which is almost certainly not intended. Presumably the $400k and $25k thresholds are meant.
  - **Overlap with existing law.** It does not say how this interacts with the existing 3.8% NIIT or with the HI tax status of S-corp distributions.
- **Fix:** "…a contribution equal to 1.0 percent of the lesser of (A) net investment income plus pass-through distributions, or (B) the excess of modified AGI over $400,000. The dollar amounts in this subparagraph are indexed…" Replace the de minimis rule with a phase-in, and state that the contribution is additive to §1411.

### B1-19 — §5(c)(2) universal Core CPI indexing applies to percentages and is unclear for co-pays and brackets
- **Cite:** §5(c)(2) L162; §4(b)(8) L108; §5(e)(1) L175; §5(a)(2)(C) L145.
- **Severity:** Major. **Type:** ambiguity.
- **Text:** "All statutory caps, thresholds, penalties, and administrative limits under this Act are indexed to Core CPI unless otherwise specified." Also "not to exceed 0.2% of annual HTF outlays, indexed to Core CPI" (L108).
- **Why it matters:**
  - **Percentages.** Read literally, this indexes the 7% admin cap, the 5%-of-AGI cap, the 3% deficit trigger, the 1.5% QIP withhold, and the 0.2% outlay share. Indexing a share of outlays double-counts growth.
  - **Co-pays.** Co-pay dollar amounts are neither "caps" nor "thresholds", so they may stay frozen while the income tiers are indexed. That would erode co-pays in real terms.
  - **Brackets and FPL.** It is not clear whether the payroll bracket thresholds are indexed. Without indexing, bracket creep moves more wages into the 16%+ brackets every year. FPL is already indexed by HHS, so this would index it twice.
- **Fix:** Replace §5(c)(2) with an explicit list of dollar amounts that are indexed (income tiers, bracket thresholds, co-pay dollar amounts, penalty dollar amounts), rounded to set increments. State that percentages are not indexed. Remove "indexed to Core CPI" from L108 and L145 (for rates) and from L175.

### B1-20 — Employer MOE prong (ii) base year is undefined: it either self-extinguishes or invites gaming
- **Cite:** §5(a)(5)(A)(ii) L154.
- **Severity:** Major. **Type:** ambiguity / perverse-incentive.
- **Text:** "the employer's **inflation‑adjusted prior‑year spending** on employee health benefits."
- **Why it matters:**
  - **If "prior year" rolls forward,** then once essential coverage moves to the HTF, prior-year health spending collapses. Prong (ii) disappears after one or two years and the MOE falls to the 7.5% floor (or $0 under reading (a) in B1-06).
  - **If the base is fixed pre-enactment,** the date is not specified. Employers will cut benefits or shift costs to employees in the base year to lower it.
  - **Supplemental benefits.** It is unclear whether supplemental benefits still provided count as "health benefits", which could mean paying twice.
  - **Retirees.** It is unclear whether retiree health (OPEB) is included.
- **Fix:** Fix the base: "average annual employer spending for essential-services coverage during calendar years [2024–2025], increased by Core CPI", with an anti-abuse rule for reductions after the date of introduction. Exclude supplemental benefits, and address retiree benefits explicitly.

### B1-21 — Employer MOE and ADHC have no enforcement, collection, or penalty mechanism
- **Cite:** §5(a)(5) L153–155; §8 L314–326.
- **Severity:** Major. **Type:** gap.
- **Text:** "Evasion via misclassification is prohibited and subject to penalties under **Section 8**." (L155). §8 contains only fraud penalties tied to "improper HTF payments" (L317).
- **Why it matters:** Employer under-remittance is not "improper HTF payment", so §8 does not reach it. No agency is assigned to assess, audit, or collect, and there is no interest, lien, or levy authority, and no statute of limitations.
- **Fix:** Administer the MOE and ADHC as IRC excise taxes (see B1-12) with standard assessment and collection. Add a specific misclassification penalty, for example cross-referencing worker-classification rules.

### B1-22 — Employer MOE scope: government employers, nonprofits, small firms, union contracts, retirees
- **Cite:** §5(a)(5)(A) L154; §5(a)(1) L133–140.
- **Severity:** Major. **Type:** gap.
- **Text:** "Employers shall remit…" (no exceptions).
- **Why it matters:**
  - **State and local governments** would pay the employer payroll contribution, the Employer MOE, *and* the Medicaid MOE. A federal tax on states as employers raises intergovernmental-immunity and anti-commandeering questions. **[legal flag]**
  - **Small employers** that never offered coverage pay at least 7.5% of payroll on top of the payroll contribution, with no transition relief. ADHC has a <25 safe harbor; the MOE does not.
  - **Collective bargaining agreements** with health terms that run past the effective date are not addressed. §10(e)(3) covers multiemployer funds only.
  - **Retiree health obligations** are not addressed (see B1-20).
- **Fix:** Add explicit treatment for governmental employers, a small-employer phase-in, a CBA transition rule (applying at expiration, with reopener rights), and retiree-benefit rules.

### B1-23 — ADHC: undefined causation standard and administrator, an incoherent "new coverage" exception, and large cost
- **Cite:** §5(a)(5)(B) L155.
- **Severity:** Major. **Type:** ambiguity / gap.
- **Text:** "…layoffs or position eliminations **caused in material part** by AI, automation, robotics, outsourcing, or offshoring… for **5 years**… unless … (ii) the worker attains **new coverage**…"
- **Why it matters:**
  - **Causation.** There is no decision-maker, burden of proof, evidentiary standard, notice requirement, or appeal. "Material part" will be litigated for every reduction in force.
  - **"New coverage".** Under universal HTF coverage every displaced worker already has coverage, so the exception is meaningless unless it means "new employment generating AMERICA contributions."
  - **Cost.** For an $80k worker: $7,464 a year (payroll contribution only) to $13,464 a year (if the 7.5% MOE is additive), so about $37k–$67k over 5 years before indexing. That is 47–84% of one year's wage, per displaced worker.
  - **Scope and timing.** Whether "outsourcing" includes domestic contractors is unclear. There is no effective date, so the treatment of displacements before enactment is unknown.
- **Fix:** Assign the program to DOL/Treasury with WARN-style notice, a defined causation test (for example, a certification on the WARN notice or a rebuttable presumption tied to a capital-investment disclosure), and an appeal process. Replace "new coverage" with "new employment or self-employment subject to contributions." Cap the liability, add an effective date, and define "outsourcing."

### B1-24 — ADHC is gameable
- **Cite:** §5(a)(5)(B) L155.
- **Severity:** Major. **Type:** perverse-incentive.
- **Text:** Exceptions for "insolvency or closure", the "<25 employees" safe harbor that "may apply", and "equivalent employment."
- **Why it matters:** Predictable avoidance:
  - Reclassify layoffs as performance terminations.
  - Automate through attrition and hiring freezes, which create no "displacement".
  - Create new roles offshore rather than displacing domestic ones.
  - Close or spin off a subsidiary to claim "closure".
  - Split into entities under 25 employees. No controlled-group aggregation is specified, and the safe harbor is discretionary ("may").
  - Offer nominal "equivalent employment" that workers decline.

  The tax also raises the cost of *any* US hire who might later be automated, which discourages domestic hiring at the margin.
- **Fix:** Apply controlled-group aggregation (IRC §414(b)/(c)) [verify]. Define "equivalent employment" (wage ≥ 90%, commute radius). Make closure relief subject to a successor-liability rule. Consider replacing the per-worker tail with a capped, transparent automation surcharge if the intent is revenue rather than deterrence.

### B1-25 — Medicaid MOE: undefined base year, inequity between expansion and non-expansion states, undefined enrollment adjustment
- **Cite:** §5(a)(4) L151; §3(12) L56.
- **Severity:** Major. **Type:** ambiguity / perverse-incentive.
- **Text:** "…equal to **pre‑Act levels**, with state contributions indexed to Core CPI and **adjusted for enrollment**."
- **Why it matters:**
  - **Base year.** "Pre-Act levels" has no year, so states may cut Medicaid before enactment to lower their base.
  - **Inequity.** States that expanded under the ACA, or that fund generous LTSS, lock in high payments, while non-expansion states lock in low ones, for identical HTF coverage of their residents.
  - **Enrollment adjustment.** Medicaid enrollment stops existing once the HTF replaces it, so the adjustment has nothing to measure.
  - **Indexing.** Core CPI indexing likely under-tracks state revenue growth, which favors states.
  - **Legal.** Requiring state payments into a federal fund raises the Spending Clause coercion and anti-commandeering questions in *NFIB v. Sebelius*, 567 U.S. 519 (2012). **[legal flag]**
- **Fix:** Fix the base (for example, the FY2024–2025 average state share), adjust by state resident population (not "enrollment"), and set a schedule. Structure the MOE as a condition on remaining federal grants rather than a direct mandate, so it holds up under *NFIB*.

---

## C. Co-pays and cost-sharing — §4(d)

### B1-26 — Income tiers: household variants exist only for the low tier, creating a marriage penalty; "household" is undefined
- **Cite:** §4(d)(1)–(4) L114–117; §3(7) L51.
- **Severity:** Major. **Type:** ambiguity / perverse-incentive.
- **Text:** "Low‑Income (≤ $75,000 AGI individual / $150,000 household)"; "Mid‑Income ($75,001–$200,000)"; "High‑Income (>$200,000)"; "Very‑High‑Income (>$500,000)."
- **Why it matters:**
  - **Undefined mid range for households.** For a household between $150,001 and $200,000, "mid" works only by implication.
  - **Marriage penalty at higher tiers.** The mid, high, and very-high tiers have a single threshold. Two unmarried people at $190k each are both "mid", but married they have $380k and are "high", so their co-pays double. Two people at $300k each are "high" but married at $600k are "very high", and co-pays triple.
  - **No family-size adjustment.** A family of six at $151k is in the same tier as a single person at $76k.
  - **"Household" undefined.** It could mean the tax filing unit, MFJ, residence, or something else. Married filing separately and dependents (for example, an adult child on their parents' return) are not addressed.
- **Fix:** Define "household" as the tax filing unit. Set all tier thresholds by filing status (for example, MFJ = 2× single), or tie the tiers to FPL multiples, which adjust for family size automatically.

### B1-27 — Tier boundaries create co-pay cliffs (quantified)
- **Cite:** §4(d)(1)–(4) L114–117.
- **Severity:** Minor. **Type:** perverse-incentive.
- **Text:** Same as B1-26.
- **Why it matters:** Illustrative annual use: 4 primary care visits, 4 lab orders, 2 specialist visits, 2 imaging studies, 1 ER visit, 12 Rx fills (at the full co-pay).

  | Tier | Annual co-pays |
  |---|---|
  | Low | $50 ER + $50 specialist + $50 imaging + $120 Rx = **$270** |
  | Mid | $80 primary care + $40 labs + $100 ER + $100 specialist + $100 imaging + $240 Rx = **$660** |
  | High (2×) | **$1,320** |
  | Very high (3×) | **$1,980** |

  So $1 of AGI above $75k costs about $390, and $1 above $200k or above $500k costs about $660. One hospital admission makes the cliff bigger if the hospital cap is doubled (B1-29). The cliffs are small relative to income above $200k, but at $75k they are a meaningful notch. People near the boundary can also manage AGI (for example, IRA contributions), which is fine in itself but makes the cliffs arbitrary.
- **Fix:** Use a phase-in band at each boundary (for example, co-pays scale linearly from the low to the mid schedule between $75k and $90k), or accept the notches knowingly and say so in the findings.

### B1-28 — AGI as the co-pay base: stale data, non-filers, and zero or negative AGI
- **Cite:** §3(7) L51; §4(d)(5) L118.
- **Severity:** Major. **Type:** ambiguity / perverse-incentive.
- **Text:** "AGI. As reported on the **most recent federal tax return**…"; "Total co-pays are capped at **5% of AGI** annually."
- **Why it matters:**
  - **Stale data.** In January–April the "most recent return" is two years old. Someone who loses their job pays co-pays based on old high income.
  - **Non-filers.** Many low-income people and some retirees are not required to file and have no AGI. Their tier and cap are undefined.
  - **Zero or negative AGI** (business losses, NOLs, real-estate losses) produces a $0 cap, so all co-pays are refunded. This gives free care to wealthy people with paper losses.
  - **Nontaxable income.** Untaxed Social Security, municipal bond interest, and Roth distributions are excluded from AGI, which puts asset-rich retirees in the low tier.
- **Fix:** Use MAGI (adding back tax-exempt interest, untaxed Social Security, and foreign earned income, as in IRC §36B(d)(2)(B) [verify]). Set a floor (for example, the cap is the greater of 5% of MAGI or $X, with $0 below 138% of FPL). Allow current-year attestation with reconciliation. Assign non-filers to the low tier with a cap based on FPL.

### B1-29 — Hospital-day caps: unclear whether multiplied, same $500 cap for low and mid, interaction with the 5% cap
- **Cite:** §4(d)(1)–(4) L114–117.
- **Severity:** Minor. **Type:** ambiguity.
- **Text:** Low: "hospital day $25 (max $500/yr for this category)". Mid: "hospital day $50 (max $500/yr)". High/Very-High: "Co‑pays in paragraph (2) are doubled/tripled."
- **Why it matters:** It is unclear whether "co-pays … doubled" also doubles the $500 cap; it could be read either way. Low and mid share the same $500 cap: low reaches it at 20 days, mid at 10. The 5% AGI cap binds first only when AGI is under $10k, which means very little for low earners. "Price if lower" (Rx) under the multipliers is also unclear: is it $40 or the price?
- **Fix:** State: "The per-category maximums are multiplied by the same factor." Consider a lower cap for the low tier.

### B1-30 — Low tier silently sets primary care and labs to $0; categories not listed are undefined
- **Cite:** §4(d)(1)–(2) L114–115.
- **Severity:** Minor. **Type:** ambiguity.
- **Text:** Low: "$0 for Essential Services **except**: ER… specialist… imaging…" (no primary care, no labs). Mid lists "primary care $20 … labs $10."
- **Why it matters:** The structure implies $0 for primary care and labs in the low tier. That is probably intended, but it should be stated. Many categories are listed in neither tier: DME, home health, LTSS/HCBS, dental, hearing aids, surgery and procedures, outpatient therapy, SNF days, and dialysis. In the mid tier, "$0 except" is not stated, so it is unclear whether unlisted services are $0 or open to any co-pay.
- **Fix:** Add "Services not listed in this paragraph have no co-pay" to each tier, or provide a complete schedule.

### B1-31 — The exemptions paragraph is garbled and "pediatric" is undefined
- **Cite:** §4(d)(7) L120.
- **Severity:** Minor. **Type:** ambiguity.
- **Text:** "Preventive care, vaccinations, pediatric services, and **telemedicine overhead adjustments are exempt**; telemedicine co‑pays mirror in‑person."
- **Why it matters:** "Telemedicine overhead adjustments are exempt" has no discernible meaning. "Pediatric" has no age limit (under 18, 19, 21, or 26?). "Preventive" should be tied to USPSTF A/B, ACIP, and Bright Futures [verify]. If "pediatric services" means all services to children, then children pay $0 for everything, and that should be said plainly.
- **Fix:** "No co-pay applies to (A) any service furnished to an individual under age 19; (B) preventive services rated A or B by USPSTF, ACIP-recommended vaccines, and HRSA women's and children's preventive guidelines." Delete the telemedicine overhead clause.

### B1-32 — The 5% OOP cap's mechanics and scope are incomplete
- **Cite:** §4(d)(5)–(6) L118–119; §5(h)(3) L193; §5(a)(1)(B) L139.
- **Severity:** Major. **Type:** gap / ambiguity.
- **Text:** "capped at 5% of AGI annually, tracked via the NHP; **excess automatically refunded**." "Providers collect co‑pays."
- **Why it matters:**
  - **Collection.** Providers collect at the point of service with no real-time cap check, so beneficiaries pay out of pocket and wait for refunds. This needs real-time claims-level cap tracking.
  - **Scope.** It is not specified whether supplemental-plan cost-sharing, payments to non-participating providers, or visitor charges count.
  - **Other costs.** The cap excludes the employee AMERICA contribution. A worker at $40k could pay 5% contribution ($2,000) plus 5% co-pays ($2,000), so 10% of income. If 9.5% is the employee rate, up to 14.5%. That is higher than many single-payer descriptions imply.
  - **Refunds.** The refund source, timing, and treatment of HSA-paid co-pays are not stated.
- **Fix:** Require real-time cap accounting through the NHP, with a provider duty to stop collecting once the cap is met. Specify the refund timeline (for example, 30 days) and state what counts toward the cap.

### B1-33 — "HHS Ombuds Office" is referenced but never established
- **Cite:** §4(d)(8) L121; §7(e) L281–283.
- **Severity:** Minor. **Type:** gap.
- **Text:** "appeal co‑pay determinations to the **HHS Ombuds Office**."
- **Why it matters:** The only ombuds office established is the TOO, which handles transition matters only. Co-pay appeals have no forum, and the "binding" decision has no defined agency issuing it.
- **Fix:** Either broaden the TOO into a permanent "Beneficiary Ombuds Office", or establish a separate office with defined procedures.

---

## D. Coverage scope, supplemental market, HSAs — §§3–4

### B1-34 — Supplemental minimum benefits duplicate Essential Services, which supplemental plans are barred from duplicating
- **Cite:** §4(b)(6) L106; §3(2) L46; §10(e)(1) L353; §7(g)(3) L295.
- **Severity:** Blocker. **Type:** contradiction.
- **Text:** Essential Services include "basic dental (preventive, basic restorative…)", "hearing (including audiology and hearing aids)", "vision (including medically necessary lenses/frames)" (L46). Every supplemental plan "shall, at minimum, cover: (A) dental (preventive and basic restorative); (B) adult vision hardware…; (C) hearing aids…" (L106). ERISA plans "may not offer coverage duplicative of Essential Services" (L353), and MA organizations "shall not offer … coverage duplicative of Essential Services" (L295).
- **Why it matters:** As written, supplemental plans must cover what they are prohibited from covering. A possible intended reading is that supplemental plans cover benefits beyond the HTF's "basic" or "medically necessary" level, or cover DHV only during the §7(a)(3) phase-in. Neither reading is in the text.
- **Fix:** Pick one: (a) supplemental minimums apply only "to the extent not covered by the HTF", for example cosmetic or premium lenses, upgraded hearing aids, and major restorative dental; or (b) the minimums apply only until DHV phase-in under §7(a)(3) is complete. Conform §10(e)(1) and §7(g)(3) to the chosen reading.

### B1-35 — Guaranteed issue and community rating in a voluntary supplemental market, plus a benefit floor on every supplemental product
- **Cite:** §4(b)(6)–(7) L106–107.
- **Severity:** Major. **Type:** perverse-incentive.
- **Text:** "guaranteed issue, no pre‑existing condition exclusions … community rating within HHS age bands"; "Any supplemental plan offered in the United States shall, at minimum, cover…"
- **Why it matters:**
  - **Adverse selection.** With no mandate and no open-enrollment limit, people buy supplemental coverage when they need dental or hearing work and drop it afterward. That is a textbook adverse-selection spiral.
  - **Niche products.** "Any supplemental plan" must include dental, vision, and hearing, which bans narrow products such as private-room riders, travel coverage, cancer indemnity, and fertility riders unless they are bundled.
  - **Unclear status.** It is not stated whether hospital indemnity, accident, and disability-income products (currently "excepted benefits") are "supplemental plans."
- **Fix:** Add open-enrollment periods and late-enrollment penalties or waiting periods. Apply the minimum benefits only to plans marketed as comprehensive supplemental, or to SSP-branded plans, and exempt excepted benefits as defined under PHSA §2791(c) [verify].

### B1-36 — "They may not deny or delay HTF‑covered services" does not fit supplemental insurers
- **Cite:** §4(b)(2) L102.
- **Severity:** Minor. **Type:** ambiguity.
- **Text:** "Private insurers may offer supplemental coverage …; they may not deny or delay HTF‑covered services."
- **Why it matters:** Supplemental insurers do not pay for HTF services, so they have nothing to deny. If the clause is meant to stop them conditioning supplemental benefits on HTF utilization review, it should say that.
- **Fix:** Delete it, or restate it as: "may not condition, coordinate, or require prior authorization for any Essential Service."

### B1-37 — Refundable tax credits for supplemental coverage: no amount, eligibility, or IRC section
- **Cite:** §4(b)(3) L103.
- **Severity:** Minor. **Type:** gap.
- **Text:** "low‑income participants receive refundable tax credits for supplemental coverage where appropriate."
- **Why it matters:** This creates an open-ended entitlement with no amount, no income definition, and no IRC home. It also overlaps with §4(b)(8) HMCB credits, which are capped at 0.2% of outlays.
- **Fix:** Specify the amount, the income test, and an IRC section, or delete it and rely on §4(b)(8).

### B1-38 — HSA preservation will not work: IRC §223 requires HDHP coverage
- **Cite:** §4(b)(5) L105; §3(9) L53; §2(b)(2) L35.
- **Severity:** Major. **Type:** gap (stated effect won't follow).
- **Text:** "nothing in this Act restricts new or existing HSAs."
- **Why it matters:** Under IRC §223(c)(1), a person can contribute to an HSA only while covered by a high-deductible health plan and no other disqualifying coverage. Universal HTF coverage with first-dollar or near-first-dollar coverage is not an HDHP and would likely be disqualifying coverage [verify how Treasury would classify it]. Without amending §223, new HSA contributions stop, and existing balances can only be spent down.
- **Fix:** Amend §223 so that HTF coverage is treated as permitted coverage and any individual covered by the HTF is HSA-eligible, with a contribution limit set by statute. State the revenue cost.

### B1-39 — Undocumented residents and visitors: conflicting coverage, payroll without benefits, ITIN contradiction
- **Cite:** §4(a) L98; §4(c) L111; §3(5)–(6) L49–50; §8(a)(4) L320.
- **Severity:** Major. **Type:** contradiction / ambiguity.
- **Text:** Visitors are "billed under Section 4(c)" "while ensuring **immediate coverage for emergencies, pregnancy‑related care, and communicable‑disease control**" (L98). "non‑fraudulent missed co‑pays by citizens, Lawful Residents, **or ITIN filers**" (L320).
- **Why it matters:**
  - **Who gets "immediate coverage".** It is unclear whether this applies to Visitors (which would contradict billing them at Medicare + 20%) or only to newly arrived lawful residents still in a residency waiting period.
  - **Undocumented residents** fall under "Visitor". Under the uncertain-reading default, they are billed for emergency care that hospitals must provide under EMTALA (42 U.S.C. §1395dd). That is largely uncollectible, and under global budgets it becomes hospital bad debt.
  - **Payroll without coverage.** Undocumented workers on payroll pay the employee contribution, and their employers pay the employer contribution, but the workers are not covered.
  - **ITIN contradiction.** §8(a)(4) implies ITIN filers have co-pays, and therefore coverage, which contradicts §3(5)–(6).
  - **Children.** US-citizen children of undocumented parents are covered, but non-citizen siblings are not, so mixed-status families are split.
- **Fix:** Pick and state a policy: (a) emergency, pregnancy, and communicable-disease care is HTF-covered regardless of status, with no billing; or (b) visitors are billed for everything except EMTALA stabilization and public-health services. Address payroll contributions by ineligible workers (refund, or coverage). Reconcile §8(a)(4).

### B1-40 — "Lawful Resident" leaves out major populations: nonimmigrants, new arrivals, DACA, citizens abroad, territories
- **Cite:** §3(5)–(6) L49–50; §4(a) L98.
- **Severity:** Major. **Type:** gap.
- **Text:** "lawfully present … and meets residency standards defined by HHS"; "substantial‑presence principles."
- **Why it matters:**
  - **Nonimmigrants.** Students and temporary workers (F-1, H-1B, L-1) pay payroll contributions. Whether they are covered depends on HHS rules not yet written.
  - **Waiting periods.** Substantial-presence (183-day-style) tests would leave new green-card holders and newborn non-citizens uncovered for months.
  - **DACA.** The status of DACA recipients under "lawfully present" has been contested in regulation and litigation [verify the current status].
  - **Citizens abroad** are always eligible. Nothing stops expatriate citizens, who may not pay contributions, from returning for elective care, which is the "medical tourism" the bill wants to prevent.
  - **Territories.** It is unclear whether "United States" includes PR, GU, VI, AS, and MP. Territory Medicaid is capped today, and MAC seats are per *state* (B1-59).
- **Fix:** Define eligibility directly in statute (for example, citizens and nationals residing in the US; LPRs; refugees and asylees; other lawfully present aliens with a stated period of residence; children under 19 regardless of status). Set a statutory residency test for citizens returning from abroad, and define "United States" to include the territories.

### B1-41 — Visitor billing invites status screening and is hard to collect
- **Cite:** §4(c) L111.
- **Severity:** Major. **Type:** perverse-incentive / gap.
- **Text:** "Visitors shall be billed post‑service at HHS‑established fair market rates based on Medicare schedules **plus 20%** administrative fee."
- **Why it matters:**
  - **Collection.** The provision does not say who bills or collects (provider or HTF), or who keeps the revenue under global budgets. If hospitals keep it, it is outside the budget. If the HTF keeps it, hospitals have no reason to collect.
  - **Chilling effect.** Providers must verify immigration and residency status before service to decide whom to bill. That discourages care-seeking for the communicable diseases §4(a) wants treated.
  - **No rate base.** Medicare fee schedules do not exist for many covered services (dental, hearing aids, HCBS). See B1-43.
- **Fix:** Have the HTF pay providers for all care and pursue visitor recovery itself (through insurers, travel insurance, and reciprocity agreements). Bar status verification as a precondition for emergency or public-health care.

### B1-42 — "Essential Services" is not operational: Medicare-based baseline, unclear essential vs. non-essential line, substantive preemption inside a definition
- **Cite:** §3(2) L46; §4(b)(2) L102; §7(g)(6) L304.
- **Severity:** Major. **Type:** ambiguity / gap.
- **Text:** "…initially based on those covered under Medicare as of 2026 … preempting conflicting state restrictions …"
- **Why it matters:**
  - **Medicare is a poor baseline for the whole population.** Its coverage is designed around people 65+ and people with disabilities. It has thin pediatric, obstetric, and newborn coverage, no national formulary (B1-15), and no fee schedules for dental, hearing aids, or HCBS. Coverage is also set through thousands of NCDs and LCDs that differ by region.
  - **"Non-essential" is never defined**, yet it governs what supplemental plans may sell. That makes it one of the most consequential lines in the bill.
  - **Who classifies.** §7(g)(6) has HHS classify MA extras, which conflicts with §6(a)(3) (the Secretary may not change benefits) and §6(e)(2) (MAC authority).
  - **Hyde Amendment.** Whether the annual Hyde rider would reach HTF outlays depends on how they are appropriated. **[legal/policy flag; not analyzed]**
  - **Drafting.** Preemption (a substantive operative rule) is placed in a definition, and "specified adult indications" for orthodontia has no one assigned to specify them.
- **Fix:** Define Essential Services by statutory categories (as ACA §1302(b) does [verify]) with an initial HHS benefit rule, and treat the Medicare NCDs and LCDs as the starting point only for adult medical services. Define "non-essential" as everything not on the published Essential Services list. Move the preemption language to §10, and assign orthodontia indications to the MAC.

---

## E. Payment and cost control — §5(c)–(l)

### B1-43 — "100% of current Medicare schedules" has no fixed referent and creates a revenue shock
- **Cite:** §5(c)(1) L161.
- **Severity:** Major. **Type:** ambiguity / gap.
- **Text:** "Maximum reimbursement rates … tied to **100% of current Medicare schedules**, indexed annually to Core CPI."
- **Why it matters:**
  - **Which "current" schedule?** It could be frozen at enactment or the schedule in effect each year. If Medicare's payment titles are superseded (B1-14), no one maintains the schedules: the RVU and RUC process, the IPPS weights, and the OPPS APCs.
  - **"Maximum" with no floor.** HHS could pay below Medicare.
  - **Revenue shock.** Commercial payers today pay hospitals well above Medicare (RAND hospital price studies report about 2× to 2.5× on average [verify]). Moving the commercially insured to 100% of Medicare is a large revenue cut for hospitals. Combined with global budgets indexed only to CPI plus a margin, closures are likely, especially rural ones. That works against Finding 4's promise to "preserve existing provider networks."
  - **Gaps.** No Medicare schedule exists for dental, hearing aids, vision hardware, HCBS, or many pediatric services.
- **Fix:** Have HHS maintain the HTF fee schedules, starting from the Medicare schedules in effect for CY[2026] and updated under a stated methodology. Set a floor and a transitional uplift (for example, a glide path from the blended commercial/Medicare rate to the target over 5 years). Direct HHS to build schedules for categories Medicare doesn't price.

### B1-44 — Three payment systems with no rule for how they interact; "All-Payer" in a single-payer system
- **Cite:** §5(c)(1) L161; §5(d)(1)–(3) L165–172.
- **Severity:** Major. **Type:** ambiguity.
- **Text:** Fee-schedule maximums (L161); "All‑Payer Global Budgets" for hospitals (L165); "risk‑adjusted capitation" for primary care and behavioral health (L172).
- **Why it matters:**
  - **Hospital payment.** It is unclear whether hospitals are paid by global budget alone, by fee schedule capped by the budget, or by fee-for-service reconciled to the budget.
  - **"All-payer".** In a single-payer system the remaining payers are visitors, WC, auto, and supplemental plans. Whether their payments count against the budget is not stated.
  - **Physician payment inside hospitals.** How employed physicians and hospital-based professional fees are treated is not stated.
- **Fix:** Specify the hospital payment mechanism, the reconciliation process, and which revenues count toward the global budget.

### B1-45 — No volume control outside hospitals, and no medical-necessity review: the cost discipline the bill promises won't follow from the text
- **Cite:** §5(d) L164–172; §6(c)(1)–(2) L236–237; §2(b)(3) L36.
- **Severity:** Major. **Type:** gap (stated effect won't follow).
- **Text:** Global budgets apply to hospitals only. "Medical necessity … determined by qualified providers." "without prior authorization."
- **Why it matters:** Physician, drug, DME, home health, LTSS, dental, and imaging spending outside hospitals face only a price cap (B1-43), not a volume or spending cap. With near-zero co-pays for the low tier, no prior authorization, and no payer medical-necessity review, there is no mechanism in §§1–12 to enforce "budget discipline" (Finding 4) or the §7(a)(6) savings. The only automatic stabilizer is the 0.5-point tax trigger (B1-50). Medicare itself retains medical review and LCDs.
- **Fix:** Add a sector-level expenditure target for non-hospital spending, with a conversion-factor adjustment (as the old Medicare SGR or Maryland's all-payer model did [verify]). Preserve the HTF's authority to adopt evidence-based coverage criteria and post-payment medical review, with prior authorization limited to a published list of high-cost or high-variation services.

### B1-46 — Global budget growth caps: unbounded waiver, aggregate (not per-capita) caps, incoherent acceleration rules
- **Cite:** §5(d)(1) L165–170; §7(a)(6)(E) L265.
- **Severity:** Major. **Type:** ambiguity / perverse-incentive.
- **Text:** "unless waived for population need or declared emergencies"; "If the HTF reserve threshold in Section 5(g)(3) is met **for two consecutive years**…"; "accelerate step‑down of the growth cap under Section **5(d)(1)(D)**."
- **Why it matters:**
  - **Waiver.** No one is named as able to waive, there are no criteria or limits, and nothing is reported. Every hospital will apply.
  - **Aggregate cap.** The cap is on aggregate growth, not per capita or age-adjusted. Population aging alone [verify magnitude] eats into a "+0.5 pt" long-run margin.
  - **Double-counting.** §5(g)(3)'s threshold is already "two months of outlays for two consecutive years", so "met for two consecutive years" may mean 2 or 4 years.
  - **Acceleration rules.** §7(a)(6)(E) points to (D), the terminal phase, which has nowhere further to step down to, unless the intent is to go below CPI + 0.5.
  - **Asymmetric incentive.** Acceleration is tied to reserve surpluses: the system tightens hospital budgets precisely when revenue is strong.
  - **Timing.** "Beginning in plan year 2" conflicts with the cap for "Plan Years 1–2."
- **Fix:** Name the waiver authority (Secretary, with MAC review), set criteria, a cap (for example, +1 pt), and reporting. Index the caps to per-capita age-adjusted growth. Rewrite the acceleration rule: "advance to the next phase in subparagraphs (A)–(C)." Reconcile the start year.

### B1-47 — Hospital global budgets plus nationwide free choice: money does not follow the patient
- **Cite:** §5(d)(1) L165; §6(c)(2) L237; §5(e)(5) L179.
- **Severity:** Major. **Type:** perverse-incentive.
- **Text:** "global budgets shall be adjusted only for approved capacity and population need" (L179); "Patients may seek care from any qualified provider nationwide" (L237).
- **Why it matters:** A hospital whose volume grows because patients choose it gets no extra revenue, so it has every reason to lengthen waits or discourage out-of-area patients. A hospital that loses volume keeps its budget. This is the known failure mode of fixed budgets without volume corridors.
- **Fix:** Add volume corridors (for example, ±3% with a marginal rate of 50% of the schedule beyond the corridor) and interregional patient-flow adjustments.

### B1-48 — The site-neutral exception is gameable; telehealth is caught in two rules
- **Cite:** §5(d)(2) L171; §4(e) L124.
- **Severity:** Minor. **Type:** perverse-incentive / ambiguity.
- **Text:** "Facility fees … are prohibited **unless HHS determines clear cost justification**." Telehealth is listed as "routine outpatient" (L171) and also paid at 80% (L124).
- **Why it matters:** The exception has no standard or process. Hospital outpatient departments will file cost reports to qualify. It is also unclear whether telehealth is paid at the site-neutral rate or at 80% of the in-person rate.
- **Fix:** Use a closed list of exceptions (for example, ED-based services, services that need hospital-level standby), and state one telehealth rule.

### B1-49 — Telemedicine "Parity" pays 80% and works against the rural-access finding
- **Cite:** §4(e) L124; §4(d)(7) L120; §2(a)(8) L28.
- **Severity:** Minor. **Type:** contradiction / perverse-incentive.
- **Text:** "Telemedicine Parity. Telemedicine services are reimbursed at **80%**…"; "telemedicine co‑pays mirror in‑person."
- **Why it matters:** The heading says parity and the text says a 20% cut. The patient pays a full co-pay while the provider gets 80%, so the provider's net revenue per telehealth visit falls by more than 20%. That discourages the rural telehealth that Finding 8 promotes. There may be a policy rationale for the cut (lower overhead), but the heading is wrong.
- **Fix:** Rename the heading, or set parity for behavioral health and rural services and 80% for others. Consider a reduced co-pay to match.

### B1-50 — Sustainability triggers: undefined horizon, unspecified rates, conflict with the 9.5% cap, executive rate-setting
- **Cite:** §5(g)(2)–(3) L186–187.
- **Severity:** Major. **Type:** ambiguity.
- **Text:** "If **projected** deficits exceed 3% of outlays, automatic, temporary adjustments shall increase AMERICA Act payroll rates by up to 0.5 percentage points **across brackets**…"; "the Secretary **may reduce**…"
- **Why it matters:**
  - **Horizon.** The projection period is undefined (next year? 5 years? cumulative?).
  - **Who decides.** "Up to" makes the size of an "automatic" increase discretionary, but no one is designated to decide it.
  - **Which rates.** It is unclear whether employer, employee, or both rise. An employee increase could exceed the 9.5% cap in §5(a)(1)(B).
  - **Duration.** "Temporary" is undefined, with no sunset.
  - **Size.** 0.5 pt of payroll is small relative to a 3% outlay gap: 0.5 pt × the wage base ≈ $50B [verify], which may well be less than 3% of HTF outlays.
  - **Legal.** Delegating tax-rate changes to the Secretary (up and down) raises nondelegation and Origination concerns. **[legal flag]**
- **Fix:** Define the projection (for example, "the actuarial projection for the succeeding Plan Year"), make the adjustment formulaic (the amount needed to close the gap, up to a cap), specify the split between employer and employee rates, override the 9.5% cap explicitly or not, and set a sunset.

### B1-51 — Duplicative reserve-reporting rules; a one-month floor in Plan Year 1
- **Cite:** §5(g)(4) L188; §7(f)(3) L288; §5(g)(1) L185.
- **Severity:** Minor. **Type:** contradiction.
- **Text:** §5(g)(1) says "publish quarterly reserve metrics", while §5(g)(4) and §7(f)(3) say "monthly … during Plan Years 1 through 3", with weekly reporting below the floor.
- **Why it matters:** Three overlapping cadences make it unclear which reporting rule controls in a given year. The one-month floor in PY1 (before most revenue flows) depends on the HI transfer timing (B1-16).
- **Fix:** Consolidate into §5(g)(4) and cross-reference it from §7(f)(3).

### B1-52 — Capital Budget Board: no composition, no defined scope, no thresholds in statute
- **Cite:** §5(e)(2)–(5) L176–179.
- **Severity:** Major. **Type:** gap.
- **Text:** "A federal Capital Budget Board shall approve major capital expenditures … exceeding thresholds set by rule…"
- **Why it matters:**
  - **Composition.** Members, appointments, terms, and conflicts of interest are not specified. This is an Appointments Clause issue if the Board makes binding decisions. **[legal flag]**
  - **Scope.** It is unclear whether privately financed capital (for example, a private ASC built with no federal funds) is covered. If so, it is a nationwide CON regime. If not, the "no volume gaming" goal fails because private capacity can simply be built.
  - **Process.** There is no appeal or timeline.
- **Fix:** Specify composition, appointment, scope (for example, all HTF participating providers), dollar thresholds, decision deadlines, and an appeal process.

### B1-53 — The 7% admin cap is undefined, has no consequence, and loosely binds
- **Cite:** §5(f) L182.
- **Severity:** Minor. **Type:** ambiguity.
- **Text:** "HTF administrative expenditures shall not exceed 7% of total HTF outlays."
- **Why it matters:** "Administrative" is not defined: it is unclear whether fraud detection, the NHP, the MAC, the CBB, the TOO, or contractor costs count. Medicare's own admin share is commonly cited at a low single-digit percentage [verify], so 7% is permissive and could absorb large waste. There is also no consequence for a breach in §5. (§17(b), out of scope, requires a corrective plan.)
- **Fix:** Define administrative expenses, consider a lower cap that steps down over time, and cross-reference the consequence.

### B1-54 — QIP inside global budgets; shared savings may double-count
- **Cite:** §5(k)(2), (6), (7) L202, L206–207.
- **Severity:** Minor. **Type:** ambiguity.
- **Text:** "withhold 1.5% … earn back … up to an additional 1.5% bonus"; "Budget Neutrality"; "Shared‑Savings Arrangement."
- **Why it matters:** It is unclear how a 1.5% withhold applies to a fixed global budget (reducing the budget, or the payments under it). Shared savings for multi-specialty groups against "targets" may pay out for savings already captured by global budgets or capitation. The specs are due "90 days before each performance year", but PY2 is the first performance year and there is no deadline for the initial rule.
- **Fix:** State how QIP applies to global-budget and capitated entities, and exclude savings already counted under global budgets from the SSA benchmark.

### B1-55 — Access standards: on whom they apply, no duty to accept patients, and penalties that reward closing panels
- **Cite:** §5(l)(1)–(4) L210–217.
- **Severity:** Major. **Type:** perverse-incentive / gap.
- **Text:** "Entities failing standards … financial penalties up to **$100,000 per instance**."
- **Why it matters:**
  - **No defined "entity".** With no networks (§6(c)(2)), it is unclear who owes a patient a 14-day appointment: the solo physician, the health system, or the region.
  - **Perverse incentive.** There is no duty to accept new patients, so the cheapest way to meet the standard is to stop scheduling new patients and keep panels closed. Penalties then hit providers who try to serve everyone.
  - **Capacity.** Universal coverage with lower cost-sharing will raise demand, and capacity is fixed in the short run. Access standards cannot create clinicians. Section 13 workforce provisions are out of scope.
  - **Undefined "instance".** One late appointment, or one month of failures?
- **Fix:** Measure access at the regional or system level, with HHS responsible for the network. Penalize only entities that accept HTF patients and refuse access selectively. Define "instance" and cap aggregate penalties.

### B1-56 — The drug-supply provision overstates existing authority
- **Cite:** §6(d) L241.
- **Severity:** Minor. **Type:** ambiguity.
- **Text:** "suspend or narrow exclusivity through compulsory licensing consistent with federal law (including Bayh‑Dole march‑in authority and 28 U.S.C. § 1498)."
- **Why it matters:** 28 U.S.C. §1498 allows government use of patents with compensation in the Court of Federal Claims. It does not suspend FDA regulatory exclusivities (Hatch-Waxman, BPCIA, orphan drug). Bayh-Dole march-in (35 U.S.C. §203) reaches only federally funded inventions. Neither authority reaches "exclusivity" as the term is commonly used. There is also no coordination with the IRA Medicare negotiation program, which the HTF effectively replaces.
- **Fix:** Add an express statutory authority to waive or shorten FDA exclusivities for HTF purposes, with compensation, and address the transition from IRA negotiation. **[legal flag on takings]**

---

## F. Administration and governance — §6

### B1-57 — Mandatory participation, and no rule for non-participating providers or private essential-services markets
- **Cite:** §6(a)(2) L226; §6(b) L233; §3(4) L48.
- **Severity:** Major. **Type:** gap.
- **Text:** "any provider … that is Medicare‑certified or receives federal funds … **shall participate** … Failure to participate renders the entity ineligible for such federal funds."
- **Why it matters:**
  - **Private market.** Providers who give up all federal funds can opt out, but the bill does not say whether they may sell Essential Services privately, or whether patients may pay cash. §10(e)(1) bars ERISA plans from duplicating, but individual supplemental policies and direct primary care retainers are not addressed. This decides whether a two-tier system emerges.
  - **"Federal funds" is too broad.** It could include PPP-type loans and NIH grants, which would sweep in research institutions. **[legal flag on Spending Clause coercion of providers]**
- **Fix:** Decide on and state an opt-out regime (for example, the Medicare-style rule: opted-out providers may contract privately, no HTF payment, two-year opt-out). Narrow "federal funds" to health-program payments.

### B1-58 — §6(a)(3) and §6(e)(2) conflict on how benefits change; the $1M penalty has no defined target
- **Cite:** §6(a)(3) L227; §6(e)(2) L245; §3(2) L46.
- **Severity:** Major. **Type:** contradiction.
- **Text:** §6(a)(3): "Changes require **MAC approval and a joint resolution** of Congress within 90 days. Civil penalties up to $1,000,000 per violation apply." §6(e)(2): MAC recommendations "are **binding**"; Congress may override "only by **concurrent resolution** passed by a two‑thirds vote."
- **Why it matters:**
  - **Conflicting rules.** Under §6(a)(3) a change needs MAC approval plus an affirmative joint resolution. Under §6(e)(2) a MAC change takes effect unless Congress overrides it by a two-thirds concurrent resolution. The rules for adding a benefit are incompatible.
  - **Legal.** Concurrent resolutions with legal effect run into *INS v. Chadha*, 462 U.S. 919 (1983). **[legal flag]**
  - **Penalty target.** The $1M civil penalty has no defined target: the Secretary personally? The agency?
  - **Who can change co-pays.** §19(c) (out of scope) also lets Congress adjust co-pays by joint resolution, so there are three routes.
- **Fix:** Use one procedure: MAC recommendation → Secretary implements by rule → Congress may disapprove by joint resolution (Congressional Review Act-style). Delete the civil penalty or make it a personal-liability/Hatch-Act-style disciplinary provision with a defined target.

### B1-59 — MAC composition and operation
- **Cite:** §6(e)(1)–(3) L244–246; §3(2) L46.
- **Severity:** Major. **Type:** gap.
- **Text:** "Two physicians per state (100 total), selected by lottery; two‑year non‑renewable terms."
- **Why it matters:**
  - **Narrow membership.** The MAC is physicians only, yet it decides dental, hearing, vision, LTSS, pharmacy, mental health, and co-pays. Dentists, audiologists, optometrists, nurses, pharmacists, actuaries, health economists, and patients have no vote.
  - **Geography.** There are no seats for DC or the territories. A per-state allocation gives Wyoming the same weight as California.
  - **Selection.** The lottery pool is undefined (all licensed physicians? volunteers?). There are no conflict-of-interest rules (pharma/device consulting), compensation, staff, budget, quorum, or definition of the two-thirds base (members or those present).
  - **Turnover.** Terms are simultaneous and non-renewable, so the entire body turns over every two years with no institutional memory. "Biennial review" means each cohort does exactly one review.
  - **Legal.** Binding authority vested in lottery-selected private citizens raises Appointments Clause issues (*Buckley v. Valeo*, 424 U.S. 1 (1976); *Lucia v. SEC*, 585 U.S. 237 (2018) [verify reporter cite]). **[legal flag]**
  - **Acronym.** "MAC" collides with the existing statutory term "Medicare Administrative Contractor" (SSA §1874A [verify]).
- **Fix:** Broaden the membership categories. Stagger terms. Have the Secretary appoint members from a lottery-drawn slate. Add conflict-of-interest rules, staffing, a quorum, and a voting base. Rename the body (for example, "Essential Benefits Council").

### B1-60 — §6(a)(4)–(5) executive-interference provisions: tautology, plus a state-triggered "automatic" injunction
- **Cite:** §6(a)(4)–(5) L228–229.
- **Severity:** Minor (legal flag). **Type:** ambiguity.
- **Text:** "No executive action may alter this Act absent statute"; "a petition by 10 or more states shall trigger an **automatic preliminary injunction** pending expedited review by the Supreme Court."
- **Why it matters:** The first sentence restates existing law and adds nothing. The second raises Article III problems: standing, Congress directing injunctions without judicial findings, and Supreme Court original versus appellate jurisdiction (*Marbury v. Madison*). "Impair the HTF" is undefined. **[legal flag; not analyzed]**
- **Fix:** Replace it with an expedited-review provision (three-judge district court with direct appeal), a defined cause of action, and standing for states and beneficiaries.

### B1-61 — "No prior authorization" vs. "no new prior authorization"
- **Cite:** §6(c)(2) L237; §7(d)(2) L277.
- **Severity:** Minor. **Type:** contradiction.
- **Text:** "without prior authorization" vs. "Ongoing regimens shall not require **new** prior authorization during the continuity period."
- **Why it matters:** §7(d)(2) implies prior authorization exists after the continuity period, which contradicts §6(c)(2). If B1-45 is adopted (limited prior authorization), both need to change.
- **Fix:** Conform them once the B1-45 decision is made.

---

## G. Transition — §7

### B1-62 — Phase-gate delays don't move the hard sunset dates
- **Cite:** §7(a)(5) L257; §7(g)(1) L291; §10(c)(1)–(4) L344–347; §17(e) L421 (out of scope, but operative).
- **Severity:** Blocker. **Type:** contradiction.
- **Text:** "the Secretary shall obtain: (A) a **CBO cost estimate** showing no increase in the unified federal deficit…"; MA contracts not renewed "for plan years beginning on or after Plan Year 3"; FEHB, CHIP, and exchanges "by the start of Year 3."
- **Why it matters:** If a certification fails, §17(e) delays "the relevant phase" by 12 months. But the MA, FEHB, CHIP, and QHP sunsets are written as fixed dates, so they do not move. Tens of millions could lose their current coverage before the HTF is ready to take them. Also, CBO is a legislative-branch agency: the Secretary cannot "obtain" a CBO estimate on demand, and whether CBO acts is outside the executive's control.
- **Fix:** Make every sunset conditional: "the later of Plan Year 3 or the first Plan Year for which the certification under §7(a)(5) for the applicable phase has been made." Replace "obtain a CBO estimate" with a CMS/OACT actuarial certification, plus CBO review if CBO provides one within 60 days.

### B1-63 — Mental health, DHV, and LTSS are "phased in" in Years 3–4, but they are Essential Services with co-pays from FY2027
- **Cite:** §7(a)(3) L255; §3(2)–(3) L46–47; §4(d) L114–117; §12 L370.
- **Severity:** Major. **Type:** contradiction.
- **Text:** "phase in mental health, DHV, and LTSS coverage" (Years 3–4); co-pay rules for mental health and vision "begin in FY 2027."
- **Why it matters:** Medicare already covers mental health, so it is unclear what is being phased in. There are co-pays for services that may not yet be covered. Supplemental DHV minimums (B1-34) may be the gap filler, but this is not stated. "DHV" is used without definition (presumably dental, hearing, vision).
- **Fix:** Add a coverage-scope schedule by Plan Year to §7, and define DHV.

### B1-64 — LTSS as a universal Essential Service is a very large uncosted commitment
- **Cite:** §3(3) L47; §7(a)(3) L255; §5(a) L130–155.
- **Severity:** Major. **Type:** gap.
- **Text:** "LTSS. A covered category of Essential Services that includes HCBS and necessary institutional care…"
- **Why it matters:** Today LTSS is financed mainly by Medicaid after asset spend-down, with private payment and unpaid family care making up most of the rest. Universal LTSS with no asset test and functional eligibility set by HHS would add a large new cost (national LTSS spending is in the hundreds of billions [verify]). It would induce demand (formal care substituting for unpaid care) and displace the private LTC insurance market. None of the four financing pillars is sized to it, and the Medicaid MOE carries only the existing Medicaid LTSS share. The §4(b)(6)(D) "LTSS riders" also overlap with this coverage.
- **Fix:** Either (a) define LTSS eligibility thresholds and cost-sharing in statute (for example, a functional threshold of 2+ ADLs, cost-sharing for room and board) and add a dedicated financing source, or (b) phase LTSS in with a separate actuarial certification gate.

### B1-65 — Savings milestones: annual vs. cumulative, undefined baseline, no consequences, and timing inconsistent with the phase-out
- **Cite:** §7(a)(6)(A)–(E) L259–265.
- **Severity:** Major. **Type:** ambiguity.
- **Text:** "annual savings targets"; "$30B by end of Plan Year 1; $90B by end of Plan Year 3; $150B by end of Plan Year 5."
- **Why it matters:**
  - **Annual vs. cumulative.** "Annual" plus "by end of" could mean run-rate or cumulative. The difference is roughly 3× in the out-years.
  - **Baseline.** There is no baseline (CBO/CMS NHE projection? which vintage?).
  - **PY1 admin savings** of $30B are not plausible while private insurance is still primary (phase-out is Years 2–5).
  - **PY2 hospital-budget savings** of $30B conflict with the loosest growth cap (CPI + 2.5) in PY1–2.
  - **"Subject to judicial resolution"** is unexplained.
  - **Consequence.** Missing a target triggers only a "remediation plan", so the milestones do not discipline anything.
- **Fix:** Specify run-rate savings against a named baseline (for example, the CMS OACT NHE projection published most recently before enactment). Align the timing with the coverage cohorts. Tie misses to the §5(g)(2) adjusters or the phase gates.

### B1-66 — Chronic-condition SNPs continue through PY4, but MA contracts may not be renewed from PY3
- **Cite:** §7(g)(4)(B) L299; §7(g)(1) L291; §10(c)(4) L347.
- **Severity:** Major. **Type:** contradiction.
- **Text:** "C‑SNPs shall continue through Plan Year 4" vs. "CMS shall not enter into or renew Medicare Advantage contracts … for plan years beginning on or after Plan Year 3."
- **Why it matters:** C-SNPs are MA plans with annual contracts. To operate in PY3 and PY4 they must be renewed, which §7(g)(1) and §10(c)(4) forbid. D-SNP transition rules are due by "end of Plan Year 1", but the D-SNP end date is never stated.
- **Fix:** Add "except as provided in paragraph (4)" to §7(g)(1) and §10(c)(4). State the D-SNP end date.

### B1-67 — MA mechanics: calendar vs. plan year, funding source for capitation in PY2, traditional Medicare date, wrong cross-reference
- **Cite:** §7(g)(1)–(2), (5) L291–293, L302; §7(a)(2) L254.
- **Severity:** Major. **Type:** gap / contradiction.
- **Text:** "Existing contracts shall honor their current plan year"; "ensure seamless assignment of a primary care team **consistent with Section 5(k)**"; Part B/D flows consolidated into the HTF in Year 2.
- **Why it matters:**
  - **Calendar alignment.** MA contracts run on calendar years. If Plan Year is a fiscal year (B1-01), PY3 starts in October, and the gap or overlap is about 3 months.
  - **PY2 funding.** In PY2, Part B/D flows go to the HTF but MA continues, and the text does not say who pays MA capitation. The HTF, presumably, but that is not stated.
  - **Traditional Medicare.** The date traditional Medicare beneficiaries move to the HTF is never explicitly stated.
  - **Cross-reference.** §5(k) is the QIP and has nothing about "primary care teams."
- **Fix:** Align the dates to calendar years. Have the HTF pay MA capitation in PY2 as successor to the trust funds. State the traditional Medicare transition date. Correct the cross-reference or delete the clause.

### B1-68 — Medigap alignment is premature and makes little sense
- **Cite:** §7(g)(7) L306; §4(b)(6) L106.
- **Severity:** Major. **Type:** contradiction / gap.
- **Text:** Medigap policies "issued or renewed **after the effective date of this Act** shall comply with … Section 4(b)(6)."
- **Why it matters:** The effective date is 180 days after enactment, but SSPs are due 12 months after (L106), so issuers cannot comply with standards that don't exist yet. Medigap's purpose is filling Medicare cost-sharing gaps. Once the HTF replaces Medicare cost-sharing with §4(d) co-pays, Medigap's core benefit disappears. Making Medigap carry dental, vision, and hearing minimums turns it into a different product mid-stream, while the underlying Medicare benefit still exists in PY1. The federal standardized Medigap plans under SSA §1882 [verify] are not amended.
- **Fix:** Freeze Medigap as-is until each beneficiary's HTF coverage date. Then convert policies to SSP or terminate them, with premium refunds and guaranteed issue into an SSP. Amend §1882.

### B1-69 — Deadlines that run before the Act takes effect
- **Cite:** §7(g)(6), (8) L304, L308; §12 L370.
- **Severity:** Minor. **Type:** ambiguity.
- **Text:** "Within **180 days of enactment**, HHS shall publish…" while the "Act takes effect 180 days after enactment."
- **Why it matters:** The duty falls due on the very day the Act takes effect, so it is arguable that no duty exists beforehand, and there is no pre-effective authority to spend on preparation.
- **Fix:** Make §§6–7 administrative and implementation duties effective on enactment (B1-02).

### B1-70 — Continuity of care with non-participating providers
- **Cite:** §7(d)(1) L276; §6(b) L233.
- **Severity:** Minor. **Type:** gap.
- **Text:** "continue with their current providers for 12 months, **regardless of HTF participation status, at HTF rates**."
- **Why it matters:** It is unclear whether a non-participating provider is required to accept HTF rates, and whether the balance-billing ban applies to it. The 12-month clock start is unclear for non-MA cohorts.
- **Fix:** "A non-participating provider furnishing continuity care shall accept HTF payment plus co-pay as payment in full." Start the 12 months on each beneficiary's HTF coverage date.

### B1-71 — The startup "appropriation" is only an authorization; repayment depends on surpluses that may never exist
- **Cite:** §7(f)(2) L287.
- **Severity:** Major. **Type:** gap.
- **Text:** "There is hereby **authorized to be appropriated** … not to exceed $50,000,000,000 … repaid … from HTF operating surpluses by the end of Plan Year 4, with interest at the 10-year Treasury rate."
- **Why it matters:** An authorization provides no money. A separate appropriations act is needed, which puts all of Year 1 at the mercy of the annual appropriations process. If there are no surpluses by PY4, the repayment obligation is undefined: does it override the §5(g)(4) reserve floor? The interest rate date is undefined.
- **Fix:** "There is appropriated…" (direct appropriation). Make repayment subordinate to the reserve floor, and fix the rate date (for example, the rate on the date of each transfer).

---

## H. Enforcement, severability, preemption — §§8–10

### B1-72 — Fraud penalties: mens rea, prosecuting authority, overlap with existing fraud statutes, mandatory minimums, disproportion
- **Cite:** §8(a)(1)–(3) L317–319; §8(c) L326.
- **Severity:** Major. **Type:** gap / perverse-incentive.
- **Text:** "Fines up to $2.5M and **≥180 days imprisonment** for the first occurrence"; "Patient Fraud. Fines up to **$250k** (first)…"; "negligent violations may incur civil penalties up to **$500k** per incident."
- **Why it matters:**
  - **Prosecuting authority.** None is named (DOJ? OIG cannot imprison).
  - **Coordination.** There is none with the False Claims Act (31 U.S.C. §3729 et seq.), the Anti-Kickback Statute (42 U.S.C. §1320a-7b), the Stark law (42 U.S.C. §1395nn), the CMP law (42 U.S.C. §1320a-7a), or exclusion (§1320a-7). Whether the HTF is a "Federal health care program" under §1320a-7b(f) needs to be explicit [verify].
  - **Mandatory minimums** for a first offense of any size (a $50 overbilling) are disproportionate.
  - **Patient fines.** A $250k fine for a first patient offense (for example, misstating residency) is likely to draw Excessive Fines challenges. **[legal flag]**
  - **Negligence penalty.** Up to $500k per "incident" of mere negligence would push providers toward defensive under-coding, and "incident" is undefined.
  - **Limitations period.** The 5-year statute of limitations is shorter than the FCA's (up to 10 years) [verify].
- **Fix:** Designate the HTF as a Federal health care program for all existing fraud and abuse statutes and rely on those. Add only targeted new offenses, with tiered penalties scaled to loss amount. Drop the mandatory minimums and cap negligent penalties.

### B1-73 — Unpaid co-pays: "IRS collects", but providers collect and the bill doesn't say who bears the loss
- **Cite:** §8(a)(4) L320; §4(d)(6) L119.
- **Severity:** Minor. **Type:** gap.
- **Text:** "non‑fraudulent missed co‑pays … may be collected by the IRS through normal processes."
- **Why it matters:** Co-pays are owed to providers. The IRS has no authority to collect private receivables. The bill does not say whether the HTF pays the provider the co-pay and then recovers it, or whether the provider absorbs it.
- **Fix:** Either the HTF pays providers net of co-pays and providers keep collection risk, or the HTF assumes uncollected co-pays as a federal debt collectible by offset. Pick one.

### B1-74 — Severability: defaulting to $0 co-pays has unscored effects and the financing core isn't treated
- **Cite:** §9 L331.
- **Severity:** Minor. **Type:** gap.
- **Text:** "Co‑pay provisions are severable; if invalidated, default to $0 co‑pays for all until Congress acts."
- **Why it matters:** The $0 default raises utilization and lowers revenue, with no trigger linkage. There is no treatment of the scenario where a court strikes down a financing pillar (for example, the Medicaid MOE under *NFIB*) but coverage obligations survive, which leaves an unfunded entitlement.
- **Fix:** Default to the mid-tier schedule, or to the schedule as re-tiered, instead. Add a fallback: if a financing pillar is invalidated, the §5(g)(2) adjusters apply without the 0.5-point limit, or coverage phases are suspended.

### B1-75 — Preemption is broad enough to reach state licensure, scope of practice, and malpractice law
- **Cite:** §10(a) L338; §5(l)(5) L218; §5(e)(4) L178.
- **Severity:** Major. **Type:** ambiguity.
- **Text:** "preempts state laws that conflict with HTF operations …, including state insurance mandates, **provider regulations**, or benefit standards that duplicate or **hinder** federal uniformity."
- **Why it matters:** "Provider regulations that hinder federal uniformity" could preempt state licensure, scope of practice, CON, facility licensing, corporate-practice rules, and tort law, which is far beyond what is likely intended. It sits uneasily with §5(l)(5) (states may exceed access standards) and §5(e)(4) (states may operate capital review). The reproductive-health preemption is flagged for the legal reviewer. "State HSA rules" barely exist (states only decide whether to conform for tax purposes), so that clause is surplus.
- **Fix:** Use conflict-only preemption: "a State law is preempted only to the extent it (A) requires coverage of Essential Services by a non-HTF payer, (B) prohibits or conditions HTF payment, or (C) actually conflicts with this Act." Add an express savings clause for licensure, scope of practice, and tort law.

### B1-76 — "HTF primary payer" plus subrogation inverts the Medicare Secondary Payer rules and shifts costs from WC and auto insurers
- **Cite:** §10(b) L341; §10(d) L350.
- **Severity:** Minor. **Type:** ambiguity.
- **Text:** "The HTF is the **primary payer** for medical expenses related to injuries … covered by … WC, auto/PIP, liability…" with "subrogation and reimbursement rights"; "WC carriers shall reimburse the HTF."
- **Why it matters:** This is "pay and chase", which is reasonable for access but transfers recovery cost and risk to the HTF. Recovery rates under the Medicare Secondary Payer program are imperfect [verify]. "Reasonable value" is undefined (the HTF rate? the billed charge?). The interaction with state collateral-source rules is not addressed.
- **Fix:** Define recovery at the HTF payment amount. Require insurer reporting (as Section 111 MSP reporting does [verify]). Retitle it "first payer."

### B1-77 — Federal program sunsets: timing mismatches, and ACA mandates/subsidies left in place
- **Cite:** §10(c)(1)–(3) L344–346; §7(a)(4) L256.
- **Severity:** Major. **Type:** contradiction / gap.
- **Text:** "FEHB … by the start of Year 3"; "Exchanges … sunset for plan years beginning Year 3"; private insurance phase-out "Years 2–5."
- **Why it matters:** Exchange enrollees and FEHB enrollees move in Year 3 while the rest of the private market moves on an undefined schedule within Years 2–5. During Years 1–2, the exchange subsidies (§36B), employer mandate (§4980H), and individual responsibility provisions are untouched, so employers face both the §4980H penalty and the AMERICA contributions. Medicare-eligible FEHB annuitants are not addressed.
- **Fix:** One cohort table (B1-04) with the matching conforming amendments to IRC §§36B and 4980H and to FEHB (5 U.S.C. ch. 89).

### B1-78 — ERISA provisions are duplicated and the "sunset of preemption" has unclear effect
- **Cite:** §10(e)(1)–(3) L353–355; §21(a) L452–455 (out of scope; duplication noted).
- **Severity:** Minor. **Type:** contradiction.
- **Text:** "such preemption is **sunset** with respect to Essential Services."
- **Why it matters:** §10(e) and §21(a) say nearly the same thing in slightly different words, which invites disputes over which controls. If ERISA plans may not offer Essential Services at all, then "unpreempting" state regulation of those services has no object, except during the transition, when it could unintentionally expose self-funded plans to 50 state insurance codes. ERISA §514 is codified at 29 U.S.C. §1144.
- **Fix:** Consolidate the text into one section that amends 29 U.S.C. §1144 directly, and state the effective date per cohort.

### B1-79 — The constitutional basis cites only the Commerce Clause, and a constitutional amendment cannot be proposed in a bill
- **Cite:** §11(a)–(b) L362–365; §2(a)(10) L30.
- **Severity:** Major (legal flag). **Type:** gap.
- **Text:** "enacted under the Commerce Clause"; "Proposed Constitutional Amendment. 'The funds … shall be inviolate…'"
- **Why it matters:**
  - **Missing clauses.** The financing provisions rest on the Taxing and Spending Clauses (cf. *NFIB v. Sebelius*), and the Medicaid MOE rests on the Spending Clause.
  - **Amendment text.** A constitutional amendment must be proposed by a joint resolution passed by two-thirds of both houses under Article V. Text in a bill has no legal effect, and its "ratification by three-fourths of the states" clause for individual diversions is not a mechanism Article V provides.
  - **Prior caselaw.** "Mechanisms such as MAC and injunctions are administrative procedures … not delegations" is a label courts will not defer to.

  **[legal reviewer to analyze]**
- **Fix:** Cite Art. I §8 cl. 1 (Taxing and Spending) and cl. 3 (Commerce). Move the amendment to a separate joint resolution, or to a sense-of-Congress clause.

### B1-80 — Federal programs and populations outside §5(b)'s exclusivity rule
- **Cite:** §5(b) L158; §4(b)(4) L104.
- **Severity:** Minor. **Type:** gap.
- **Text:** "No other federal agency may pay for Essential Services outside the HTF, except as authorized for VA, TRICARE, and IHS."
- **Why it matters:** Read literally, this bars Essential Services paid by other federal programs: the Bureau of Prisons and ICE detention medical care, FECA (federal workers' comp), Ryan White, FQHC §330 grants, CDC programs, NIH clinical-trial care, the Peace Corps, and the State Department. It also does not say whether incarcerated people are HTF-eligible (Medicaid's inmate exclusion). Separately, VA, TRICARE, and IHS beneficiaries are also citizens eligible for HTF coverage. "May opt to integrate" doesn't say whether that means dual eligibility or which payer is primary (TRICARE for Life currently wraps Medicare).
- **Fix:** Add a list of exceptions. State the incarcerated-population policy. Add a coordination-of-benefits rule for VA, TRICARE, and IHS.

### B1-81 — Tax treatment of contributions and supplemental benefits is unaddressed
- **Cite:** §5(a) L130–155; §4(b) L100–108.
- **Severity:** Major. **Type:** gap.
- **Text:** Silent.
- **Why it matters:** The bill does not say:
  - whether employer AMERICA contributions, the MOE, and ADHC are deductible (§162);
  - whether the employee contribution is deductible ("deductible employer‑equivalent portion" appears for SECA only, L143);
  - whether employer-paid supplemental premiums stay excludable under §106 and §125.

  Retaining the §106 exclusion for supplemental benefits keeps a large tax expenditure and an incentive to load compensation into supplemental plans.
- **Fix:** Address all three explicitly in the revenue title (B1-12).

### B1-82 — Top marginal tax wedge on wages (quantified)
- **Cite:** §5(a)(1) L133–140; §5(a)(3)(A) L148.
- **Severity:** Minor. **Type:** perverse-incentive (informational).
- **Text:** Employer 24% over $1M; employee up to 9.5%; no cap.
- **Why it matters:** On wages over $1M, AMERICA contributions alone are 33.5 points (24 + 9.5), plus 3.8 if HI is retained (B1-11), plus the 37% federal income tax and state tax. The statutory combined marginal wedge exceeds 70% before state tax (the computation varies with whether the employer share is included in the base; directionally correct). That strongly drives the pass-through conversion in B1-17, deferred compensation, and equity compensation structured to avoid "wages." It is a policy choice, but it should be made knowingly and scored with behavioral response.
- **Fix:** No drafting fix needed. Have the financial model score it with an elasticity of taxable income, and consider lowering the top employer brackets.

### B1-83 — Malpractice and liability are not addressed
- **Cite:** §§4–6 (silent).
- **Severity:** Minor. **Type:** gap.
- **Text:** None.
- **Why it matters:** It is a policy choice not to federalize tort law, but several questions follow from that silence. Is the HTF (as payer) or the MAC (as coverage-setter) liable for coverage decisions? Do FTCA protections extend to HTF-funded FQHC or telehealth? Does §10(a) preempt state tort reform? (See B1-75.)
- **Fix:** Add an express statement that tort law remains state law and that the HTF and MAC have immunity for coverage determinations, subject to APA review.

---

## I. Findings, definitions, and drafting — §§1–3

### B1-84 — Finding (1) is garbled and unsupported
- **Cite:** §2(a)(1) L21.
- **Severity:** Minor. **Type:** unsupported-claim.
- **Text:** "administrative overhead and insurer profits exceeding $30 billion annually in denied care and net income for major insurers as of 2024."
- **Why it matters:** The sentence merges three different measures (administrative overhead, denied claims, and insurer net income) into one $30B figure with no source. Commonly cited US administrative cost estimates are far larger [verify], so $30B understates the bill's own case. The garbled number will be used against it. The $30B also coincidentally matches the §7(a)(6)(A) PY1 admin-savings target, which suggests the target may have been backed into from this number.
- **Fix:** Rewrite it as separate, sourced findings (for example, CMS NHE "net cost of health insurance" [verify]; insurer net income from SEC filings), or delete it.

### B1-85 — Finding (3): many peer nations are not single-payer
- **Cite:** §2(a)(3) L23.
- **Severity:** Minor. **Type:** unsupported-claim.
- **Text:** "Single‑payer systems in peer nations demonstrate…"
- **Why it matters:** Germany, the Netherlands, Switzerland, and Japan achieve universal coverage through multi-payer, regulated-insurance systems. Canada and Taiwan are the clearest single-payer examples. The UK is a national health service, not single-payer insurance. The finding overstates the evidence for single-payer as such. Ironically, the bill's own hybrid design is closer to the multi-payer models.
- **Fix:** "Universal coverage systems in peer nations, both single-payer and regulated multi-payer, demonstrate…"

### B1-86 — Findings (8), (9), (10) and Purpose (3): unsupported or legal conclusions, and one stated effect that won't follow
- **Cite:** §2(a)(8)–(10) L28–30; §2(b)(3) L36.
- **Severity:** Minor. **Type:** unsupported-claim.
- **Text:** "…particularly for rural communities"; "a unified national approach enhances interstate commerce"; "Healthcare is an instrument of interstate commerce, requiring national uniformity"; "Align financing with scope by **redirecting existing federal and employer health dollars**."
- **Why it matters:**
  - **Finding (8)** asserts a rural benefit with no evidence.
  - **Finding (10)** states a legal conclusion that courts decide for themselves. Commerce findings help at the margin but are not dispositive (*United States v. Morrison*, 529 U.S. 598 (2000)). **[legal flag]**
  - **Purpose (3)** says "redirecting", but the text creates new taxes (employer 9.33–24%, employee 5–9.5%, MOE 7.5%, non-wage 1%) whose total almost certainly exceeds the redirected dollars. That is a material mismatch between the stated policy and the text.
- **Fix:** Add citations or soften the findings. Reword Purpose (3) to "replace existing premium and federal health spending with dedicated contributions."

### B1-87 — Definitional defects
- **Cite:** §3(2), (7), (8), (10), (11), (36) L46, L51–52, L54–55, L80.
- **Severity:** Minor. **Type:** ambiguity.
- **Text / issue:**
  - **§3(8):** "Designated **zip codes** under USDA **RUCC 4‑9**." RUCC codes are assigned to counties, not ZIP codes. RUCA codes are the tract- and ZIP-level system.
  - **§3(10):** The Core CPI series is unspecified (CPI-U vs. CPI-W; seasonally adjusted or not; U.S. city average), as is the measurement period (calendar-year average? Sep-to-Sep?). The BLS series for core CPI-U, NSA, is CUUR0000SA0L1E [verify].
  - **§3(7):** "AGI" for a "household" is undefined (see B1-26, B1-28).
  - **§3(11):** "or" vs. §5's "greater of" (see B1-05).
  - **§3(36):** "SSA" collides with "Social Security Act" and "Social Security Administration." "MAC" collides with Medicare Administrative Contractor (B1-59).
  - **§3(2):** It embeds substantive preemption (B1-42).
- **Why it matters:** Each is a dispute point or an unworkable reference.
- **Fix:** Correct as noted. Rename SSA to "SSAr" or "Shared-Savings Program."

### B1-88 — Cross-reference and numbering errors within §§1–12 (for the global audit)
- **Cite:** §3(24) L68; §3(29) L73; §3(38) L82; §3(40) L84; §5 L195–200; §7(c) L273; §7(g)(2)(C) L293.
- **Severity:** Minor. **Type:** contradiction.
- **Text / issue:**
  - CHEF is "Section 13(e)"; it is actually §14(e).
  - NHP is "Section 5(j)(2)"; it is actually §5(i)(2).
  - PCAB is "Section 18(d)"; it is actually §19(d).
  - OMB standards are cited in "Section 5(j)"; the actual location is §5(i)(2).
  - §5 jumps from (i) to (k), with no (j).
  - §7(c) cites CBO/JEC reporting "under Section 16(a)"; it is actually §17(a).
  - §7(g)(2)(C) cites "Section 5(k)" for a primary care team; §5(k) is the QIP.
  - "§7(a)(6)" sits under its own heading outside §7(a)'s list.
- **Why it matters:** Wrong cross-references in a statute create real ambiguity, because courts may read the cited section.
- **Fix:** The global cross-reference reviewer should renumber. Simplest: re-letter §5(k)/(l) to (j)/(k) and update all references, or insert a "(j) [Reserved]".

### B1-89 — Stakeholder impact language (§7(b)) has no operative effect
- **Cite:** §7(b) L267–270.
- **Severity:** Minor. **Type:** ambiguity.
- **Text:** "Providers gain stable cash flow…"; "Insurers pivot to supplemental markets…"
- **Why it matters:** This is predictive language in operative text. It creates no rights but could be cited as statutory intent ("stable cash flow") against global-budget cuts.
- **Fix:** Move it to the findings or delete it.

---

## Severity counts

| Severity | Count |
|---|---|
| Blocker | 13 |
| Major | 45 |
| Minor | 31 |
| **Total** | **89** |

Blockers: B1-01, B1-02, B1-03, B1-04, B1-06, B1-07, B1-09, B1-12, B1-13, B1-14, B1-16, B1-34, B1-62.
