# AMERICA Act of 2026 (Bill_Text.md, v3): Mechanical Audit + Substantive Review of §§13–21

Reviewer scope: Part 1, a mechanical audit of the whole bill (lines 1–465). Part 2, a substantive review of §§13–21 against the financial model in `Financial Modeling/` (the BOTE waterfall, the microsim, Financials.md, the 2026–2033 projection, and the Staff Budget Scoring CSV).
Line numbers refer to `Bill_Text.md` as it stands at commit 52b2b49.
Legal citations are limited to ones the reviewer is confident of. Each is marked "verify" where a drafter should confirm it before relying on it.

**Counts:** 5 Blockers, 24 Majors, 24 Minors (53 findings; B2-32 is a tracking duplicate of B2-23). **Cross-references:** 49 internal + 5 external checked. 5 are broken (the target does not exist or is the wrong section). 5 resolve but are misdirected (the target exists but does not say what the reference claims). 3 are implicit and uncited.

---

## PART 1A — Cross-Reference Table

Status key: **OK** means it resolves and matches. **BROKEN** means the wrong or a nonexistent target. **MISDIRECTED** means the target exists but does not support the claim. **IMPLICIT** means an uncited reference that should be cited.

| # | Reference text | Line | Claims to point to | Actually points to | Status |
|---|---|---|---|---|---|
| 1 | "visitors are billed under Section 4(c)" | 49 | Visitor billing | §4(c) Non-Resident Billing | OK |
| 2 | "Section 223 of the Internal Revenue Code" | 53 | HSA statute | IRC §223 (HSAs) | OK (external) |
| 3 | "as provided in Section 5" (Employer MOE) | 55 | Employer MOE | §5(a)(5)(A) | OK (imprecise; cite §5(a)(5)(A)) |
| 4 | "as provided in Section 5" (Medicaid MOE) | 56 | Medicaid MOE | §5(a)(4) | OK (imprecise; cite §5(a)(4)) |
| 5 | "established in Section 13(e)" (CHEF) | 68 | CHEF | §13 has only (a)–(d), on workforce. CHEF is **§14(e)** (L392) | **BROKEN** |
| 6 | "established in Section 5(k)" (QIP) | 69 | QIP | §5(k) QIP (L200) | OK |
| 7 | "described in Section 5(j)(2)" (NHP) | 73 | NHP | **§5(j) does not exist.** NHP is **§5(i)(2)** (L197) | **BROKEN** |
| 8 | "set under Section 5(l)" (Access Standard) | 79 | Access standards | §5(l) (L209) | OK |
| 9 | "targets under Section 5(k)(7)" (SSA) | 80 | Shared savings | §5(k)(7) (L207) | OK |
| 10 | "established by Section 7(e)" (TOO) | 81 | TOO | §7(e) (L281) | OK |
| 11 | "established by Section 18(d)" (PCAB) | 82 | PCAB | §18 has only (a)–(c), on international coordination. PCAB is **§19(d)** (L436) | **BROKEN** |
| 12 | "published by HHS under Section 4(b)(6)" (SSP) | 83 | SSP templates | §4(b)(6) (L106) | OK |
| 13 | "classifications cited in Section 5(j)" (OMB) | 84 | OMB race/ethnicity stratification | **§5(j) does not exist.** It is **§5(i)(2)** (L197) | **BROKEN** |
| 14 | "defined in Section 5(a)(5)" (ADHC) | 91 | ADHC | §5(a)(5)(B) (L155) | OK (cite (B)) |
| 15 | "Visitors are billed under Section 4(c)" | 98 | Visitor billing | §4(c) | OK |
| 16 | "subject to penalties under Section 8" (ADHC misclassification) | 155 | Penalties for ADHC evasion/misclassification | §8(a)(1) defines fraud as deception "in claims, service provision, or co‑pay collection". It does not cover employer contribution evasion or worker misclassification, so no penalty in §8 attaches | **MISDIRECTED** |
| 17 | "HTF reserve threshold in Section 5(g)(3)" | 170 | Reserve threshold | §5(g)(3): reserves > 2 months for 2 consecutive years | OK, but see B2-44 (double "two consecutive years") |
| 18 | "capital approvals under Section 5(e)" | 226 | CBB approvals | §5(e)(2) | OK |
| 19 | "compliance with Sections 5 and 8" | 226 | Financing/payment rules; enforcement | §5, §8 | OK |
| 20 | "reasonable terms under Section 5(h)" | 241 | Drug negotiation | §5(h)(2) | OK |
| 21 | "phased growth cap in Section 5(d)(1)" | 254 | Hospital growth cap | §5(d)(1)(A)–(D) | OK |
| 22 | "accelerate step‑down of the growth cap under Section 5(d)(1)(D)" | 265 | The step-down schedule | (D) is only the final, PY11+ tier. Acceleration of the schedule is governed by §5(d)(1) flush text (L170), which has different conditions | **MISDIRECTED** |
| 23 | "CBO and JEC reporting under Section 16(a)" | 273 | CBO/JEC annual report | §16(a) is state regional offices. CBO/JEC is **§17(a)** (L417) | **BROKEN** |
| 24 | "consistent with the consolidation in Section 5(a)(3)(A)" | 286 | HI consolidation | §5(a)(3)(A) | OK |
| 25 | "meeting Section 4(b) standards" | 293 | Supplemental standards | §4(b)(6)–(7) | OK |
| 26 | "primary care team consistent with Section 5(k)" | 293 | Primary-care assignment | §5(k) is QIP and says nothing about primary care team assignment. The closest is §5(d)(3) (capitation) | **MISDIRECTED** |
| 27 | "consistent with Section 4(b)" | 295 | Supplemental market | §4(b) | OK |
| 28 | "SSP standards published under Section 4(b)(6)" | 295 | SSP | §4(b)(6) | OK |
| 29 | "may continue under Section 4(b)" (C‑SNP) | 299 | Supplemental | §4(b) | OK |
| 30 | "LTSS framework under Section 20" (I‑SNP transition) | 300 | A transition framework for I‑SNPs | §20 has scope, eligibility, care management, guardrails and quality, but no transition or institutional-plan provisions | **MISDIRECTED** (no operative content; see B2-12) |
| 31 | "supplemental plan offerings under Section 4(b)" | 304 | Supplemental | §4(b) | OK |
| 32 | "standards of Section 4(b) … Section 4(b)(6)" (Medigap) | 306 | Supplemental minima | §4(b)(6) | OK as a reference, but substantively conflicting (B2-04) |
| 33 | "active treatment as described in Section 7(d)(1)" | 310 | Continuity | §7(d)(1) | OK |
| 34 | "referenced in Section 3(2)" | 338 | Reproductive services in the Essential Services definition | §3 para 2 | OK (styling: §3 uses numbered paragraphs, so "Section 3(2)" is fine) |
| 35 | "consistent with Section 4(b)" (FEHB) | 344 | Supplemental | §4(b) | OK |
| 36 | "consistent with Section 4(b)" (MA) | 347 | Supplemental | §4(b) | OK |
| 37 | "governed by Section 7(g)" | 347 | MA transition | §7(g) | OK, but §7(g)(4)(B) conflicts with §10(c)(4) (B2-21) |
| 38 | "as defined in Section 4(b)" (ERISA) | 353 | Supplemental benefits | §4(b) | OK |
| 39 | "Commerce Clause (Article I, Section 8)" | 362 | Constitution | Art. I, §8, cl. 3 | OK (external) |
| 40 | "milestones per Section 7" | 370 | Transition | §7 | OK |
| 41 | "reserve threshold in Section 5(g)(3)" (CHEF) | 394 | 2-month reserves | §5(g)(3) | OK |
| 42 | "7% admin cap in Section 5(f)" | 397 | Admin cap | §5(f) | OK |
| 43 | "Integration with Section 5 … Section 5's triggers" | 420 | §5 | §5 | OK |
| 44 | "certifications in Section 7(a)(5)" | 421 | Phase-gate certifications | §7(a)(5) | OK |
| 45 | "temporary adjustments under Section 5(g)(2)" | 421 | Adjusters | §5(g)(2) adjusters are **automatic**, triggered by a projected deficit > 3%. §17(e) makes them something HHS "shall propose" when a certification fails. The trigger and the procedure differ | **MISDIRECTED** (see B2-15) |
| 46 | "liaisons to the MAC under Section 6(e)(3)" | 436 | PCAB liaisons | §6(e)(3) | OK |
| 47 | "National Health Budget under Section 5(e)" | 445 | NHB | §5(e)(1) | OK |
| 48 | "paragraph (2)" (High-/Very-High-Income) | 116–117 | Mid-income schedule | §4(d)(2) | OK |
| 49 | "automatic adjusters in paragraph (2)" | 188 | §5(g)(2) | §5(g)(2) | OK |
| E1 | 5 U.S.C. § 551 et seq. | 64 | APA | APA | OK (external) |
| E2 | Bayh‑Dole march‑in; 28 U.S.C. § 1498 | 241 | Compulsory use | 35 U.S.C. §203 (march-in, not cited); 28 U.S.C. §1498 (government use of patents) | OK. Recommend citing 35 U.S.C. §203 |
| E3 | 42 U.S.C. § 1395w‑27 | 291 | MA contracts | SSA §1857 (MA contracts) | OK (verify) |
| E4 | ERISA §514 | 454 | Preemption | 29 U.S.C. §1144 | OK. Recommend adding the U.S.C. cite |
| E5 | IRC §223 | 53 | HSAs | 26 U.S.C. §223 | OK |
| I1 | "HHS Ombuds Office" | 121 | An ombuds | No such office is established. The TOO (§7(e)) is transition-only | **IMPLICIT / undefined** |
| I2 | "HIPAA expansions" | 198, 279, 389 | §5(i)(3) | §5(i)(3) | IMPLICIT. Cite §5(i)(3) |
| I3 | "Portal data" | 389 | NHP | §5(i)(2) | IMPLICIT. Use the defined term "NHP" |

**Broken (5):** rows 5, 7, 11, 13, 23. **Misdirected (5):** rows 16, 22, 26, 30, 45. **Implicit/undefined (3):** I1–I3.

**Root cause of rows 7 and 13:** §5 jumps from (i) (L195) to (k) (L200), so there is no (j). The §3 definitions were evidently written when Fraud/NHP was (j). The cheapest fix is to insert "(j) [Reserved]." and change §3 ¶29 and ¶40 to "Section 5(i)(2)". Relettering (k)→(j) and (l)→(k) would cascade into §3 ¶¶25, 35, 36 and §7(g)(2).

---

## PART 1B — Numbering / Lettering / Structure

| Location | Issue |
|---|---|
| §5, L195→L200 | (i) is followed by (k); (j) is missing. This causes two broken references (rows 7, 13). |
| §7, L259 | "(a)(6) Reform Savings Milestones" is a separate H4 heading after §7(a)'s list ends at ¶5. It is structurally a sibling of (a)–(g), not ¶6 of (a). Make it ¶6 inside (a), or reletter it as its own subsection. |
| §§13–19 | Subsections are inline bold "(a)…" paragraphs. §§4–12 and 21 use H4 headings. This is cosmetic, but it makes anchors and citations uneven. |
| §20 | There are no subsection letters, only ¶¶1–5. Every other section uses (a), (b), and so on. External references would have to read "Section 20(4)", which is inconsistent with "Section 21(b)(2)". |
| §5(d)(1) | Subparagraphs (A)–(D) are followed by unlettered flush text (L170) that contains three separate operative rules: the waiver, the biennial Pathway report, and early acceleration. Give each one a number. |
| §10(e) vs §21(a) | These are duplicate ERISA provisions in two sections, with different wording. See 1E and B2-22. |
| §10(c)(4) vs §7(g)(1) | The MA sunset is stated twice. See 1E and B2-21. |
| §3 | 47 numbered definitions. CBB (§5(e)(2)), FQHC (§14(e)(3)), and Covered Workforce Displacement Event (§5(a)(5)(B)) are defined inline instead of in §3. That is acceptable, but inconsistent. |

---

## PART 1C — Defined Terms

**Defined in §3 but unused, or used only in a non-matching form:**

| Term | Def line | Use elsewhere | Note |
|---|---|---|---|
| Rural Area | 52 | 0 uses | "rural" is used 8 times in lowercase. §5(e)(2) and §5(i)(2) reference RUCC directly. Either use the term or delete it. |
| Access Standard | 79 | Only the §5(l) heading ("Access Standards") | Never used operatively. |
| Qualified Provider | 48 | Only lowercase "qualified provider(s)" at L45, 236, 237, 270, 444 | Capitalize it consistently or the defined meaning is arguably not invoked. |
| FPL | 57 | L139 only | The definition says "contribution floors", but only the 105% FPL employee threshold uses it. That is fine, but "floors" is inaccurate: it is a 0% threshold. |
| HMCB, OMB, HPSA, PROMs, SSA, USPSTF, ACOG | — | 1 use each | Acceptable. Listed for completeness. |

**Used but not defined (capitalized, technical, or operative):**

| Term | Lines | Problem |
|---|---|---|
| **Plan Year** / "Year N" | 33 occurrences: 166–170, 188, 201, 253–265, 287–302, 344–347, 394 | It is never defined. The bill also uses "Year 1", "Plan Year 1", "start of Year 3", "FY 2027" (§12), and "within 12 months" (of enactment?). Calendar year vs fiscal year vs MA contract year is unresolved. See B2-06. |
| **HTF outlay cap(s)** | 108, 394, 459 | No aggregate outlay cap exists anywhere in the bill. See B2-01. |
| **DHV** | 255 | Undefined acronym, presumably dental/hearing/vision. |
| **HHS Ombuds Office** | 121 | It is not established. Is it the TOO? |
| **Covered Workforce Displacement Event** | 155 | Defined inline. "Caused in material part" has no evidentiary standard. |
| **Secretary** | 12 uses | Never defined as the Secretary of HHS. L286 uses "Secretary of the Treasury". |
| **ITIN filers** | 320 | Undefined. It also implies that non-Lawful-Resident ITIN filers receive covered care, which conflicts with §3(6)/§4(c) Visitor billing. |
| **ADLs / IADLs** | 47, 443 | Undefined acronyms. |
| **National Healthcare Corps** | 378 | Named, but never established (see B2-13). |
| **major phase** | 257 | §7(a)(5) applies to "each major phase in paragraphs (2)–(4)". Paragraph (4) overlaps (2)–(3), so the number of gates is unclear. |
| **region** | 437 | §19(e) "per region". The regions come from §16(a) regional offices, which are never enumerated. |
| **preventive services / Preventive care** | 120, 388 | Not tied to USPSTF A/B in §14(a). §3(2) cites USPSTF only for implementation. |
| **federally declared emergencies** / **declared emergencies** | 170, 391 | Two formulations. Which declaration authority applies is unstated. |
| **Medicare‑certified** | 226 | Undefined after Medicare's consolidation into the HTF. |
| **"State"** (§18(a)) | 426 | "State and HHS shall negotiate". Probably means the Department of State, but it reads as the 50 states. |
| **Supplemental Affordability Credits**, **Pathway to Long‑Run Discipline Report**, **Reform Savings Progress Report**, **Corrective Action Plan** | 108, 170, 265, 216 | Defined inline. Acceptable. |

---

## PART 1D — Numeric Constants Appearing More Than Once

| Constant | Locations | Agree? | Note |
|---|---|---|---|
| Admin cap 7% | §5(f) L182 "shall not exceed"; §14(e)(5) L397; §17(b) L418 "If administration exceeds 7% … corrective plan" | Value agrees. **Mechanism conflicts:** §5(f) is a hard ceiling, while §17(b) contemplates exceeding it with only a plan as the consequence. | B2-37 |
| Admin as modeled | BOTE "Admin operations (~6%) +$286B" | Within the cap. $286B is 5.2% of $5,464B and 5.7% of $5,015B. "~6%" is loose. | B2-18 |
| Surge 2% | §14(d) "2% of annual HTF **revenues**" | It is the only carve-out keyed to revenues. BOTE models it as "+$95B" outlay, but 2% × $5,451B inflows = $109B. $95B does not match either base. | B2-17 |
| Innovation 1% | §15(a) "1% of HTF **expenditures**" | BOTE has $48B. 1% × $5,464B = $54.6B. The base is circular because the expenditures include the 1% itself. | B2-18 |
| CHEF 2/3/4% | §14(e)(2) "of HTF outlays" | Not modeled at all. | B2-03 |
| 0.2% caps | §4(b)(8) HMCB credits "0.2% of annual HTF outlays, **indexed to Core CPI**"; §21(b)(2) Worker Fund "up to 0.2% of HTF outlays" | Values agree. Only §4(b)(8) indexes the percentage, which double-indexes it. Neither is modeled. | B2-19, B2-03 |
| QIP withhold/bonus 1.5% / 1.5% | §5(k)(2) | Single location. Budget-neutral per §5(k)(6). | B2-46 |
| Access at-risk 1% | §5(l)(3)(B) | Single location. It stacks on the QIP withhold, for a combined 2.5% at risk. | — |
| Adjusters 0.5 pp | §5(g)(2) up; §5(g)(3) down; §17(e) "≤0.5 percentage points" | Values agree. Trigger and procedure differ between §5(g)(2) (automatic, deficit > 3%) and §17(e) (HHS "shall propose", certification failure). | B2-15 |
| Deficit trigger 3% of outlays | §5(g)(2) | Single location. | — |
| Reserve "two months" | §5(g)(3) (rate cut, 2 consecutive years); §5(d)(1) L170 (acceleration "met for two consecutive years"); §14(e)(2) (CHEF step-ups, revert below 2 months) | Value agrees. §5(d)(1)'s "met for two consecutive years" applied to a test that already requires two consecutive years reads as four years. | B2-44 |
| Reserve "one month" | §5(g)(4) floor (PY1–5); §7(f)(3) weekly reporting | Agrees. **The central model breaches it in PY1.** | B2-02 |
| Reserve reporting cadence | §5(g)(1) quarterly; §5(g)(4) monthly PY1–3, weekly below floor; §7(f)(3) monthly PY1–3 then quarterly, weekly below floor in PY1–5; §14(e)(2) quarterly | Four overlapping mandates. They are compatible, but redundant. | B2-38 |
| Growth cap +2.5/+1.5/+1.0/+0.5 pp | §5(d)(1)(A)–(D); BOTE notes; projection md; Staff Scoring | Values agree. **Scope disagrees:** the bill caps *hospital global budgets*, while the model applies the cap to *total HTF outlays*. Financials.md still says "Core CPI + 0.5pp" (stale). | B2-01, B2-27 |
| Employer MOE 7.5% | §5(a)(5)(A) "greater of 7.5% of payroll"; §7(a)(2)–(3) 5.0% (Y2), 6.25% (Y3), 7.5% (Y4); BOTE 5.0% in "Year 1" 2026; Financials.md "≥7.5%" (stale) | **Conflict** between §5 and §7, and between the bill's Year 2 start and the model's Year 1 inclusion. | B2-07 |
| Co-pay tiers | §4(d)(1)–(4); microsim tiers ≤75k / 75–200k / 200–500k / >500k | The microsim ignores the $150k household threshold and treats all units as individuals. The low and mid hospital caps are both $500. "Doubled/tripled" is silent on whether the $500 cap scales. | B2-39 |
| 5% of AGI OOP cap | §4(d)(5); §5(h)(3) | Agree. | — |
| Savings milestones | §7(a)(6)(A)–(D) vs BOTE / Financials.md | **Disagree.** See B2-26. | B2-26 |
| $250,000 | §13(a)(3) | Single location. Auto-indexed under §5(c)(2)? | B2-19 |
| $100,000 | §5(l)(4)(A) per instance; §6(c)(3) per violation; §17(c) **per day** | Different units, which is fine. All are CPI-indexed under §5(c)(2). | — |
| 12 months / 180 days / 90 days | Numerous | No conflict found except the §7(g)(2) "180 days before PY3" notice vs §7(g)(8) transition plan within 180 days of enactment, which is compatible. | — |
| "<30 days for non-urgent care" | §7(c) L273 | Conflicts with §5(l)(1): primary care 14 days, specialty 30, MH 10 business days. | B2-40 |
| $50B startup | §7(f)(2) | Not in the model (neither the inflow nor the repayment). | B2-47 |

---

## PART 1E — Same Rule Stated Twice, Worded Differently

| Rule | Location A | Location B | Divergence | Finding |
|---|---|---|---|---|
| ERISA: no duplicative Essential coverage | §10(e)(1): "may not offer coverage duplicative of Essential Services … may offer supplemental benefits as defined in Section 4(b)" | §21(a)(1): "may not offer coverage duplicative…; **only supplemental benefits are permitted**" | §21(a)(1) literally bars any ERISA plan, including pension and other non-health plans, from offering anything except supplemental health benefits. | B2-22 |
| ERISA preemption | §10(e)(2): preemption "**sunset** with respect to Essential Services" | §21(a)(2): "§514 preemption is **inapplicable … to the extent inconsistent with this Act**" | Different scope: a categorical sunset vs a conflict-only rule. | B2-22 |
| Multiemployer plans | §10(e)(3): "**shall transition** Essential Services to the HTF and may continue as supplemental" | §21(a)(3): "May continue as supplemental benefit funds" | §21 omits the transition mandate. | B2-22 |
| MA sunset | §7(g)(1): no new or renewed MA contracts for plan years on or after PY3; "shall not be extended" | §10(c)(4): same, and "governed by Section 7(g)" | §7(g)(4)(B) keeps **C‑SNPs (MA plans) through PY4**, which contradicts both. | B2-21 |
| FEHB / CHIP / Exchanges timing | §10(c)(1)–(3): "by the start of Year 3" / "beginning Year 3" | §7(a)(4): private insurance phase-out Years 2–5; §4(b)(3): "transition over five years" | These dates are fixed and not tied to §7(a)(5) phase gates. If a gate fails (§17(e)), MA, FEHB, CHIP, and QHP sunsets still occur on schedule. | B2-15 |
| CBO/JEC timing | §7(c): "under Section 16(a) … precede planned phase gates by at least 60 days" | §17(a): same 60-day rule | Duplicate, with a broken pointer in §7(c). | B2-31 |
| Preventive $0 | §4(d)(7) | §14(a) | Duplicate. §14(a) adds nothing. | B2-49 |
| Admin cap | §5(f) | §14(e)(5), §17(b) | Hard cap vs corrective-plan trigger. | B2-37 |
| Reserve reporting | §5(g)(1), (4) | §7(f)(3), §14(e)(2) | Four cadences. | B2-38 |
| Growth-cap acceleration | §5(d)(1) L170: requires the reserve test, MAC concurrence, and a joint resolution of disapproval | §7(a)(6)(E): "the Secretary **may** apply the surplus to accelerate step-down", with no MAC and no congressional check | Two acceleration paths with different safeguards. | B2-44 |
| Workforce transition support | §21(b) Worker Transition & Reskilling Fund | §7(g)(8)(D): "workforce transition support for MA plan employees" | Uncoordinated. | B2-24 |
| GME reallocation | §5(l)(4)(B) "reallocate GME slots" | §13(b) "Fund residencies" | Neither establishes who holds or funds slots post-consolidation. | B2-14 |

---

## PART 2 — Carve-outs vs 7% Admin Cap and Financial Model

| Carve-out | Bill basis | % base | ~$B at PY1–2 scale | In BOTE / Staff Scoring? | Counts toward 7% admin cap? |
|---|---|---|---|---|---|
| Admin operations | §5(f) ≤7% | outlays | $286B modeled (cap ≈ $377–395B) | Yes ($286B) | Yes (by definition) |
| Surge fund | §14(d) 2% | **revenues** | $109B (2% × $5,451B) | Yes, as **$95B annual outlay** | Unstated |
| Innovation Fund | §15(a) 1% | expenditures | $54–56B | Yes ($48B) | Unstated |
| CHEF | §14(e)(2) 2→3→4% | outlays | $113B (PY2) → up to ~$295B (2035 at 4%) | **No** | Only CHEF *administration* |
| HMCB affordability credits | §4(b)(8) ≤0.2% | outlays | ~$11B | **No** | Unstated |
| Worker Transition Fund | §21(b)(2) ≤0.2% | outlays | ~$11B | **No** | Unstated |
| QIP withhold/bonus | §5(k)(2), (6) | applicable payments | Neutral by design | No (correctly) | No |
| Access capacity grants, travel vouchers | §5(l)(3)(C), (4)(C) | — | Unspecified | **No** | Unstated |
| Workforce/Corps, residencies, community-college grants | §13 | — | Unspecified | **No** | Unstated |
| Low-income supplemental refundable credits | §4(b)(3) | — | Unspecified | **No** | n/a (tax expenditure?) |
| Rural bonus | **No basis in bill** | — | $75B | Yes (+$75B) | — |
| $50B startup appropriation | §7(f)(2) | — | $50B in, repaid with interest by PY4 | **No** | — |
| LTSS expansion; DHV expansion | §3(2)–(3), §20 | — | Undetermined | **Not explicitly** (inside "85% × $5.9T", undocumented) | — |

**Stack:** admin 7% + surge 2% + innovation 1% + CHEF up to 4% + 0.2% + 0.2% = **up to 14.4% of outlays before any claim is paid**. Only CHEF's administrative overhead is explicitly inside the 7% cap.

**Reviewer replication (from `AMERICA_Act_staff_HTF_2026_2035.csv`, opening reserves $225B):** the CHEF rule is applied as written: 2% in PY2; 3% in PY3 and 4% in PY4+ only if reserves are at least 2 months, otherwise 2%. Adding 0.4% for HMCB plus Worker Fund gives:

| Year | Model reserves | Months | With CHEF + 0.4% | Months | CHEF rate applied |
|---|---:|---:|---:|---:|---|
| 2026 (PY1) | $286B | 0.64 | $265B | 0.59 | 0% |
| 2027 (PY2) | $485B | 1.03 | $328B | **0.70** | 2% |
| 2028 | $890B | 1.82 | $593B | 1.22 | 2% (fails the 2-month test) |
| 2029 | $1,330B | 2.63 | $887B | 1.75 | 2% |
| 2030 | $1,807B | 3.45 | $1,213B | 2.31 | 2% |
| 2031–2035 | — | — | — | 2.7→5.3 | 4% |

The 10-year unmodeled draw is about **$2.1T**: CHEF ≈ $1.86T plus the two 0.2% items ≈ $0.26T. That cuts the 10-year HTF balance from $5.14T to about $3.0T. The two 0.2% items are assumed to start in PY1, which the bill does not specify. The §5(g)(3) rate-reduction trigger and its interaction with surpluses are not modeled.

---

## FINDINGS

### Blockers

**B2-01 — "HTF outlay cap" does not exist; the model's core cost control has no statutory basis**
- Cite: §4(b)(8) L108; §14(e)(2) L394; §21(b)(2) L459; §5(d)(1) L165–170; BOTE Notes; Staff Scoring assumptions
- Severity: **Blocker** | Type: Undefined term / model–bill mismatch
- Text: "administered within HTF outlay caps"; "CHEF is funded within the HTF outlay cap (no increase in total outlays)"; "funded within HTF outlay caps". §5(d)(1) caps only "**Aggregate budget growth**" of **hospital global budgets**.
- Why it matters: The three carve-outs are declared "within" a cap that is never enacted, so they have no binding ceiling relative to total spending. Separately, the Staff Scoring and projection model apply CPI+2.5 → +0.5 pp to *all HTF outlays*. Physician fees, Rx, LTSS, DHV, post-acute care, and the carve-outs have no aggregate growth limit in the text. The model's solvency trajectory ($5.1T over 10 years) depends on a constraint the bill does not impose.
- Fix: Add a defined "HTF Aggregate Outlay Cap" in §5. Set it as the prior-year outlays × (1 + Core CPI + the §5(d)(1) phase increment), with a stated enforcement mechanism such as pro-rata fee-schedule conversion-factor adjustment. Alternatively, rewrite the model to cap only hospital spending and re-score the rest at trend.

**B2-02 — The central model breaches the §5(g)(4) one-month reserve floor in PY1, triggering automatic tax increases on day one**
- Cite: §5(g)(4) L188; §7(f)(1) L286; BOTE Year-1 pro forma; projection md L30–32
- Severity: **Blocker** | Type: Internal fiscal contradiction
- Text: "During Plan Years 1 through 5, HTF operating reserves shall not fall below one month of projected outlays. Breach … shall immediately trigger the automatic adjusters in paragraph (2)." The model shows "Total Year 1 HTF Reserves ~$287B". One month of $5,389B is about $449B, so this is 0.64 months, and the model's own note says "~0.6 months".
- Why it matters: Under its own central case, the bill raises payroll and MOE rates immediately and notifies Congress within 5 business days. With the employee rate at 5%, Year 1 balance is −$204B and reserves are about $21B (≈0.05 months). The projection md cites a nonexistent "Section 5(g)(5)" floor as "comfortably met". With CHEF added, PY2 also breaches (0.70 months).
- Fix: Do one of the following, and fix the "5(g)(5)" citation in the model: (a) phase the floor in (e.g., 0.5 months in PY1, 1 month from PY3); (b) count the §7(f)(2) $50B startup appropriation and surge-fund balance toward the floor; (c) size a bridge appropriation explicitly; or (d) restate the model.

**B2-03 — CHEF (2–4% of outlays) and the two 0.2% programs are unscored; about $2.1T over 10 years**
- Cite: §14(e)(2) L394; §4(b)(8) L108; §21(b)(2) L459; BOTE outlay construction
- Severity: **Blocker** | Type: Unfunded/unscored mandate
- Text: "2% of HTF outlays in Plan Year 2; up to 3% in Plan Year 3; up to 4% in Plan Year 4 and thereafter".
- Why it matters: CHEF alone is $113B in PY2 and about $260–295B per year at 4%. That is larger than most federal health agencies combined. None of it appears in the BOTE or Staff Scoring. "No increase in total outlays" can only be true if CHEF displaces provider payments, but those are fixed by fee schedules and global budgets, and no displacement mechanism exists. See the replication table above.
- Fix: Either (a) score CHEF, HMCB, and the Worker Fund as additive outlays and re-run solvency, or (b) define the offset explicitly (e.g., a reduction in the global-budget base or the conversion factor). Consider expressing CHEF as a fixed, CPI-indexed dollar amount instead of a share of a ~$6T base.

**B2-04 — Supplemental "Required Minimum Benefits" are themselves Essential Services, which makes every compliant supplemental plan illegal**
- Cite: §3(2) L46; §3(3) L47; §4(b)(2), (6) L102, 106; §7(g)(3), (7) L295, 306; §10(e)(1) L353; §21(a)(1) L453; §20(1) L442
- Severity: **Blocker** | Type: Contradiction
- Text: Essential Services include "basic dental (preventive, basic restorative…)", "hearing (including … hearing aids)", "vision (including medically necessary lenses/frames)", and LTSS. Supplemental plans "shall, at minimum, cover: (A) dental (preventive and basic restorative); (B) adult vision hardware…; (C) hearing aids…; (D) optional LTSS riders". Supplemental issuers, MA organizations, and ERISA plans "may not offer coverage duplicative of Essential Services".
- Why it matters: The minimum benefit set is word-for-word duplicative of the Essential Services definition. Issuers cannot comply with both. Medigap (§7(g)(7)) inherits the conflict, and the SSP templates (§4(b)(6)) cannot be written.
- Fix: Redefine the supplemental minima as benefits *above* Essential Services: major restorative/prosthodontic dental, adult orthodontia, premium hardware, LTSS amenities and room upgrades. Alternatively, move DHV out of Essential Services, which would contradict §2(a)(8).

**B2-05 — §16(c) implies states may opt out ("participating states"), contradicting mandatory Medicaid MOE and universal eligibility**
- Cite: §16(c) L411; §5(a)(4) L151; §4(a) L98
- Severity: **Blocker** | Type: Contradiction / constitutional risk
- Text: "Federal Medicaid, ACA subsidies, and related flows are redirected to HTF **for participating states** to ensure fiscal neutrality."
- Why it matters: §5(a)(4) redirects "Federal **and state** Medicaid funding streams" with no participation choice. If participation is optional, the bill does not say what happens to residents of non-participating states or to the $950B Medicaid MOE line, which assumes all states pay. If it is mandatory, compelling state treasuries to pay into a federal fund raises spending-power coercion and anti-commandeering issues (NFIB v. Sebelius, 567 U.S. 519 (2012); Printz v. United States, 521 U.S. 898 (1997); verify applicability, since this is not settled for this design). "ACA subsidies" are federal premium tax credits, not state flows.
- Fix: State expressly whether state MOE is a condition of a federal grant (opt-in, with a defined fallback for non-participating states) or a federally collected contribution. Add a non-participation rule covering coverage, funding gap, and federal backfill, and model a non-participation scenario.

### Major

**B2-06 — "Plan Year" is undefined, and the model's year mapping contradicts the bill's Year 1/Year 2 sequencing**
- Cite: §12 L370; §7(a)(1)–(2) L253–254; BOTE inflow table; projection md lines 3–15
- Severity: Major | Type: Undefined term / model–bill mismatch
- Text: §12: "Funding mechanisms … begin in FY 2027". §7(a)(2): "Year 2. Consolidate Medicare HI and Parts B/D flows…; begin Employer MOE at 5.0%". The BOTE "Year 1" (2026) includes HI $413B, B/D $750B, MOE $665B, and "AMERICA Act payroll … Full rate from Year 2 (first operational year)". The projection labels 2026 as "Plan Year 2" for MOE but "Plan Years 1–2 (2026–2027)" for the growth cap.
- Why it matters: Under the bill, Year 1 has none of those inflows. If 2026 is PY1, the model overstates PY1 inflows by about $1.8T. If 2026 is PY2, the growth-cap, savings-milestone, and reserve-floor timing are all shifted. 2026 also precedes the FY2027 funding start.
- Fix: Add a §3 definition: "Plan Year 1 means the first calendar year beginning on or after [date]". Map every "Year N" to it, and re-base the model to that calendar.

**B2-07 — Employer MOE: §5(a)(5)(A) "greater of 7.5%" conflicts with the §7(a) 5.0/6.25/7.5 phase-in**
- Cite: L154; L254–255
- Severity: Major | Type: Contradiction
- Text: "Employers shall remit the greater of: (i) 7.5% of payroll…" vs "begin Employer MOE at 5.0% … 6.25% … Year 3 and 7.5% … Year 4".
- Why it matters: Without an "except as provided in §7(a)" clause, §5 controls the rate, and the phase-in (which the model relies on) is legally ambiguous. The "greater of prior-year spend" prong is also not phased, so high-spend employers owe 100% of their prior spend from Year 2 regardless.
- Fix: Insert "Subject to the phase-in in Section 7(a)(2)–(3)" in §5(a)(5)(A), and state whether the spend-based prong phases proportionally.

**B2-08 — LTSS is a core Essential Service but has no financing estimate; it is not explicitly in the model**
- Cite: §3(3) L47; §20 L441–446; BOTE "Gross essential spend (85% × $5.9T)"
- Severity: Major | Type: Unscored mandate
- Text: "LTSS is an Essential Service with HCBS‑first delivery…; institutional services are covered when HCBS cannot reasonably meet needs." The only fiscal language is "LTSS growth rates are subject to Core‑CPI updates with targeted adjustments for demographic shifts".
- Why it matters: Essential Services are "initially based on those covered under Medicare as of 2026", and Medicare does not cover custodial LTSS. The model has no LTSS line, take-up assumption, or demographic driver. Existing *paid* LTSS may sit inside the undocumented 85% NHE factor. New demand will not: converting unpaid family care to paid HCBS, middle-class nursing-home residents now paying out of pocket, and caregiver supports. Unpaid caregiving has been valued by AARP at roughly $600B per year (recalled figure; verify). This is likely the single largest unscored item after CHEF.
- Fix: Commission an LTSS actuarial estimate covering take-up, the HCBS vs institutional mix, and room and board. Add an explicit LTSS line and demographic growth driver to the model. Consider a phased benefit (e.g., a functional threshold of ≥2 ADLs initially) or a waiting period.

**B2-09 — LTSS (and DHV) have no cost-sharing, so first-dollar-free institutional care including room and board creates a perverse incentive**
- Cite: §4(d)(1)–(7) L114–120; §20(1)–(3)
- Severity: Major | Type: Gap / perverse incentive
- Text: The co-pay schedule lists ER, ambulance, hospital day, Rx, specialist, imaging, labs, MH, and vision. LTSS, dental, hearing aids, and HCBS hours are absent.
- Why it matters: Absent entries default to $0 under the low-income "$0 for Essential Services except" construction. For mid- and high-income tiers they are ambiguous. The bill never says whether room and board in institutional care is a covered service. Medicaid today applies a patient-liability (income contribution) rule to nursing-home residents. Nothing like that exists here, which encourages institutional placement despite the "HCBS-first" intent and favors paid care over family care.
- Fix: Add LTSS and DHV rows to §4(d). State room-and-board treatment (e.g., a resident income contribution above a personal-needs allowance), and add HCBS hour caps or an assessment-based budget.

**B2-10 — §20(4) "budget guardrails" are not guardrails**
- Cite: L445
- Severity: Major | Type: Ambiguity that changes outcomes
- Text: "LTSS growth rates are subject to Core‑CPI updates with targeted adjustments for demographic shifts determined in the National Health Budget under Section 5(e)."
- Why it matters: It does not say whether "growth rates" means per-capita payment rates, aggregate spend, or per-beneficiary budgets. "Targeted adjustments for demographic shifts" is open-ended and set by HHS in the annual budget, so aggregate LTSS spend is effectively uncapped as the 80+ population grows. Under 5(d)(1), LTSS is not under hospital global budgets either.
- Fix: Specify an aggregate LTSS budget formula (e.g., per-capita 65+ and disability-weighted rate × Core CPI + x pp) and the enforcement mechanism when it is exceeded.

**B2-11 — DHV benefit expansion is likewise not explicitly modeled**
- Cite: §3(2) L46; §7(a)(3) L255; BOTE
- Severity: Major | Type: Unscored mandate
- Text: "basic dental … orthodontia for children and specified adult indications … hearing aids … lenses/frames".
- Why it matters: These are largely outside Medicare-as-of-2026 and today are financed by private dental plans and out of pocket. Whether the 85% × NHE base captures them, and whether induced demand is included, is undocumented.
- Fix: Document what the 85% factor includes and excludes, and add explicit DHV lines with utilization assumptions.

**B2-12 — LTSS timing gap and I-SNP transition pointer to nothing**
- Cite: §7(a)(3) L255; §7(d)(1) L276; §7(g)(4)(C) L300; §20
- Severity: Major | Type: Gap / misdirected cross-reference
- Text: LTSS is phased in during "Years 3–4". Continuity protection covers "HCBS‑dependent LTSS … at HTF rates" during the transition. I‑SNPs "transition consistent with the LTSS framework under Section 20".
- Why it matters: During Years 1–2, Medicaid LTSS money is being redirected (Medicaid MOE completes in Years 3–4), but HTF LTSS coverage does not yet exist. The bill does not say which payer funds LTSS in that window or what "HTF rates" are for a benefit the HTF does not yet cover. §20 contains no transition rules for I-SNPs.
- Fix: Add a §20 transition paragraph saying Medicaid LTSS continues under state plans until the LTSS phase-in date, with MOE redirect timing aligned to it. Give I-SNP-specific transition rules, or point to §7(g)(4)(A) D-SNP rules.

**B2-13 — §13 workforce mandates are unfunded, and the Corps is never actually established**
- Cite: §13(a)–(d) L375–383
- Severity: Major | Type: Unfunded mandate / ambiguity
- Text: "HHS shall submit a national workforce plan that includes: … (3) A National Healthcare Corps with tuition forgiveness up to $250,000 for five‑year service…". "(b) Fund residencies…"; "(d) Grants to community colleges…".
- Why it matters: The only operative duty is to *submit a plan*. The Corps and forgiveness are plan contents, so no one is entitled to anything. (a)(1) says "loan forgiveness" while (a)(3) says "tuition forgiveness", which are different instruments. (b)–(d) have no actor and no "shall", and none of §13 has an authorization of appropriations, a funding source (HTF or general fund), a slot count, or a cost estimate. If funded from the HTF, it is another carve-out (see the Part 2 table). Scale is illustrative only: 10,000 Corps entrants per year × $250k = $2.5B per year once mature.
- Fix: Decide between a plan only and an entitlement. If an entitlement, establish the Corps directly ("There is established…"), set annual slots, specify loan vs tuition, name the funding source, and authorize appropriations. Give (b)–(d) an actor (HHS shall…).

**B2-14 — GME financing disappears with Medicare HI consolidation; the bill never assigns it**
- Cite: §5(a)(3) L147–149; §5(d)(1) L165; §5(l)(4)(B) L217; §13(b) L381; §3(28) L72
- Severity: Major | Type: Gap
- Text: "reallocate GME slots"; "Fund residencies and clinical training in shortage specialties".
- Why it matters: Medicare GME (direct GME and IME) is currently paid through Medicare Part A hospital payments (42 U.S.C. §1395ww(h) and (d)(5)(B); verify). Once HI is consolidated and hospitals move to global budgets, those payment add-ons have no vehicle. The bill does not say whether GME is inside hospital global budgets, a separate HTF line, or appropriated. "Expand GME" is unscored. HHS's authority to "reallocate" slots depends on the unresolved financing vehicle.
- Fix: Add an explicit GME subsection to §13. Carve GME out of global budgets as a separate HTF line, state the baseline amount and growth, specify slot expansion numbers, and set the reallocation authority.

**B2-15 — The §17(e) phase-gate delay creates a perverse fiscal loop and does not reach fixed-date sunsets**
- Cite: §17(e) L421; §7(a)(5) L257; §7(a)(3) L255; §7(g)(1); §10(c)(1)–(4)
- Severity: Major | Type: Perverse incentive / contradiction
- Text: "If the certifications in Section 7(a)(5) are not met, the relevant phase is delayed 12 months and HHS shall propose temporary adjustments under Section 5(g)(2)…".
- Why it matters: (1) The Years 3–4 phase includes the MOE step-up from 5% to 6.25% to 7.5% (a revenue measure). Delaying it because the HTF is out of actuarial balance makes the imbalance worse. (2) The MA, FEHB, CHIP, and QHP sunsets are hard-dated to (Plan) Year 3 and do not move with the gate, so populations transfer to an HTF whose financing phase was just delayed. (3) §5(g)(2) adjusters are automatic, while §17(e) makes them a proposal, so two procedures govern the same 0.5 pp lever. (4) §7(a)(5) has the Secretary "obtain" a CBO estimate. CBO is a legislative-branch agency, so the duty should run to CBO.
- Fix: Exempt revenue-side steps from delay, or reverse the logic (accelerate MOE on a failed gate). Tie §10(c) and §7(g) sunset dates to the corresponding phase gate. Have §17(e) invoke §5(g)(2) automatically. Direct CBO to provide the estimate.

**B2-16 — §19(c) congressional adjustment conflicts with §6(a)(3) and §6(e)(2) on who controls co-pays and rates**
- Cite: §19(c) L435; §6(a)(3) L227; §6(e)(2) L245
- Severity: Major | Type: Contradiction / constitutional risk
- Text: §19(c): "Congress may adjust contribution brackets, co‑pays, or reimbursement limits by joint resolution". §6(a)(3): changes "require MAC approval and a joint resolution of Congress within 90 days". §6(e)(2): MAC recommendations "are binding"; Congress may override "only by concurrent resolution passed by a two‑thirds vote … accompanied by written findings".
- Why it matters: There are three incompatible procedures for the same decision. A concurrent resolution is not presented to the President, so using one to nullify a binding executive-branch determination resembles the legislative veto invalidated in INS v. Chadha, 462 U.S. 919 (1983) (verify applicability). Separately, no statute can bind a future Congress's ordinary legislative power, so the two-thirds rule is not enforceable against a later statute.
- Fix: Pick one path. A suggestion: MAC recommendations take effect after N days unless disapproved by a joint resolution, which is presented to the President. Conform §6(a)(3), §6(e)(2), and §19(c) to it, and drop "Based on GAO findings" as a precondition binding Congress.

**B2-17 — §14(d) surge fund: stock vs flow, revenue base, and replenishment are undefined; the model treats it as a $95B annual outlay**
- Cite: L391; BOTE "+$95B"
- Severity: Major | Type: Ambiguity / model mismatch
- Text: "Maintain a surge fund equal to 2% of annual HTF revenues for federally declared emergencies."
- Why it matters: "Maintain … equal to" reads as a *balance* (about $109B), not an annual appropriation. The model books $95B as outlay every year, which does not match 2% of revenues and spends rather than reserves it. The bill does not say whether the fund counts toward the §5(g)(4) one-month floor or the §5(g)(3) two-month threshold, or what happens to unspent balances. It is the only carve-out keyed to revenues. "Federally declared" has no specified declaration authority, and §5(d)(1) uses "declared emergencies".
- Fix: State "a reserve balance equal to 2% of prior-year HTF outlays, replenished within N years after drawdown, and counted [or not] toward §5(g) reserve tests". Name the qualifying declarations and conform the model.

**B2-18 — §15 Innovation Fund: 1% of outlays is about $55B per year with a circular base and IP terms that deter partners**
- Cite: §15(a)–(c) L402–404; §11(b) L365
- Severity: Major | Type: Unscored scale / perverse incentive
- Text: "Allocate 1% of HTF expenditures to R&D…"; "Technologies developed with HTF funds are publicly licensed on a non‑exclusive basis."
- Why it matters: At about $55B, this is comparable to NIH's entire annual budget (roughly $47–48B; verify). The base includes itself. It is not stated to be inside any cap or the 7% admin cap. Mandatory non-exclusive licensing undercuts the "partner with … firms" authority in (b), and needs a "notwithstanding 35 U.S.C. §§200–212 (Bayh‑Dole)" clause to override contractor title election (verify scope). Funding R&D from a care trust fund also sits uneasily with the proposed §11(b) amendment ("used solely for their designated purposes").
- Fix: Set it as a capped dollar amount or a share of *prior-year* outlays, with a ceiling. Clarify how it is treated under the admin cap. Add the Bayh-Dole override or allow exclusive licenses with march-in and price conditions.

**B2-19 — §5(c)(2) auto-indexes "all statutory caps, thresholds … administrative limits" to Core CPI, which literally indexes percentage caps**
- Cite: §5(c)(2) L162; §4(b)(8) L108; §5(a)(2)(C) L145
- Severity: Major | Type: Ambiguity that changes outcomes
- Text: "All statutory caps, thresholds, penalties, and administrative limits under this Act are indexed to Core CPI unless otherwise specified." §4(b)(8): "0.2% of annual HTF outlays, indexed to Core CPI". §5(a)(2)(C): "1.0% … contribution, indexed to Core CPI".
- Why it matters: A literal reading inflates the 7% admin cap, the 2%/1%/4% carve-outs, the 3% deficit trigger, and the 0.2% caps every year. Percentage-of-outlays caps already grow with outlays, so this double-indexes them. Dollar items such as the $250k forgiveness, co-pay amounts, income tiers, and penalties are presumably what was intended.
- Fix: "…dollar-denominated caps, thresholds, and penalties… Percentage rates and percentage-of-outlay limits are not indexed." Delete "indexed to Core CPI" from §4(b)(8) and clarify §5(a)(2)(C) (the thresholds are indexed, not the 1.0% rate).

**B2-20 — Carve-outs vs the 7% admin cap: classification is unstated, and the model contains a $75B "rural bonus" with no bill basis**
- Cite: §5(f) L182; §14(e)(5) L397; §§14(d), 15(a), 21(b); BOTE "+$75B rural bonus"
- Severity: Major | Type: Gap / model mismatch
- Text: Only "CHEF administration counts toward the 7% admin cap".
- Why it matters: It is unclear whether the Innovation Fund, surge fund, Worker Fund, NHP buildout, fraud AI, CBB, MAC, TOO, PCAB, regional offices, navigation hotlines, and the startup appropriation count as "administrative expenditures". Depending on classification, the modeled $286B (5.2%) either has about $90–110B of headroom or is already over. The model's $75B rural bonus has no authorizing text (grep for "rural bonus" finds no match in Bill_Text.md).
- Fix: Define "administrative expenditures" in §5(f) with an inclusion/exclusion list. Either add statutory rural payment adjustments (e.g., in §5(c)) or remove the $75B from the model.

**B2-21 — MA: C-SNPs "continue through Plan Year 4" conflict with the no-renewal-after-PY3 rule in two places**
- Cite: §7(g)(1) L291; §7(g)(4)(B) L299; §10(c)(4) L347
- Severity: Major | Type: Contradiction
- Text: "CMS shall not enter into or renew Medicare Advantage contracts … for plan years beginning on or after Plan Year 3 … shall not be extended" vs "C‑SNPs shall continue through Plan Year 4".
- Why it matters: C-SNPs are MA plans, and continuing into PY3–PY4 requires renewal. CMS has no clear authority to do it, and capitation wind-down (§7(g)(5)) timing is undefined for them.
- Fix: Add "Except as provided in paragraph (4)(B)" to §7(g)(1) and §10(c)(4), and specify C-SNP capitation through PY4.

**B2-22 — ERISA provisions duplicated in §10(e) and §21(a) with different scope; §21(a)(1) over-reaches**
- Cite: L352–355; L452–455
- Severity: Major | Type: Duplication / drafting error
- Text: See the 1E table.
- Why it matters: A court will try to give both meaning: a "sunset" vs a "to the extent inconsistent" preemption rule, and a mandatory vs permissive multiemployer transition. §21(a)(1)'s "only supplemental benefits are permitted" applies to all "employee benefit plans governed by ERISA", which includes pension plans. The §21 heading promises "Conforming Amendments", but no U.S. Code text is amended.
- Fix: Delete §21(a) and keep §10(e), or vice versa, keeping one version. Limit it to "employee welfare benefit plans providing medical care", and draft actual amendments to 29 U.S.C. §1144 (and §1003 if needed).

**B2-23 — ADHC: penalty cross-reference is empty, the trigger is vague, and it creates a perverse incentive**
- Cite: §5(a)(5)(B) L155; §8(a)(1) L317; §21(b)(2) L459
- Severity: Major | Type: Misdirected cross-reference / ambiguity / perverse incentive
- Text: "caused in material part by AI, automation, robotics, outsourcing, or offshoring … for 5 years … unless … (ii) the worker attains new coverage…; Evasion via misclassification … subject to penalties under Section 8."
- Why it matters: §8 has no penalty for contribution evasion (row 16). "Material part" has no burden of proof or decision-maker. Under universal coverage every worker always has "coverage", so exception (ii) is either always met or meaningless (it presumably means new employment). A 5-year tail on final-year wages encourages employers to avoid hiring into automatable roles, use contractors and staffing firms, and frame layoffs as performance-based. The model has no ADHC inflow, which is correct given the uncertainty.
- Fix: Define a determination process (Treasury/DOL, with a rebuttable presumption criterion). Add an ADHC-specific civil penalty in §8. Replace "new coverage" with "new employment at ≥X% of prior wage". Consider a shorter tail or a declining percentage.

**B2-24 — Worker Transition Fund: scope, cap, ADHC "credits", and duplication**
- Cite: §21(b) L457–460; §7(g)(8)(D) L308
- Severity: Major | Type: Unscored / ambiguity
- Text: "wage insurance (up to 70% wage replacement for 12 months, capped) … workers displaced from health‑insurance administration and related sectors … funded within HTF outlay caps up to 0.2% of HTF outlays … coordinated with ADHC credits."
- Why it matters: "Capped" has no amount. "Related sectors" is unbounded (billing vendors, brokers, PBMs, provider revenue-cycle staff). ADHC is an employer contribution obligation and produces no worker credits, so the coordination rule has no referent. The workers this fund targets were displaced by the Act, not by automation, so ADHC does not apply to them anyway. It is uncoordinated with §7(g)(8)(D) MA workforce support, and it is not modeled. On sizing (illustrative and assumption-laden): $11B per year covers about 260k worker-years of wage insurance at a ~$60k wage × 70%, before any training or relocation. Whether that is adequate depends on displacement counts the bill does not estimate.
- Fix: Set a dollar wage-insurance cap, define eligible sectors by NAICS or employer type, delete the "ADHC credits" phrase or define it, fold §7(g)(8)(D) into §21(b), add a sunset (e.g., PY8), and score it.

**B2-25 — CHEF design: an unconditional 2% floor during reserve crises, and hospital grants that bypass global budgets**
- Cite: §14(e)(2)–(3) L394–395; §5(g)(4)
- Severity: Major | Type: Perverse incentive / contradiction
- Text: "If reserves fall below two months of outlays, CHEF automatically reverts to 2%".
- Why it matters: Even when the HTF has breached the one-month floor and automatic tax increases have fired, CHEF still draws 2% (about $113B or more). There is no zero floor or suspension. CHEF grants to "hospitals" are outside the global budgets of §5(d)(1), so they provide a channel around the hospital growth cap. "Only if" reads as conditioning only the 3% and 4% step-ups, which should be confirmed.
- Fix: Suspend CHEF increments, and scale CHEF below 2%, while §5(g)(4) is breached. Count CHEF grants to hospitals against the hospital global budget, or exclude hospitals.

**B2-26 — Model savings do not match the §7(a)(6) statutory milestones, and the model documents are internally stale**
- Cite: §7(a)(6)(A)–(D) L261–264; BOTE; Financials.md
- Severity: Major | Type: Numeric inconsistency
- Text: The milestones are: admin $30B (PY1), $90B (PY3), $150B (PY5); drug $30B (PY2), $80B (PY4); site-neutral $20B (PY3), $60B (PY5); global budgets $30B (PY2), $90B (PY5). The BOTE Year 1 total is $130B (admin $30B + insurer $10B + drug $15B + drug expansion $15B + "admin/insurer efficiency additional" $60B). Its steady state is $430B (drug $100B).
- Why it matters: PY1 modeled savings are more than 4× the only PY1 statutory milestone ($30B admin). The steady-state drug figure ($100B) exceeds the milestone ($80B). Financials.md totals $370B and still says "inflows exceed outlays by ~$693B", "Employer MOE ≥7.5%", and "Core CPI + 0.5pp", all superseded. Insurer net income ($30B) has no milestone.
- Fix: Reconcile the model to the milestones (or vice versa), and add an insurer-margin milestone if that is intended. Update or retire Financials.md.

**B2-27 — Mental health "phase-in" in Years 3–4 contradicts Day-1 Essential Services coverage**
- Cite: §7(a)(3) L255; §3(2) L46; §4(d)(1)–(2); §5(l)(1)(C)
- Severity: Major | Type: Contradiction
- Text: "phase in mental health, DHV, and LTSS coverage".
- Why it matters: Mental/behavioral health is in the Essential Services definition, priced in the co-pay schedule, and subject to access standards and dashboards from Year 1. Medicare already covers it. A phase-in would leave a coverage gap, and the access standards would be unenforceable in the interim.
- Fix: Strike "mental health" from §7(a)(3), or define what expands (e.g., intensive or residential behavioral services).

**B2-28 — Broken reference: §3(24) CHEF → "Section 13(e)"**
- Cite: L68 | Severity: Minor | Type: Broken cross-reference
- Fix: "Section 14(e)".

**B2-29 — Broken references: §3(29) NHP → "Section 5(j)(2)" and §3(40) OMB → "Section 5(j)"**
- Cite: L73, L84 | Severity: Minor | Type: Broken cross-reference / lettering gap
- Fix: "Section 5(i)(2)" in both, and insert "(j) [Reserved]" or reletter.

**B2-30 — Broken reference: §3(38) PCAB → "Section 18(d)"**
- Cite: L82 | Severity: Minor | Type: Broken cross-reference
- Fix: "Section 19(d)".

**B2-31 — Broken reference in an operative timing rule: §7(c) "CBO and JEC reporting under Section 16(a)"**
- Cite: L273 | Severity: Major | Type: Broken cross-reference + duplication with §17(a)
- Why it matters: The 60-day pre-gate timing rule points to the state regional-offices provision. It is also restated in §17(a).
- Fix: Change it to "Section 17(a)", or delete the sentence from §7(c) and rely on §17(a).

**B2-32 — Misdirected: §6(a)(2) / §5(a)(5)(B) "penalties under Section 8" for misclassification**
- Covered in B2-23 (row 16). It is counted here for tracking. Severity: Major.

### Minor

**B2-33 — Misdirected: §7(g)(2)(C) "primary care team consistent with Section 5(k)"**
- Cite: L293 | Type: Misdirected cross-reference | Text: §5(k) is QIP. No primary-care assignment concept exists in the bill.
- Fix: Point to §5(d)(3), or create an attribution and assignment provision.

**B2-34 — Misdirected: §7(a)(6)(E) "step‑down … under Section 5(d)(1)(D)"**
- Cite: L265 | Type: Misdirected cross-reference
- Fix: "Section 5(d)(1)". See B2-44 for the conflicting procedure.

**B2-35 — Lettering and structure defects**
- Cite: §5 (no (j)); §7 "(a)(6)" heading L259; §20 has no subsection letters; §§13–19 inline style; §5(d)(1) flush text.
- Type: Numbering | Fix: As in Part 1B.

**B2-36 — Defined-but-unused terms and undefined terms**
- Cite: §3 ¶¶4, 8, 35; L121, 255, 320, 443
- Type: Definitions
- Text: "Rural Area" is unused. "Access Standard" is unused operatively. "Qualified Provider" appears only in lowercase. DHV, "HHS Ombuds Office", ITIN, Secretary, ADLs/IADLs, region, and major phase are undefined.
- Fix: As in Part 1C.

**B2-37 — Admin cap: hard cap (§5(f)) vs corrective plan (§17(b))**
- Cite: L182, L418 | Type: Inconsistent enforcement
- Fix: Make §5(f) a cap with a §17(b) remedy ("If administrative expenditures exceed… HHS shall within 90 days…"), or state that §17(b) is an early-warning trigger at a lower level (e.g., 6.5%).

**B2-38 — Four overlapping reserve-reporting mandates**
- Cite: §5(g)(1), (4); §7(f)(3); §14(e)(2) | Type: Duplication
- Fix: Consolidate in §5(g) and delete the restatements in §7(f)(3) and §14(e)(2).

**B2-39 — Co-pay tier boundaries and scaling ambiguity**
- Cite: §4(d)(1)–(4) L114–117 | Type: Ambiguity
- Text: Low = "≤ $75,000 AGI individual / $150,000 household". Mid = "$75,001–$200,000" (filing unit unspecified). High is ">$200,000" and Very-High is ">$500,000", which overlap textually.
- Why it matters: A $160k household is unclear. Whether the $500 hospital-day cap doubles or triples is unclear. The low and mid hospital caps are identical. The microsim ignores the household threshold.
- Fix: Use filing-status-based tiers ($200,001–$500,000 for High) and state the cap scaling.

**B2-40 — §7(c) "<30 days for non‑urgent care" conflicts with §5(l)(1)**
- Cite: L273 | Type: Numeric inconsistency
- Fix: "wait times against the Access Standards in Section 5(l)".

**B2-41 — §18(a) "State and HHS" is ambiguous; reciprocity implies coverage abroad outside Essential Services**
- Cite: L426 | Type: Ambiguity / unscored
- Fix: "The Secretary of State and the Secretary". Clarify whether care abroad is an HTF-covered benefit, and at what rate.

**B2-42 — §18(b) duplicates §4(a)/§4(c); "ensure cost recovery" has no mechanism**
- Cite: L427 | Type: Duplication
- Fix: Merge it into §4(c) with collection authority (e.g., the 4(c) international collection agreements).

**B2-43 — §19(d)–(e) PCAB and regional hearings under-specified**
- Cite: L436–437 | Type: Gap
- Text: PCAB size, selection, terms, and conflict-of-interest rules are absent. "Per region" is undefined.
- Fix: Specify composition, selection, and terms. Define the regions (e.g., the §16(a) offices, enumerated by rule).

**B2-44 — Two growth-cap acceleration paths with different safeguards, and a doubled "two consecutive years"**
- Cite: §5(d)(1) L170; §7(a)(6)(E) L265
- Type: Contradiction / ambiguity
- Fix: Keep one path (§5(d)(1), with MAC concurrence and disapproval). Rewrite the condition as "if the condition in Section 5(g)(3) is met", without the second "two consecutive years".

**B2-45 — §5(a)(1)(A) employer marginal rates keyed to "AGI"**
- Cite: L134–138 | Type: Undefined application / administrability (outside §§13–21; mechanical)
- Why it matters: Employers know wages, not employee or household AGI. Rates should key to per-employee wages.
- Fix: "wages paid to the employee during the calendar year".

**B2-46 — QIP budget neutrality: no rule if earned bonuses exceed forfeited withholds**
- Cite: §5(k)(2), (6) | Type: Gap
- Fix: Pay bonuses pro rata from the forfeited-withhold pool, capped at 1.5%. Also clarify how QIP applies to LTSS providers (§20(5)) given that §5(k)(1) does not list them.

**B2-47 — §7(f)(2) $50B startup appropriation is not modeled; repayment collides with §5(g)(3)**
- Cite: L287 | Type: Model gap
- Fix: Add the inflow, repayment, and interest to the model. State that repayment takes priority over §5(g)(3) rate reductions.

**B2-48 — §8(a)(4) "ITIN filers" implies covered care for non-Lawful-Residents**
- Cite: L320 | Type: Inconsistency with §3(5)–(6), §4(c)
- Fix: Delete "ITIN filers", or clarify that it refers to Visitor billing collections.

**B2-49 — §14(a)–(b) duplicative or imprecise**
- Cite: L388–389 | Type: Duplication / terminology
- Text: §14(a) restates §4(d)(7). "Portal data" should use the defined term NHP. "HIPAA expansions" should cite §5(i)(3).
- Fix: Delete §14(a) or cross-reference §4(d)(7). Use "NHP" and "Section 5(i)(3)".

**B2-50 — §16(b) waivers have no criteria or statutory hook; §16(a) has no number of regions or deadline**
- Cite: L409–410 | Type: Gap
- Fix: Specify approval criteria, the approving official, and a timeline.

**B2-51 — §17(c) penalty of $100,000/day for not publishing HTF rates**
- Cite: L419 | Type: Ambiguity / proportionality
- Why it matters: Rates are set by the HTF, and under global budgets hospitals do not have per-service rates. The amount is CPI-indexed and the same for a solo practice and a health system.
- Fix: Define what is published (e.g., the provider's HTF-paid amounts and its facility global budget), and scale the penalty by size.

**B2-52 — §17(a) CBO/JEC directive and §7(a)(5) CBO estimate**
- Cite: L417, L257 | Type: Drafting
- Fix: Direct CBO by statute ("The Director of CBO shall…") instead of having the Secretary "obtain" the estimate.

**B2-53 — §6(a)(3) bars the Secretary from "unilaterally" changing reimbursement rates, but the bill requires HHS to set them**
- Cite: L227 vs §5(c)(1), §5(d)(1), §5(h)(2), §6(d)(3) | Type: Contradiction (outside §§13–21; noted for completeness)
- Fix: Except formula-driven and statutorily directed rate-setting from §6(a)(3).

---

## Uncertainty notes
- Year mapping (B2-06): the model may *intend* 2026 to be PY2. The documents contradict each other, so the reviewer did not choose one.
- The NIH budget, AARP caregiving value, Medicare GME statutory locations, and constitutional case applicability are recalled from memory and marked "verify".
- The CHEF replication assumes the 0.2% programs start in PY1 and that CHEF reserves are tested on beginning-of-year cumulative reserves including the HI transfer. The bill specifies neither.
- Whether the "85% × $5.9T" essential-spend base includes existing paid LTSS and DHV is undocumented in the repo, so B2-08 and B2-11 are framed as "not explicitly modeled", not "excluded".
