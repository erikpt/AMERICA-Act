# AMERICA Act of 2026 — Structural / Constitutional Issue-Spotting

Source reviewed: `Bill_Text.md` (465 lines, "Integrated Draft v3"), read in full. Line numbers refer to that file.
Review date: 2026-11-29.

**Scope and limits.** Issue-spotting for the drafter, not legal advice. Case citations were checked by web search on the review date; the status of each is recorded in the Citation Log at the end. Anything marked **VERIFY** was not confirmed to the level I would want before it is relied on. Statutory section numbers are from memory unless the log says otherwise; they are standard provisions but should be checked by whoever does the legislative drafting.

**Severity.** *Blocker* = the provision cannot operate as written, or the bill cannot be implemented without fixing it. *Major* = likely invalidated, likely litigated with real risk, or defeats a stated design goal. *Minor* = fixable drafting defect or low-probability risk.

**Confidence** is my confidence that the problem is real, not that a court would rule a particular way.

## Summary table

| ID | Sev | Conf | Section | Issue |
|---|---|---|---|---|
| L-01 | Blocker | High | §6(e)(2) | Override by concurrent resolution is a legislative veto (Chadha) |
| L-02 | Blocker | High | §6(e)(1)–(2) | Lottery-selected MAC with binding power violates the Appointments Clause |
| L-03 | Major | Med | §6(e), §3(2) | MAC has no governing standard; self-interested decision-makers; ethics/FACA gaps |
| L-04 | Major | High | §6(a)(3) vs §6(e)(2), §5(c) | Contradictory change-control rules; every benefit/rate change needs an Act of Congress |
| L-05 | Major | High | §6(a)(5) | "Automatic preliminary injunction" on petition of 10 states does not work as drafted |
| L-06 | Major | High | §6(a)(4), §6(e)(2), §11(b), §19(c) | Statutory entrenchment is ineffective; a later Congress can repeal any of it by simple majority |
| L-07 | Major | High | §11(b) | Constitutional amendment text inside a bill has no legal effect (Article V) |
| L-08 | Major | Med | §11(b) | Amendment text is substantively unworkable (3/4-of-states rule; "borrow"; Social Security) |
| L-09 | Blocker | High | §5(a)(1)–(2), (5) | No operative tax law: rates are incoherent, no IRC amendment, no collection authority |
| L-10 | Minor | High | §11(a), §2(a)(10) | Constitutional basis recites only the Commerce Clause; financing rests on the taxing power |
| L-11 | Minor | High | whole bill | Origination Clause: must be introduced in the House |
| L-12 | Minor | Med | §5(g)(2)–(3), §5(a)(1)(B), §17(e) | Rate-setting discretion delegated to the Secretary |
| L-13 | Major | Med | §5(a)(5)(B) | ADHC: vague trigger, penalty character, no adjudication process |
| L-14 | Blocker | High | §5(a)(3), §5(b), §7, §10, §21 | Bill amends none of the statutes it depends on (SSA XVIII/XIX/XXI, IRC, ACA, ERISA, etc.) |
| L-15 | Blocker | High | §5(a)(4), §3(12), §10(c)(2) | Mandatory state payments to the HTF: anti-commandeering / no Spending Clause hook |
| L-16 | Minor | Med | §10(d), §8(a)(2), §7(a)(3) | Other direct commands to states |
| L-17 | Major | Med | §10(a), §3(2) | Preemption clause drafting, incl. reproductive-health preemption |
| L-18 | Minor | Med | §3(2) | Dynamic incorporation of private (ACOG) guidance |
| L-19 | Major | Med | §6(a)(2), §6(b), §4(b)(1) | Provider participation: voluntariness rationale against takings claims is weakened |
| L-20 | Minor | Med | §7(a)(4), §4(b), §7(g) | Insurer phase-out: takings/due-process claims likely fail but are certain to be filed |
| L-21 | Major | Med | §6(d) | Compulsory licensing / "suspend exclusivity" / interim price-setting |
| L-22 | Major | High | §10(e)(2), §21(a)(2) | "ERISA preemption sunset" runs opposite to the bill's uniformity goal; duplicated text |
| L-23 | Major | High | §3(5)–(6), §4(a), §8(a)(4) | Eligibility definitions leave undocumented residents, and others, in a gap |
| L-24 | Minor | Med | §4(c), §5(a)(1)(C) | Visitor billing; payroll contributions from people who are not covered; treaties |
| L-25 | Major | High | §6(e)(1), §3(4), §4(a) | DC and territories not addressed |
| L-26 | Major | High | §8(a) | Criminal provisions are not drafted as a criminal statute |
| L-27 | Major | Med | §8(c), §6(b), §6(c)(3), §5(l)(4), §17(c) | Civil penalties: no procedure; Jarkesy jury-trial problem; Excessive Fines exposure |
| L-28 | Minor | High | §6(a)(3) | $1M civil penalty "per violation" on the Secretary |
| L-29 | Minor | High | §8(c) | Five-year limitations period; interaction with existing fraud statutes |
| L-30 | Blocker | High | §3(1), §7(f) | HTF is never legally created and nothing is appropriated |
| L-31 | Major | Med | §5(g), §7(f), §14(d) | No insolvency rule; "shall pay" duties may bind the Treasury anyway |
| L-32 | Major | Med | §7(a)(5), §17(a), §17(e) | CBO estimate as a binding phase gate |
| L-33 | Minor | High | whole bill | Byrd rule / reconciliation / scoring (mostly not applicable; explained) |
| L-34 | Major | High | §12, §7(a) | Effective date is stale and internally inconsistent; "Plan Year" undefined |
| L-35 | Minor | High | various | Broken cross-references and numbering |
| L-36 | Minor | Med | §9 | Severability clause can leave benefits standing without financing |
| L-37 | Minor | Med | §5(e)(2), §7(e), §4(d)(8) | Boards and ombuds offices: no appointment method, no review forum |
| L-38 | Minor | Low | §8(a)(4), §3(2) | IRS collection of co-pays; RFRA / conscience statutes |

Counts: **6 Blocker, 18 Major, 14 Minor** (38 findings).

---

## Q1. Medical Advisory Committee (§6(e))

### L-01 — Override by concurrent resolution is a legislative veto — Blocker — High

**Text.** §6(e)(2), line 245: recommendations "require a two‑thirds vote and are **binding**. Congress may override a MAC recommendation only by concurrent resolution passed by a two‑thirds vote of both chambers, accompanied by written findings… A concurrent resolution that lacks such findings or fails to achieve a two‑thirds vote in either chamber is without legal effect."

**Doctrine.** Art. I §7 (bicameralism and presentment). *INS v. Chadha*, 462 U.S. 919 (1983): congressional action that alters legal rights outside the legislative branch is legislation and must pass both Houses and be presented to the President. The Court's reasoning reaches two-House vetoes as well as one-House vetoes. A concurrent resolution is not presented to the President.

**Problem.** The override is void. That leaves the MAC's decisions binding with no valid override at all, which makes L-02 and L-03 worse, not better. The two-thirds threshold and "findings" requirement do not help: they are also an attempt to bind future Congresses (L-06).

**Fix.** Two workable models:
1. *Advisory MAC + Secretary adopts by rule.* MAC recommends; the Secretary must adopt or publish written reasons for declining within N days; adoption is by notice-and-comment rule, reviewable under the APA. This is the cleanest fix and also cures L-02.
2. *MAC proposal takes effect unless disapproved by joint resolution* (presented to the President, as under the Congressional Review Act, 5 U.S.C. §801 et seq.), with statutory fast-track procedures in each House. A joint resolution is constitutional because it is a law. It cannot be limited to a two-thirds vote; the practical supermajority comes from the veto.

A joint resolution fixes the presentment defect only. It does not fix the appointments defect; the MAC must still be advisory or properly appointed.

### L-02 — Lottery-selected MAC with binding authority — Blocker — High

**Text.** §6(e)(1), line 244: "Two physicians per state (100 total), selected by lottery; two‑year non‑renewable terms." §6(e)(2): recommendations "are binding." §6(a)(3), line 227: changes "require MAC approval." §5(d)(1), line 170: Secretary may act "with MAC concurrence."

**Doctrine.** Art. II §2 cl. 2. *Buckley v. Valeo*, 424 U.S. 1 (1976): anyone "exercising significant authority pursuant to the laws of the United States" is an officer and must be appointed as the Clause prescribes. *Lucia v. SEC*, 585 U.S. 237 (2018), applied that test. *United States v. Arthrex*, 594 U.S. 1 (2021): unreviewable final decision-making authority is incompatible with inferior-officer status. *Kennedy v. Braidwood Management* (U.S. June 27, 2025, No. 24-316): USPSTF members, whose recommendations bind insurers, are inferior officers validly appointed by the HHS Secretary because the Secretary can remove them and control their recommendations.

**Problem.** Setting the national benefit package and co-pay applicability for a multi-trillion-dollar program is significant authority. The permitted appointment routes are President with Senate consent, or, for inferior officers, the President alone, a court, or a department head. A lottery is none of these. Because MAC decisions are binding on the Secretary and not reviewable by any principal officer, members look like principal officers under *Arthrex*, which would require presidential nomination and Senate confirmation of 100 people every two years. The same defect infects every provision giving the MAC a veto over the Secretary.

**Fix.** Keep the lottery as the *selection* mechanism but make the *appointment* legal and the output reviewable, on the *Braidwood* model: "The Secretary shall appoint as members the individuals drawn by lot under paragraph (X) from the pool of eligible physicians." Members removable by the Secretary; recommendations take legal effect only when adopted by the Secretary. If the policy goal is insulation from the Secretary, the honest answer is that the Constitution does not permit a binding body that no politically accountable officer controls; the achievable substitute is procedural friction (mandatory written reasons, publication, a short clock, APA review, and a joint-resolution track).

### L-03 — No governing standard; self-interested members; ethics and FACA — Major — Med

**Text.** §6(e)(2): "Biennial review of Essential Services and co‑pay applicability." No criteria. §3(2), line 46, makes the benefit definition "subject to biennial review by the MAC."

**Doctrine.** Nondelegation requires an intelligible principle; the Court reaffirmed that test in *FCC v. Consumers' Research* (U.S. June 27, 2025; preliminary print 606 U.S. 656 — page VERIFY). Private nondelegation: *Carter v. Carter Coal Co.*, 298 U.S. 238 (1936) (regulatory power handed to interested private parties); compare *DOT v. Association of American Railroads*, 575 U.S. 43 (2015). Due process and pecuniary interest: *Gibson v. Berryhill*, 411 U.S. 564 (1973). Conflict-of-interest statute: 18 U.S.C. §208. Federal Advisory Committee Act, 5 U.S.C. ch. 10 (recodified 2022).

**Problem.**
- The statute gives the MAC no criteria at all (clinical effectiveness, cost, budget limits). The intelligible-principle test is lenient, but "review" with no standard is about as thin as a delegation gets.
- If members are not validly appointed officers, they are private physicians exercising federal power over their own reimbursement. That is the *Carter Coal* fact pattern.
- If they are federal officers or special government employees, 18 U.S.C. §208 would bar practising physicians from voting on coverage that affects their own income unless the statute provides an exemption.
- FACA governs *advisory* committees. A binding MAC is not one, so none of FACA's openness rules apply by default; an advisory MAC would be covered. Either way the bill should say which rules apply.
- Nothing addresses eligibility for the lottery, whether service is voluntary, quorum, vacancies, removal, pay, or staff.

**Fix.** State decision criteria and a budget constraint; make the MAC advisory (L-01/L-02); add an express, tailored §208 treatment with disclosure and recusal rules; state that FACA applies (or specify substitute open-meeting and record rules); define the pool, opt-in, vacancies, quorum, removal.

---

## Q2. Change control, "null and void," automatic injunction (§6(a)(3)–(5))

### L-04 — Contradictory change-control rules; operational paralysis — Major — High

**Text.** §6(a)(3), line 227: "The Secretary may not unilaterally change covered benefits, eligibility, reimbursement rates, or co‑pays. Changes require MAC approval and a joint resolution of Congress within 90 days." Compare §6(e)(2) (MAC recommendations binding unless Congress overrides) and §5(c)(1), line 161 (rates "tied to 100% of current Medicare schedules, indexed annually to Core CPI").

**Doctrine.** No constitutional bar: requiring a joint resolution (a statute) before a change takes effect is valid. The problem is coherence and administrability.

**Problem.**
- Two inconsistent regimes. Under §6(e) a MAC recommendation takes effect unless Congress blocks it. Under §6(a)(3) nothing takes effect unless Congress affirmatively enacts it. A court cannot reconcile these.
- "Within 90 days" of what, and what happens on day 91, is unstated.
- Read literally, adding a newly approved drug, a new procedure code, or correcting a mispriced service needs an Act of Congress. Medicare currently makes thousands of such changes a year by rule.
- §5(c)(1) pegs rates to "current Medicare schedules," which stop being produced once Medicare payment is folded into the HTF (L-14). §5(d) global budgets and §5(h) negotiated drug prices are themselves "changes to reimbursement rates" by the Secretary, in apparent conflict with §6(a)(3).

**Fix.** Pick one rule. Suggested: (a) statutory floor that only Congress can reduce (the benefit categories in §3(2), the co-pay schedule in §4(d) as maxima); (b) Secretary may *add* benefits, update codes, and set rates by rule within the §5 caps, on MAC recommendation; (c) *reductions* in covered benefits or increases in co-pays take effect only after a joint-resolution disapproval window with fast-track procedures. Delete "within 90 days" or define the clock and the default.

### L-05 — Automatic preliminary injunction on petition of 10 states — Major — High

**Text.** §6(a)(5), line 229: "If an executive official attempts to impair the HTF, a petition by 10 or more states shall trigger an **automatic preliminary injunction** pending expedited review by the Supreme Court." §6(a)(4), line 228: unlawful actions "are null and void and subject to expedited judicial review under the APA."

**Doctrine.**
- Art. III case-or-controversy and standing. Congress cannot confer standing on a plaintiff with no concrete injury. States cannot sue the federal government as parens patriae: *Massachusetts v. Mellon*, 262 U.S. 447 (1923). State standing against federal executive policy was read narrowly in *United States v. Texas*, 599 U.S. 670 (2023).
- Original jurisdiction. Congress cannot enlarge the Supreme Court's original jurisdiction: *Marbury v. Madison*, 5 U.S. 137 (1803). A suit by states against federal officers is arguably within "Cases… in which a State shall be Party," but the Court treats its original docket as discretionary and is not set up for fact-finding; 28 U.S.C. §1251 makes only state-versus-state suits exclusive.
- Equitable discretion. Preliminary injunctions ordinarily require the four-factor showing in *Winter v. NRDC*, 555 U.S. 7 (2008); Fed. R. Civ. P. 65. Congress can displace equitable discretion by clear statute: *Miller v. French*, 530 U.S. 327 (2000), upheld the PLRA's automatic stay. So "automatic" relief is not unconstitutional in itself.
- Dictating outcomes. *United States v. Klein*, 80 U.S. 128 (1872) (Congress may not prescribe a rule of decision in a pending case), read narrowly in *Bank Markazi v. Peterson*, 578 U.S. 212 (2016) (Congress may change the governing law, even for pending cases).
- Injunctions against the President: *Mississippi v. Johnson*, 71 U.S. 475 (1867).
- Scope of relief: *Trump v. CASA* (U.S. June 27, 2025) limited universal injunctions under the Judiciary Act; that is a statutory holding Congress can alter for a specific cause of action.

**Problem.** As drafted, the injunction issues on a *petition*, with no court identified, no finding that anyone "attempted to impair" anything, no defendant, and no described conduct. An injunction that issues without a judicial determination is not a judicial act; a court ordered to issue one with no finding of any predicate fact invites a *Klein*-type objection and will be construed away. "Impair the HTF" is too vague to enjoin (Rule 65(d) requires specificity). The ten states still need Article III standing. Routing first-instance review to the Supreme Court is either beyond Congress's power or an invitation the Court will decline. "Null and void" adds nothing: executive action contrary to statute is already unlawful, and the APA already provides review.

**Fix.** Replace with a conventional, proven structure:
- Express cause of action for any State, provider, or beneficiary "adversely affected" (still subject to Article III) against the Secretary or other officers, not the President.
- Venue in D.D.C. before a three-judge court (28 U.S.C. §2284) with direct appeal to the Supreme Court (28 U.S.C. §1253), and a statutory duty to expedite.
- Instead of an automatic injunction: a statutory *presumption of irreparable harm* and a direction that, on a prima facie showing that a specified act (e.g., withholding, transferring, or reprogramming HTF funds; refusing to make payments the Act requires) has occurred, the court "shall" enter interim relief preserving the status quo pending decision. That follows the *Miller v. French* template: Congress sets the legal standard, the court finds the facts.
- Define "impair" by listing the prohibited acts.

### L-06 — Statutory entrenchment is ineffective — Major — High

**Text.** §6(a)(4), line 228: "No executive action may alter this Act absent statute." §6(e)(2): override "only by" two-thirds. §11(b), line 365: funds "shall be inviolate." §19(c), line 435: Congress may adjust "by joint resolution without reopening the entire Act." Finding §2(a)(6), line 26.

**Doctrine.** One legislature cannot bind its successors: *Fletcher v. Peck*, 10 U.S. 87 (1810) ("one legislature cannot abridge the powers of a succeeding legislature"). *Dorsey v. United States*, 567 U.S. 260 (2012), applies the same principle to Congress (exact wording VERIFY). Each House sets its own rules (Art. I §5 cl. 2). No vested right to continued statutory benefits: *Flemming v. Nestor*, 363 U.S. 603 (1960). Presentment fixes the only path for changing a statute: *Clinton v. City of New York*, 524 U.S. 417 (1998).

**Problem.** The bill's central promise is insulation from "political interference." A statute cannot deliver that against a later Congress. Any later Act passed by simple majorities and signed by the President can repeal the MAC, redirect the HTF, or change benefits, whatever this Act says. Supermajority and "findings" requirements for future congressional action are unenforceable. Against the executive, "null and void" restates existing law. §19(c) cannot limit what a later bill may contain or how either House amends it.

**Fix.** Say what is real. Durable protections that do work: (a) a permanent indefinite appropriation plus a dedicated revenue stream (L-30), which removes the annual appropriations lever; (b) off-budget status and exemption from sequestration and statutory PAYGO, stated expressly; (c) express anti-impoundment and anti-transfer language with a private right of action (L-05); (d) statutory fast-track procedures for the joint resolutions the Act contemplates. Real entrenchment requires a constitutional amendment, pursued separately (L-07). Remove language that implies otherwise, because it will be quoted against the bill's credibility.

---

## Q3. Embedded constitutional amendment (§11(b))

### L-07 — Amendment text in a bill has no legal effect — Major — High

**Text.** §11(b), line 365, headed "Proposed Constitutional Amendment," inside a bill whose enacting clause (line 7) is that of an ordinary statute.

**Doctrine.** Art. V: amendments are proposed by two-thirds of each House (by joint resolution) or by a convention called on application of two-thirds of the states, then ratified by three-fourths of the states. The President has no role: *Hollingsworth v. Virginia*, 3 U.S. 378 (1798).

**Problem.** A bill passed by simple majorities and signed by the President proposes nothing under Article V. The quoted text is inert; it does not even contain operative words ("Congress proposes…"). Including it also mixes two vehicles with different vote thresholds, and gives opponents an easy "drafters don't understand the process" line.

**Fix.** Delete §11(b) from the bill. Publish a companion joint resolution in standard form ("Resolved by the Senate and House of Representatives… (two-thirds of each House concurring therein), That the following article is proposed as an amendment…") with a ratification clause. If desired, add a non-binding sense-of-Congress sentence in the bill pointing to it. Do not make any provision of the Act contingent on ratification.

### L-08 — The amendment text is substantively unworkable — Major — Med

**Text.** "The funds of the Healthcare Trust Fund and Social Security Trust Fund shall be inviolate and used solely for their designated purposes. No law shall divert or borrow from these funds without ratification by three‑fourths of the states."

**Problem.**
- *"Borrow."* The Social Security trust funds are, by statute, invested in special-issue Treasury obligations (42 U.S.C. §401(d)). That is the Treasury borrowing from the funds. Read literally the amendment would outlaw the funds' own investment mechanism, or require 38 state ratifications to continue it. The HTF would have the same problem with its reserves.
- *"Ratification by three-fourths of the states"* creates a new kind of lawmaking: state ratification of ordinary federal statutes. No procedure is given (legislatures or conventions, time limit, rescission, who certifies). It is the Article V threshold applied to routine fiscal legislation.
- *"Designated purposes"* are whatever the current statute says. Congress could redefine the purposes by ordinary law and comply with the text. The clause therefore either freezes the statute as of ratification (unworkable for a health program) or constrains nothing.
- *"Social Security Trust Fund"* is not a legal entity; there are two (OASI and DI). The Medicare HI fund is being abolished by this Act. Naming the HTF in the Constitution constitutionalises a statutory creature that the same bill lets the MAC and Congress redefine.
- *Emergencies.* No exception for war, pandemic, or debt-limit crises.
- Under *Flemming v. Nestor*, beneficiaries have no property right in the funds today; the amendment does not create one, so who can enforce "inviolate" is unclear.
- Politically, pairing Social Security with a new health program in one amendment raises the ratification bar.

**Fix.** If an amendment is wanted, draft narrowly: dedicated revenues "shall be credited to" the fund and "shall be available without further appropriation only for" benefits and administration; permit investment in U.S. obligations expressly; give Congress power to enforce by appropriate legislation; drop state ratification of statutes in favour of a congressional supermajority (e.g., three-fifths of each House) to use fund assets for another purpose. Handle Social Security in a separate resolution.

---

## Q4. Taxing and commerce basis; Origination; what the bill actually amends

### L-09 — There is no operative tax law in the bill — Blocker — High

**Text.** §5(a)(1), lines 133–140: employer "marginal rates" keyed to AGI brackets ("Up to $200,000 AGI: 9.33% employer…"); employee rates "capped at 9.5% and may not fall below 5%" above 105% FPL. §5(a)(2), lines 142–145: SECA "mirror," "HHS and Treasury shall issue rules," 1.0% non-wage contribution. §5(a)(5), lines 153–155: Employer MOE "greater of 7.5% of payroll" or prior-year spend; "Credits avoid double‑payment."

**Doctrine.** Taxes are imposed by statute and construed strictly; an agency cannot supply a missing rate or base. The taxing power itself comfortably covers payroll taxes: *Steward Machine Co. v. Davis*, 301 U.S. 548 (1937); *Helvering v. Davis*, 301 U.S. 619 (1937).

**Problem.** The policy is constitutional; the text is not yet a tax.
- **No employee rate.** A cap (9.5%) and a floor (5%) are given, but no rate or schedule and no one is told to set it. If the Secretary is meant to choose, that is an uncabined delegation of the tax rate (L-12).
- **Employer rate keyed to "AGI."** AGI is a household, annual, return-level figure that includes non-wage income and a spouse's income. An employer does not know it and cannot withhold on it. The bracket base has to be wages paid by that employer (as with FICA and the Additional Medicare Tax, 26 U.S.C. §3101(b)(2)), with any household-level true-up done on the individual return. As written, the employer's liability depends on facts the employer cannot lawfully obtain.
- **"Individual/household," "105% of FPL"** — FPL depends on household size; payroll systems do not have it. Needs a return-based credit or refund mechanism.
- **Employer MOE vs. employer payroll contribution.** "Credits avoid double-payment" does not say which is credited against which, so the total employer rate is indeterminate (is it 9.33%, 9.33% + 7.5%, or the greater?). §7(a)(2)–(3) phases MOE in from 5.0%, contradicting "greater of 7.5%" in §5(a)(5)(A).
- **No code home.** Nothing amends the Internal Revenue Code (chapters 2, 21, 2A), so there is no definition of wages, employer, or employment; no deposit, return, assessment, refund, penalty, interest, lien, or limitations rules; no coordination with FICA exemptions (e.g., 26 U.S.C. §3121(b)); no instruction that Treasury/IRS collects. "Indexed to Core CPI" for a 1.0% *rate* (§5(a)(2)(C)) is meaningless; presumably the $400,000 threshold is what is meant.
- **Existing HI tax.** §5(a)(3)(A) "consolidates" the 2.9% HI tax into the HTF but does not say whether it continues in addition to the new contribution or is replaced by it.
- **Tax expenditure.** The exclusion for employer-provided health coverage (26 U.S.C. §106) and the employer mandate (26 U.S.C. §4980H) are untouched.

**Fix.** Add a revenue title that amends the IRC: new chapter (or new sections in chapters 2 and 21) imposing (i) an employer excise at stated rates on *wages paid* per employee per year in stated wage bands, (ii) an employee tax at a stated rate, with a refundable credit on the Form 1040 for households under 105% FPL, (iii) the SECA parallel, (iv) the 1% non-wage tax drafted as an add-on to 26 U.S.C. §1411, (v) the MOE as a separate excise with an explicit ordering rule, (vi) incorporation by reference of subtitle F procedure. For a model bill, a shorter route: state rates and bases precisely and add "The Secretary of the Treasury shall collect the contributions imposed by this section in the same manner as, and subject to the same provisions of subtitle F of the Internal Revenue Code of 1986 as, the taxes imposed by chapters 2 and 21 of such Code." Then flag in a drafter's note that legislative counsel must convert it to amendatory form.

### L-10 — Constitutional-basis clause relies only on the Commerce Clause — Minor — High

**Text.** §11(a), line 362: "This Act is enacted under the Commerce Clause." §2(a)(10), line 30. The second sentence asserts that "MAC and injunctions are administrative procedures… not delegations of legislative power."

**Doctrine.** *NFIB v. Sebelius*, 567 U.S. 519 (2012): the individual mandate failed under the Commerce Clause but was sustained as a tax; labels ("penalty," "contribution") do not control. The Medicaid expansion was held coercive under the Spending Clause.

**Problem.** Not fatal — courts ask whether Congress *has* the power, not which one it named. But the financing rests on the Taxing Clause, the benefits on the Spending Clause, and the Medicaid/state pieces are exactly where *NFIB* found limits. Reciting only commerce is a weak litigating posture. The self-serving sentence about the MAC and injunctions carries no weight with a court.

**Fix.** "This Act is enacted pursuant to the powers of Congress under article I, section 8 of the Constitution, including the powers to lay and collect taxes, to provide for the general welfare, to regulate commerce among the several States, and to make all laws necessary and proper…" Call the contributions taxes in the operative text. Delete the second sentence.

### L-11 — Origination Clause — Minor — High

**Doctrine.** Art. I §7 cl. 1. *United States v. Munoz-Flores*, 495 U.S. 385 (1990): the question is justiciable, but a statute that creates a particular program and raises money to support it is not a "Bill for raising Revenue." The ACA survived an Origination challenge in *Sissel v. HHS*, 760 F.3d 1 (D.C. Cir. 2014).

**Problem.** Low legal risk, and the program-specific-revenue rule likely covers this bill. But the enacting clause and model text do not designate a chamber, and a tax of this scale should not rely on the exception.

**Fix.** Present the model as an H.R. bill. Costs nothing.

### L-12 — Rate-setting discretion delegated to the Secretary — Minor — Med

**Text.** §5(g)(2), line 186: "automatic, temporary adjustments shall increase… payroll rates by up to 0.5 percentage points… and/or raise Employer MOE by up to 0.5 percentage points." §5(g)(3): Secretary "may reduce." §17(e), line 421. §5(a)(5)(B): "Small‑employer safe harbor may apply" by rule.

**Doctrine.** Delegations under the taxing power are judged by the ordinary intelligible-principle test: *Skinner v. Mid-America Pipeline Co.*, 490 U.S. 212 (1989); reaffirmed in *FCC v. Consumers' Research* (2025).

**Problem.** Probably constitutional, but "automatic" and "up to… and/or" are contradictory: someone chooses the amount and the mix, with no formula. "Temporary" has no end date. Three Justices dissented in *Consumers' Research*; an open-ended choice of tax rate is the kind of delegation most exposed if the doctrine tightens. The "subject to a joint resolution of disapproval" language is valid (it is a law) but has no fast-track procedure, so it is not a real check.

**Fix.** Make it a formula: "the rate under §X is increased by the lesser of 0.5 percentage points or the amount the Chief Actuary certifies is necessary to…," with a fixed allocation between payroll and MOE, a sunset, and CRA-style expedited procedures.

### L-13 — Automation Dividend Health Contribution — Major — Med

**Text.** §5(a)(5)(B), line 155: for layoffs "caused in material part by AI, automation, robotics, outsourcing, or offshoring," employer continues to remit employer contribution and MOE "for 5 years after separation," with exceptions.

**Doctrine.** Tax versus penalty is functional (*NFIB*). Commerce power reaches employers. Due process requires fair notice of what conduct triggers liability and some process for determining it.

**Problem.** Congress likely has power to impose this as a tax or as commerce regulation. The defects are operational and due-process:
- "Caused in material part" by automation is undefined and not objectively determinable; almost any layoff can be so characterised or denied. No one is assigned to decide, no procedure, no burden of proof, no appeal.
- A charge triggered by disfavoured conduct, measured per affected worker for five years, reads as a penalty. That affects which procedures apply and, if administratively assessed, raises the jury-trial issue in L-27.
- "Worker attains new coverage" is not a meaningful exception in a universal system — every worker has HTF coverage on day one. As written the exception either swallows the rule or never applies.
- "Insolvency or closure" by self-certification invites restructuring to avoid it.
- Offshoring surcharges may raise trade-agreement questions (not analysed here).

**Fix.** Use an objective trigger and a bright-line measure: e.g., a covered "mass layoff" (borrowing the WARN Act thresholds, 29 U.S.C. §2101) not followed by rehiring to X% of headcount within 12 months, with a per-worker excise for a fixed period; drop the causation test, or keep it only as an affirmative defence the employer may prove. Replace the "new coverage" exception with "new employment at ≥ N% of prior wage." Put it in the IRC with deficiency procedures.

### L-14 — The bill amends none of the statutes it depends on — Blocker — High

**Text.** §5(a)(3), lines 147–149 (HI tax and trust fund "consolidated"; Parts B and D general revenue "redirected"); §5(a)(4), line 151; §5(b), line 158 ("No other federal agency may pay for Essential Services outside the HTF"); §7(g) (cites 42 U.S.C. §1395w‑27 once, line 291); §10(c), lines 343–347; §10(e) and §21, titled "Conforming Amendments," which contain no amendments.

**Doctrine.** Repeals by implication are disfavoured; courts give effect to both statutes where possible. Existing entitlements remain enforceable until repealed.

**Problem.** I searched the text: the bill contains no "is amended," "is repealed," or "notwithstanding any other provision of law." The only U.S. Code citations are 5 U.S.C. §551 (definition), 28 U.S.C. §1498, IRC §223 (definition), and 42 U.S.C. §1395w‑27. Consequences:
- **Medicare (SSA title XVIII)** remains on the books: Part A entitlement, Part B/D premiums and enrolment, the HI and SMI trust fund provisions (42 U.S.C. §§1395i, 1395t), the payment systems that generate the "Medicare schedules" §5(c)(1) relies on, the Medicare Secondary Payer rules, and EMTALA's hook to Medicare provider agreements (42 U.S.C. §1395dd). What happens to Part B premiums is never stated ("with beneficiary protections maintained").
- **Medicaid and CHIP (titles XIX, XXI)**: the state-plan entitlement, FMAP, and benefits outside "Essential Services" are not addressed. Emergency Medicaid for non-qualified aliens (42 U.S.C. §1396b(v)) would vanish or persist — unclear which.
- **ACA**: exchanges, premium tax credits (26 U.S.C. §36B), employer mandate (§4980H), and the market rules in the PHSA are untouched. §4(b)(3) promises "refundable tax credits" for supplemental coverage with no Code provision.
- **HSAs**: §4(b)(5), line 105, says nothing "restricts new or existing HSAs." But under 26 U.S.C. §223(c)(1) only a person covered by a high-deductible health plan with no other disqualifying coverage may contribute. Once HDHPs for essential services are abolished and everyone has first-dollar HTF coverage, no one is HSA-eligible. The bill's HSA promise fails unless §223 is amended. (IRS guidance confirming the HDHP requirement is in the log.)
- **ERISA §514**: see L-22.
- **Tax-return data**: §3(7), line 51, and §6(a)(1) assume IRS income data flows to HHS and, via co-pay tiers, effectively to providers at the point of service. 26 U.S.C. §6103 prohibits disclosure without a specific statutory exception. None is enacted. Providers "collect co-pays" by income tier (§4(d)(6)), which reveals each patient's income band to the front desk.
- **PRWORA** alien-eligibility rules (8 U.S.C. §1611 et seq.): see L-23.
- **FEHB, TRICARE, VA, IHS**: "transition" language with no amendment to title 5, 10, 38, or 25.

**Fix.** For a model bill there are two honest options:
1. Add a title of amendments drafted by section (large, but it is the bill).
2. Add a general rule plus a directed-drafting clause: (a) "Notwithstanding any other provision of law, on and after the transition date for a program listed in subsection (b), no payment may be made under that program for an item or service that is an Essential Service, and entitlement to such item or service under that program is superseded by entitlement under this Act"; (b) list the programs and dates; (c) a specific amendment to IRC §223 and §6103 because those cannot be handled by a general clause; (d) a requirement that the Secretary and Treasury submit technical and conforming amendments within 180 days. Rename §10 and §21 — they are not conforming amendments.

---

## Q5. Federalism

### L-15 — Mandatory state payments to the HTF — Blocker — High

**Text.** §5(a)(4), line 151: "Federal and state Medicaid funding streams are redirected to the HTF on a maintenance‑of‑effort basis equal to pre‑Act levels, with state contributions indexed to Core CPI and adjusted for enrollment." §3(12), line 56. §10(c)(2), line 345 (state CHIP funding "become[s] part of Medicaid MOE to HTF"). §7(a)(3) ("complete Medicaid MOE transition for all states"). Contrast §16(c), line 411 ("for participating states").

**Doctrine.** Congress may not command states to legislate or administer a federal program: *New York v. United States*, 505 U.S. 144 (1992); *Printz v. United States*, 521 U.S. 898 (1997); *Murphy v. NCAA*, 584 U.S. 453 (2018). Congress may attach conditions to federal funds (*South Dakota v. Dole*, 483 U.S. 203 (1987)) but not coercively (*NFIB*).

**Problem.** "State Medicaid funding streams" are state tax revenues appropriated by state legislatures. A federal statute cannot "redirect" them. Requiring 50 legislatures to appropriate roughly their current Medicaid share to a federal fund, indefinitely, indexed, is a direct command to states in their sovereign capacity. It is also not a Spending Clause condition, because the bill ends the federal Medicaid funding that could carry a condition — there is nothing left to accept or decline. If the enforcement lever is some *other* federal grant, that runs into *Dole* relatedness and *NFIB* coercion. This pillar is a large share of the financing (state Medicaid spending is in the hundreds of billions per year), so the hole is fiscal as well as legal.

The nearest precedent is the Medicare Part D "clawback" (phased-down state contribution, 42 U.S.C. §1396u‑5(c)), under which states pay the federal government monthly. It is enforced by offset against federal Medicaid matching funds and is a term of an ongoing voluntary program. Five states asked the Supreme Court in 2006 to hear a Tenth Amendment challenge as an original action; the Court declined to take it, so the mechanism has never been tested on the merits (case caption and citation VERIFY). The bill's design removes the feature that makes the clawback defensible.

§16(c)'s "participating states" suggests an opt-in, which conflicts with §5(a)(4) and §7(a)(3) and is not developed anywhere.

**Fix.** Options, in order of legal safety:
1. *Federalise the cost.* Drop the state contribution and raise the federal financing to cover it. States get a windfall; some of it can be recaptured indirectly (e.g., reduce other federal grants prospectively by ordinary appropriation, which Congress may do).
2. *Keep a slimmed-down, voluntary federal–state program as the hook.* Retain a residual program (for example, non-HTF LTSS wraparound or public-health grants) with meaningful new federal money, and make the state contribution a condition of *that* program, sized so a state can realistically decline. Clear notice, related purpose, non-coercive amount.
3. *Opt-in with consequence.* A state that does not contribute keeps running its Medicaid program under existing law for its eligible population, and its residents' HTF transition is handled differently. Administratively ugly, but constitutional.
4. *Tax substitute.* A federal tax that falls on private parties, not states, calibrated to raise the equivalent. Must be geographically uniform (Art. I §8 cl. 1), so it cannot vary by state Medicaid history.

State and local governments *as employers* can be made to pay the payroll contribution like any other employer; that is not the problem.

### L-16 — Other direct commands to states — Minor — Med

**Text.** §10(d), line 350: "States shall coordinate WC medical benefits with the HTF." §8(a)(2), line 318: "license revocation" (licences are state-issued). §7(a)(1) "data pipelines (IRS, CMS, states)." §18(a) "State and HHS shall negotiate" (probably means the State Department).

**Problem.** Same doctrine as L-15, smaller stakes. Congress cannot order state agencies to coordinate or state boards to revoke licences.

**Fix.** Regulate the private actors directly: "A workers' compensation carrier or self-insured employer shall reimburse the HTF…" (valid preemption under *Murphy*). Replace licence revocation with federal exclusion from HTF participation, as in 42 U.S.C. §1320a‑7, plus referral to the state board. Write "the Secretary of State."

### L-17 — Preemption clause, including reproductive-health preemption — Major — Med

**Text.** §10(a), line 338: preempts "state laws that conflict with HTF operations… including state insurance mandates, provider regulations, or benefit standards that duplicate or hinder federal uniformity in Essential Services. State restrictions that impede access to the essential reproductive and sexual health services referenced in Section 3(2) are preempted as applied to HTF‑covered services." §3(2), line 46. §5(l)(5) (states may exceed access standards).

**Doctrine.** A preemption provision must be best read as regulating private actors, not as a command to states: *Murphy*. Abortion regulation was returned to the political branches by *Dobbs v. Jackson Women's Health Organization*, 597 U.S. 215 (2022) (cite VERIFY — search did not return the reporter page); *Dobbs* did not decide the scope of Congress's power. Whether a federal health statute (EMTALA) overrides a state abortion ban reached the Court in *Moyle v. United States* (2024) and was dismissed without a merits ruling. McCarran-Ferguson Act, 15 U.S.C. §1012(b): federal law does not displace state insurance regulation unless it "specifically relates to the business of insurance."

**Problem.**
- "Provider regulations… that hinder federal uniformity" is broad enough to reach state licensure, scope-of-practice, malpractice, and facility law. That is presumably unintended and will be read narrowly or attacked as vague.
- The reproductive clause is framed as a prohibition on state laws ("State restrictions… are preempted"), not as a federal right or rule for private parties. Under *Murphy* the safer form is a federal entitlement in beneficiaries and a federal authorisation in providers, with contrary state law displaced by ordinary conflict preemption.
- §3(2) lists "management of pregnancy complications and other pregnancy‑related care" and never says whether abortion is covered. That ambiguity will be resolved against coverage in hostile jurisdictions, and it matters for the Hyde Amendment, which is an annual appropriations rider on Labor-HHS funds; whether it reaches a permanently appropriated HTF depends on drafting that does not exist yet (L-30).
- Federal power to pay for a service as a spending program is solid. Federal power to immunise a provider from a state *criminal* prohibition for performing that service is the contested question after *Dobbs*; it would rest on the Commerce Clause and on Supremacy Clause conflict with a federal entitlement. Expect immediate litigation; outcome uncertain. I would not rate this higher than even odds in the current Court.
- No McCarran-Ferguson statement, and the supplemental-plan rules in §4(b)(6)–(7) directly regulate insurance.
- §5(l)(5) and §10(a) pull in opposite directions without a rule for telling "higher standard" from "hindering uniformity."

**Fix.** Rewrite §10(a) as: (1) express preemption of state laws that regulate the *payment for or coverage of* Essential Services, or that prohibit a qualified provider from furnishing a covered Essential Service to an eligible individual in accordance with this Act; (2) savings clause for state licensure, scope of practice, malpractice, facility safety, and public-health law of general applicability; (3) "This Act specifically relates to the business of insurance within the meaning of 15 U.S.C. §1012(b)"; (4) a clear statement of whether abortion services are Essential Services and on what terms; (5) severability specific to this clause so its loss does not affect the rest.

### L-18 — Dynamic incorporation of private clinical guidance — Minor — Med

**Text.** §3(2), line 46: services "implemented consistent with USPSTF A/B recommendations and ACOG clinical guidance."

**Problem.** USPSTF is a federal body whose appointment structure was upheld in *Braidwood* (2025). ACOG is a private professional society. Making federal coverage track whatever ACOG says in future is a private-delegation target (*Carter Coal*) and gives a private body control of federal spending.

**Fix.** "…taking into account guidance of recognised professional societies, as adopted by the Secretary by rule." Or fix the reference to guidance in effect on the date of enactment.

---

## Q6. Providers, insurers, drug makers, ERISA

### L-19 — Provider participation mandate — Major — Med

**Text.** §6(a)(2), line 226: any provider that is Medicare-certified or receives federal funds "shall participate in the HTF"; non-participation "renders the entity ineligible for such federal funds." §6(b), line 233: HTF payment is payment in full; balance billing prohibited. §4(b)(1), line 101: HTF "replac[es] private insurance" for Essential Services. §5(c)(1): rates at 100% of Medicare.

**Doctrine.** The *NFIB* coercion doctrine protects states, not private grantees; conditions on private recipients are generally valid. Courts reject provider takings challenges to Medicare/Medicaid rates on the ground that participation is voluntary: *Garelick v. Sullivan*, 987 F.2d 913 (2d Cir. 1993); *Whitney v. Heckler*, 780 F.2d 963 (11th Cir. 1986). Regulatory takings: *Penn Central Transportation Co. v. New York City*, 438 U.S. 104 (1978).

**Problem.**
- The condition is circular once Medicare and Medicaid are absorbed: there is no "Medicare-certified" status after transition. What remains is "any federal funds," including research grants and GME. Conditioning an NIH grant on a hospital's acceptance of HTF payment terms raises a germaneness question, though not a strong one for private parties.
- The voluntariness rationale behind *Garelick* assumes a private market the provider can retreat to. Here the HTF is the only lawful insurer for essential services, private insurance for them is prohibited, and rates are capped near Medicare levels, which for many hospitals are below reported cost. A provider's only exit is cash-pay patients. Courts would probably still call that voluntary, but the argument is materially weaker than under current law, and a confiscatory-rate claim becomes plausible for hospitals with EMTALA-type duties to treat.
- The bill never says whether a non-participating provider may contract privately with a patient for an Essential Service. §6(b) bans balance billing "for HTF-covered services"; §4(b)(2) says insurers "may not deny or delay." If private contracting is banned, the takings and liberty claims strengthen; if allowed, the bill should say so.
- No rate-setting procedure, no cost-based exception, no appeal for a provider whose global budget is inadequate (§5(d)).

**Fix.** (a) Add an express private-contracting opt-out modelled on 42 U.S.C. §1395a(b) (provider may opt out entirely and contract privately with informed patient consent; no HTF payment). That preserves the voluntariness defence at little policy cost. (b) Rewrite the condition as an HTF participation agreement, not a condition on unrelated grants. (c) Add a rate-adequacy standard and an exceptions/appeals process, with APA review. (d) Preserve Tucker Act remedies; do not strip jurisdiction.

### L-20 — Insurer phase-out — Minor — Med

**Text.** §7(a)(4), line 256: "Phase‑out private insurance for Essential Services" in Years 2–5. §4(b)(6)–(7) (supplemental plans must be guaranteed-issue, community-rated). §7(g) and §10(c)(4) (Medicare Advantage non-renewal).

**Doctrine.** The Contracts Clause binds states only. Federal economic legislation is reviewed for rationality under the Fifth Amendment. Regulatory takings under *Penn Central* look at economic impact, investment-backed expectations, and the character of the action.

**Problem.** A prospective prohibition on selling a product, with a multi-year transition, in a heavily regulated industry, is very unlikely to be a compensable taking; loss of future business is generally not property. Non-renewal of annual Medicare Advantage contracts is not a breach. Risk rises only if the Act cuts off in-force contracts mid-term or strands specific assets. Litigation is certain; success is unlikely. Trade and investment-treaty claims by foreign-owned insurers are possible and not analysed here.

**Fix.** State that in-force policies run to the end of their term; keep the phase-in; include findings on the public purpose; do not bar Court of Federal Claims jurisdiction. Mandated minimum benefits for *supplemental* plans (§4(b)(6)) are ordinary insurance regulation.

### L-21 — Compulsory licensing and interim price-setting — Major — Med

**Text.** §6(d), line 241: if a manufacturer "refuses to offer reasonable terms," the Secretary may "authorize public manufacturing," "suspend or narrow exclusivity through compulsory licensing consistent with federal law (including Bayh‑Dole march‑in authority and 28 U.S.C. § 1498)," and "set interim fair pricing."

**Problem.**
- 28 U.S.C. §1498 lets the government use a patented invention and pay "reasonable and entire compensation" in the Court of Federal Claims. That works, and is the right hook for government or contractor manufacturing.
- Bayh-Dole march-in (35 U.S.C. §203) reaches only federally funded inventions and has statutory triggers; price alone has not been treated by NIH as a trigger. "Consistent with federal law" therefore adds no new power, and "suspend exclusivity" beyond those two statutes has no legal basis in the bill. If it is meant to create new power to void patent or FDA exclusivity without compensation, that is a taking.
- "Refuses to offer reasonable terms" has no standard; "notice and hearing" has no procedure.
- "Interim fair pricing" imposed on a seller who is not free to walk away is a price control and raises takings and due-process claims. The Medicare negotiation program has so far survived similar challenges in the courts of appeals largely because manufacturers can withdraw from the federal programs (specific case citations VERIFY — not searched). An HTF that is the *only* purchaser weakens that defence in the same way as L-19.
- International reference pricing (§5(h)(2)) and TRIPS Article 31 conditions are outside this review.

**Fix.** Anchor in §1498 expressly with a statutory compensation formula (e.g., risk-adjusted R&D cost plus reasonable return); define "reasonable terms" and the hearing procedure; make "interim pricing" the price the HTF *will pay* (a purchaser's offer), not a price the manufacturer must accept, while preserving the manufacturer's right to decline to sell and the government's §1498 right to manufacture.

### L-22 — "ERISA preemption sunset" — Major — High

**Text.** §10(e)(2), line 354: "To the extent ERISA previously preempted state regulation of employer health benefits, such preemption is sunset with respect to Essential Services." §21(a)(2), line 454: "ERISA §514 preemption is inapplicable to Essential Services to the extent inconsistent with this Act." §10(e)(1)/(3) and §21(a)(1)/(3) restate each other with different wording.

**Doctrine.** ERISA §514 (29 U.S.C. §1144) preempts state laws that "relate to" employee benefit plans; e.g., *Gobeille v. Liberty Mutual Insurance Co.*, 577 U.S. 312 (2016).

**Problem.**
- Removing ERISA preemption *exposes* employer plans to fifty states' regulation. The bill's stated aim (§2(a)(9), line 29) is the opposite: national uniformity. And §10(a) simultaneously preempts state law on Essential Services. The two provisions cancel or conflict.
- Since plans are forbidden to cover Essential Services at all, there is nothing for the sunset to act on. It is either a nullity or a source of mischief (e.g., a state arguing it may now regulate self-funded supplemental plans because they "relate to" essential services).
- The duplicated sections differ ("shall transition… and may continue" vs "may continue"), which invites argument about which controls.
- Not addressed: collectively bargained plans and Taft-Hartley funds mid-contract; retiree health promises and VEBAs; governmental and church plans (outside ERISA, so the prohibition in §10(e)(1) does not reach them at all); COBRA; what counts as "duplicative" (wraparound cost-sharing coverage that pays HTF co-pays?).

**Fix.** Delete the "sunset." Merge §10(e) and §21(a) into one section that (1) prohibits *any* person — insurer, ERISA plan, governmental plan, church plan — from offering coverage that duplicates Essential Services after the transition date; (2) states that ERISA, including §514, continues to apply to supplemental benefits; (3) defines "duplicative" and says whether co-pay wraparound is permitted; (4) provides a transition rule for collective bargaining agreements and retiree obligations in force on enactment; (5) is written as an amendment to ERISA.

---

## Q7. Eligibility and immigration

### L-23 — Definitions leave a gap; interplay with existing law is unaddressed — Major — High

**Text.** §4(a), line 98: "Every U.S. citizen and Lawful Resident shall be eligible." §3(5), line 49: Lawful Resident = "lawfully present… under federal immigration law and meets residency standards defined by HHS." §3(6), line 50: Visitor = anyone "not a Lawful Resident or citizen." §4(a) also requires "immediate coverage for emergencies, pregnancy‑related care, and communicable‑disease control." §8(a)(4), line 320: missed co-pays "by citizens, Lawful Residents, or ITIN filers."

**Doctrine.** Congress has wide latitude to draw alienage lines in federal benefit programs: *Mathews v. Diaz*, 426 U.S. 67 (1976) (challenge to a five-year residence condition for Medicare Part B; the search confirmed the case and question but not the holding text — my understanding is the condition was upheld; VERIFY). *Plyler v. Doe*, 457 U.S. 202 (1982), limits *states* under the Fourteenth Amendment in the K-12 context and does not control a federal benefit.

**Problem.** The constitutional risk of excluding undocumented residents is low. The drafting risk is high:
- **"Visitor" is a residual category.** It captures long-term undocumented residents, and also lawfully present people who do not yet meet HHS "residency standards," and arguably citizens' newly arrived family members. All are billed at Medicare + 20%. Most cannot pay; the cost lands on providers, who under §6(b) and global budgets have no way to recover it. Current law's backstops (emergency Medicaid, DSH payments) disappear with Medicaid (L-14).
- **"Lawfully present" is undefined.** Existing law uses several different definitions (PRWORA "qualified alien," 8 U.S.C. §1641; ACA "lawfully present"). DACA recipients, asylum applicants, TPS holders, and parolees fall on different sides depending on which is used. PRWORA's bar on "Federal public benefits" for non-qualified aliens (8 U.S.C. §1611) and five-year waiting period (8 U.S.C. §1613) are not mentioned; whether this Act overrides them is left to implication.
- **"Immediate coverage for emergencies…"** does not say for whom. If it means everyone physically present, it conflicts with visitor billing. If it means only eligible persons, it is redundant.
- **ITIN filers** appear only in §8(a)(4). The reference implies they owe co-pays, hence are covered, which contradicts §4(a).
- **Citizens abroad** are "eligible" with no residency condition; **citizens returning** have no waiting rule; the anti-medical-tourism instruction applies only via HHS residency standards that §4(a) does not attach to citizens.
- **Contributors without coverage.** Payroll contributions apply to "all wages" (§5(a)(1)(C)), so undocumented and non-resident workers pay in and get nothing. That is lawful (it is true of Social Security now) but should be a conscious choice.
- **EMTALA** duties are tied to Medicare provider agreements; the hook must be re-attached to HTF participation or emergency-screening obligations lapse.

**Fix.** Define three statutory classes: (1) *Covered individual* — citizens and nationals residing in the U.S., and aliens in listed immigration categories (enumerate them or cross-reference one existing definition) who meet a stated residence test; (2) *Emergency-covered individual* — any person physically present, for emergency, labour and delivery, and communicable-disease services, paid by the HTF with no billing to the provider; (3) *Visitor* — short-term non-immigrants, billed. Say expressly how the Act relates to 8 U.S.C. §§1611–1613 ("Notwithstanding…" or "subject to…"). Re-enact EMTALA's duty as an HTF participation term. Decide the ITIN-filer question on purpose.

### L-24 — Visitor billing; contributions from the uncovered; treaties — Minor — Med

**Text.** §4(c), line 111: visitors billed at Medicare rates "plus 20% administrative fee; international collection agreements may be used." §5(a)(1)(C). §18(a).

**Problem.** Charging non-residents more is lawful. Gaps: who bills (provider or HTF) and who bears bad debt; whether the provider is paid by the HTF up front; interaction with travel insurance, which would be "private insurance for Essential Services"; payroll contributions for workers exempt from FICA today under totalization agreements (42 U.S.C. §433), student/exchange-visitor exemptions (26 U.S.C. §3121(b)(19)), and diplomatic immunities — none carried over because the tax is not in the Code (L-09). "International collection agreements" need the State Department and, if binding, treaty or executive-agreement authority.

**Fix.** HTF pays the provider and owns the receivable; exempt visitor/travel medical insurance from the duplicative-coverage ban; incorporate FICA's exemptions by reference; give the Secretary of State the negotiation role.

### L-25 — District of Columbia and territories — Major — High

**Text.** §6(e)(1), line 244: "Two physicians per state (100 total)." §3(4), line 48: providers "in the United States." §4(a). No definition of "State" or "United States."

**Problem.** DC, Puerto Rico, Guam, USVI, American Samoa, and CNMI hold roughly four million U.S. citizens and nationals. They are citizens "eligible" under §4(a), but nothing says whether providers there are "in the United States," whether the payroll contribution applies (FICA does apply in the territories; federal income tax mostly does not, which breaks AGI-based co-pay tiers), how territorial Medicaid (capped block grants) converts to MOE, or whether they have MAC seats. The "100 total" figure excludes all of them. Tribal governments and IHS-eligible individuals are addressed only by "may opt to integrate" (§4(b)(4)), without reference to the federal trust responsibility.

**Fix.** Define "State" and "United States" to include DC and the territories (or state the exclusion and the alternative arrangement); add MAC seats; specify an income-determination method where there is no federal return; add a tribal consultation and savings clause.

---

## Q8. Penalties

### L-26 — Criminal provisions are not drafted as a criminal statute — Major — High

**Text.** §8(a), lines 317–320: "Fraud includes intentional deception or omission in claims, service provision, or co‑pay collection that causes improper HTF payments." Provider fraud: "Fines up to $2.5M and ≥180 days imprisonment for the first occurrence; up to $5M and ≥1 year imprisonment plus license revocation for the second; enhanced penalties thereafter." Patient fraud: fines up to $250k (first), $500k and ≥90 days (second), $1M and ≥1 year (subsequent). §8(c): "OIG enforces."

**Doctrine.** Due process requires a criminal statute to define the offence and the penalty with fair notice. Imprisonment requires prosecution by the Department of Justice in an Article III court with indictment (for felonies) and jury trial. Eighth Amendment proportionality review of prison terms is extremely deferential: *Harmelin v. Michigan*, 501 U.S. 957 (1991) (mandatory life without parole for drug possession upheld; controlling opinion forbids only "grossly disproportionate" sentences). Fines are tested for gross disproportionality: *United States v. Bajakajian*, 524 U.S. 321 (1998).

**Problem.** The Eighth Amendment is not the main risk. A 180-day mandatory minimum for intentional fraud would survive *Harmelin* easily, and "up to" fines are facially valid; excessiveness is litigated case by case. The real defects:
- **No offence is defined.** "Includes" is not a definition. No "whoever knowingly and willfully…" clause, no materiality, no statement that it is a crime, no classification (felony/misdemeanour).
- **Minimums with no maximums.** "≥180 days" and "≥1 year" set floors and no ceiling. A statute authorising imprisonment of unspecified maximum length is defective.
- **"Enhanced penalties thereafter"** specifies no penalty. Unenforceable.
- **"Occurrence."** Is it a claim, a scheme, a conviction? With per-claim counting, a single billing error pattern is thousands of occurrences.
- **"Omission"** by a patient (e.g., not reporting an income change that moves a co-pay tier) carries exposure to a $250,000 fine. That is where as-applied Excessive Fines and proportionality arguments would have force, and it is a political liability.
- **OIG cannot imprison anyone.** Enforcement of criminal provisions belongs to DOJ.
- **Licence revocation** is a state function (L-16).
- **Redundancy.** 18 U.S.C. §1347 (health care fraud, up to 10 years), §1035, §287, and the Anti-Kickback Statute (42 U.S.C. §1320a‑7b) would already apply to a federally funded HTF. A second, vaguer offence with mandatory minimums adds risk, not coverage.

**Fix.** Either (a) delete the new crimes and state that the HTF is a "health care benefit program" (18 U.S.C. §24(b)) and a "Federal health care program" (42 U.S.C. §1320a‑7b(f)) for all purposes, which imports the existing, court-tested regime; or (b) draft a proper offence: "Whoever knowingly and willfully executes a scheme to defraud the HTF… shall be fined under title 18, imprisoned not more than X years, or both," with any mandatory minimum stated alongside a maximum, a de minimis threshold, and patient conduct limited to knowing misrepresentation of identity or eligibility. Drop mandatory minimums for first offences; they are not needed and draw opposition.

### L-27 — Civil penalties: no procedure; jury-trial problem — Major — Med

**Text.** §8(c), line 326: "negligent violations may incur civil penalties up to $500k per incident." §6(b) (balance billing: "civil penalties, restitution"); §6(c)(3) ($100,000 per violation); §5(l)(4) ($100,000 per instance); §17(c) ($100,000/day); §5(a)(5)(B) ("penalties under Section 8").

**Doctrine.** *SEC v. Jarkesy*, 603 U.S. 109 (2024): when an agency seeks civil penalties for fraud-type conduct, the Seventh Amendment entitles the defendant to a jury trial in an Article III court. The holding was framed around securities fraud; how far it reaches other in-house penalty schemes is unsettled. Excessive Fines Clause applies to punitive civil penalties (*Bajakajian*).

**Problem.**
- None of these provisions says who assesses, by what procedure, with what review. Read with "OIG enforces," they contemplate administrative imposition. After *Jarkesy*, agency-imposed penalties for fraud and probably for negligence-type wrongs (which have common-law analogues) are exposed.
- "Negligent violations" of what? No conduct is specified. $500,000 "per incident" for negligence, with no scaling to harm, is the profile that draws Excessive Fines challenges.
- $100,000 per day for failing to post a machine-readable rate file (§17(c)) is roughly 300 times the current hospital price-transparency penalty scale for small hospitals; proportionality is arguable.
- §5(c)(2) indexes all penalties to Core CPI, fine, but there is no base year.

**Fix.** Route penalties through the existing Civil Monetary Penalties Law procedure (42 U.S.C. §1320a‑7a) *and* give the respondent an election to have the matter tried de novo in district court with a jury (that election cures most of the *Jarkesy* exposure). Or make all penalties recoverable only in a civil action by the Attorney General. Define each violation; tie amounts to a multiple of the improper payment or a per-day cap scaled by entity size; specify mitigating factors.

### L-28 — $1M penalty "per violation" on the Secretary — Minor — High

**Text.** §6(a)(3), line 227: "Civil penalties up to $1,000,000 per violation apply."

**Problem.** Against whom, payable to whom, enforced by whom? If against the United States or HHS, the government pays itself. If against the Secretary personally, it is a personal fine on a Cabinet officer for an official act, with no enforcer: the Attorney General will not sue a colleague at the President's direction, and no private right of action is given. The ordinary remedy for ultra vires action is to set it aside. Functionally dead text; also invites a separation-of-powers objection as an attempt to coerce an executive officer outside impeachment and removal.

**Fix.** Delete. Rely on APA vacatur plus the cause of action in L-05. If personal accountability is wanted, the Antideficiency Act model (31 U.S.C. §§1349–1350: administrative discipline and criminal penalties for knowing, wilful violations of spending limits) is the existing template; apply it to unlawful HTF transfers.

### L-29 — Five-year limitations period — Minor — High

**Text.** §8(c): "OIG enforces with a five‑year statute of limitations."

**Problem.** Five years matches the general federal criminal period (18 U.S.C. §3282) and the general civil-penalty period (28 U.S.C. §2462), but it is *shorter* than the False Claims Act (six years, extendable to ten: 31 U.S.C. §3731(b)) and the CMPL (six years). If read to govern all HTF fraud enforcement, it cuts back existing tools. It also does not say when the clock starts. Nothing states whether the False Claims Act and its qui tam provisions apply to HTF claims; they should, and are the government's main recovery tool.

**Fix.** "Nothing in this Act limits the application of sections 3729–3733 of title 31, section 1128A of the Social Security Act, or title 18 to claims on the HTF." Delete the stand-alone five-year rule, or confine it to the new penalties and state the accrual date.

---

## Q9. Other structural problems

### L-30 — The HTF is never created and nothing is appropriated — Blocker — High

**Text.** §3(1), line 45, *defines* the HTF as "a dedicated federal fund administered by HHS." §2(b)(1) states a purpose to establish it. §7(a)(1): "Year 1. Establish HTF." §7(f)(1), line 286: Treasury "shall transfer the full balance" of the HI Trust Fund. §7(f)(2), line 287: "There is hereby authorized to be appropriated… not to exceed $50,000,000,000."

**Doctrine.** Art. I §9 cl. 7: no money drawn from the Treasury but in consequence of appropriations made by law. *OPM v. Richmond*, 496 U.S. 414 (1990). An appropriation must identify a source of public money and authorise its expenditure for designated purposes: *CFPB v. Community Financial Services Association*, 601 U.S. 416 (2024). Antideficiency Act, 31 U.S.C. §1341.

**Problem.** No section says "There is hereby created on the books of the Treasury a trust fund…," and no section appropriates the contributions to it or makes amounts in it available for payments. An *authorisation* of appropriations ($50B) is not an appropriation. Compare the Medicare HI provision, 42 U.S.C. §1395i(a), which both creates the fund and appropriates to it amounts equivalent to the HI taxes. As drafted:
- Contributions collected would sit in the general fund.
- HHS would have no legal authority to pay a single claim; doing so would violate the Antideficiency Act.
- The whole system would depend on annual appropriations — the exact political exposure the bill is designed to avoid.
- No managing trustee, no board of trustees, no investment authority, no annual trustees' report, no actuarial office, no rule for interest. "Repaid to the General Fund… with interest" (§7(f)(2)) has no mechanism.
- Budget status (on- or off-budget, sequestration, statutory PAYGO) is unstated.
- The carve-outs expressed as percentages of outlays (CHEF 2–4%, innovation 1%, surge fund 2% of revenues, worker transition 0.2%, HMCB credits 0.2%, admin 7%) are not appropriated either, and together pre-commit a significant share of outlays.

**Fix.** Add a section modelled on 42 U.S.C. §1395i and §401:
1. "There is hereby created on the books of the Treasury of the United States a trust fund to be known as the Healthcare Trust Fund…"
2. "There are hereby appropriated to the Trust Fund, for fiscal year 20XX and each fiscal year thereafter, out of any moneys in the Treasury not otherwise appropriated, amounts equivalent to 100 percent of [the taxes imposed by §…], [the general-revenue amounts described in §…]…" with monthly transfers on Treasury estimates and later true-up.
3. "Amounts in the Trust Fund shall be available, without further appropriation and without fiscal year limitation, for [benefit payments and administrative expenses not exceeding 7 percent]."
4. Managing Trustee (Treasury), Board of Trustees, investment in special-issue obligations, annual report, Chief Actuary.
5. Budget treatment clause.
6. Convert the $50B to an actual appropriation or a repayable advance (as in 42 U.S.C. §1395i's original advance provisions).

### L-31 — No insolvency rule; "shall pay" may bind the Treasury anyway — Major — Med

**Text.** §5(g)(1)–(4), lines 185–188 (triggers cap increases at 0.5 points); §7(f); §14(d) (surge fund); §6(b) (HTF payment is payment in full); §7(d)(1).

**Doctrine.** *Maine Community Health Options v. United States*, 590 U.S. 296 (2020): a statute stating the government "shall pay" created an obligation enforceable for damages in the Court of Federal Claims even though Congress had not appropriated funds for it.

**Problem.** The bill has no borrowing authority, no general-fund backstop, and automatic adjusters capped at 0.5 points. If receipts fall short (recession, cost overrun, the state MOE pillar failing per L-15), the bill does not say what happens. Two readings, both bad: (a) the HTF simply cannot pay, and providers who are barred from billing anyone else go unpaid; or (b) the Act's mandatory payment language creates obligations that providers can enforce against the United States in the Court of Federal Claims, making the general fund the unlimited backstop the bill says it does not have. The proposed amendment in §11(b) would, by barring "borrow[ing]," make short-term cash management harder still.

**Fix.** Choose and state the rule: (i) limited Treasury borrowing authority with mandatory repayment (as the Unemployment Trust Fund has), plus a statement that HTF obligations are obligations of the United States; or (ii) an express "payments limited to amounts available in the Trust Fund" clause with a statutory pro-rata rule and priority order — which protects the Treasury but must be explicit to defeat a *Maine Community* claim. Uncap or widen the automatic adjusters, or add a fast-track fiscal-correction bill procedure.

### L-32 — CBO estimate as a binding phase gate — Major — Med

**Text.** §7(a)(5), line 257: "the Secretary shall obtain: (A) a CBO cost estimate showing no increase in the unified federal deficit… and (B) an independent actuarial certification." §17(e), line 421: if certifications "are not met, the relevant phase is delayed 12 months." §17(a): CBO and JEC "shall report annually." §8(b): "HHS must implement [GAO] recommendations within 180 days or explain."

**Doctrine.** *Bowsher v. Synar*, 478 U.S. 714 (1986): Congress may not vest execution of the laws in an officer answerable to Congress. *Chadha* for the same principle from the other direction.

**Problem.** CBO is a legislative-branch agency. The Secretary has no authority to "obtain" an estimate from it, and CBO's statutory clients are congressional committees (2 U.S.C. §602). More seriously, making a CBO estimate the legal trigger that determines whether a statutory phase takes effect gives a congressional agent a role in executing the law, which is the *Bowsher* problem. A court could sever the trigger (leaving phases un-gated) or find the phases never validly triggered. The standard is also unworkable: "no increase in the unified federal deficit over the budget window *attributable to the phase*" asks for a counterfactual estimate of one phase in isolation, and "independent actuarial certification" names no certifier. The GAO provision is fine because of "or explain."

**Fix.** Make the binding certification an executive one: the CMS/HTF Chief Actuary certifies actuarial balance under a defined test; OMB certifies budgetary effect. Keep CBO and GAO as *reporting* inputs Congress may request from its own agencies ("Congress requests that…" or direct them in their organic statutes). Delay then follows from the executive certification, with the joint-resolution track available to Congress.

### L-33 — Byrd rule, reconciliation, scoring — Minor — High

**Finding.** The Byrd rule (2 U.S.C. §644) applies only to reconciliation bills. It is irrelevant unless sponsors try to pass this through reconciliation to avoid the 60-vote cloture threshold. If they did, most of the bill would be stricken as extraneous: the MAC, preemption, penalties, judicial-review provisions, ERISA changes, and eligibility rules are not budgetary, or their budgetary effect is "merely incidental." Reconciliation also cannot change Social Security title II (2 U.S.C. §641(g); section heading confirmed, operative text VERIFY); this bill does not touch title II except through the inert §11(b). So: plan for regular order and 60 Senate votes. Other budget points: the bill would be scored by CBO/JCT as an enormous increase in both outlays and revenues; it needs an express statutory-PAYGO and sequestration treatment (L-30); §7(a)(5)'s deficit-neutrality test will be read against whatever baseline CBO uses, which the bill does not specify. The bill's own findings (§2(a)(1), "$30 billion annually") are thin support for the §7(a)(6) savings milestones of $150B+; that is a credibility point, not a legal one.

**Fix.** None needed beyond L-30 and L-32. Do not design around reconciliation.

### L-34 — Effective date stale and inconsistent; "Plan Year" undefined — Major — High

**Text.** §12, line 370: "takes effect 180 days after enactment. Funding mechanisms and co‑pay rules begin in FY 2027." §7(a) uses "Year 1…5"; elsewhere "Plan Year 1–11." §3(2): "covered under Medicare as of 2026."

**Problem.** FY 2027 began on 1 October 2026 and is under way as of this review. A bill enacted now would impose contributions from a date before its own effective date, and before the HTF, NHP, or IRS systems exist (those are "Year 1" tasks). Co-pay rules "begin in FY 2027" before there is any HTF coverage to which a co-pay could attach (coverage phases in over Years 2–5). "Year," "Plan Year," and fiscal year are used interchangeably and none is defined, so every deadline in §5(d), §7, §10(c), and §14(e) is indeterminate. Collecting the full new contribution while employers are still paying premiums during the transition is a double charge the "credits avoid double-payment" clause does not resolve.

**Fix.** Define "Plan Year 1" as the first calendar year beginning at least N months after enactment. Key every date to it. Start contributions and co-pays when corresponding coverage starts, phased with §7(a). Replace "as of 2026" with "as of the date of enactment."

### L-35 — Broken cross-references and numbering — Minor — High

| Location | Says | Should be |
|---|---|---|
| §3(24), line 68 | CHEF "established in Section 13(e)" | §14(e) |
| §3(25), line 69; §7(g)(2)(C), line 293 | QIP / primary care team under "Section 5(k)" | §5(k) exists for QIP, but 7(g)(2)(C) cites it for primary-care assignment, which it does not cover |
| §3(29), line 73 | NHP "described in Section 5(j)(2)" | no §5(j) exists; text is at §5(i)(2). §5 skips from (i) to (k) |
| §3(40), line 84 | OMB standards "cited in Section 5(j)" | §5(i)(2) |
| §3(38), line 82 | PCAB "established by Section 18(d)" | §19(d) |
| §7(c), line 273 | "CBO and JEC reporting under Section 16(a)" | §17(a) |
| line 259 | heading "(a)(6)" as a stand-alone subsection | should be §7(a)(6) inside (a) |
| §7(a)(6)(E), line 265 | "step‑down of the growth cap under Section 5(d)(1)(D)" | (D) is the terminal phase; meaning unclear |
| §4(d)(8), line 121 | "HHS Ombuds Office" | only a *Transition* Ombuds Office is created (§7(e)) |
| §5(d)(1)(A), line 166 | growth cap for "Plan Years 1–2" | global budgets begin "plan year 2" |
| §7(a)(2)–(3) vs §5(a)(5)(A) | MOE 5.0% → 6.25% → 7.5% | "greater of 7.5% of payroll" from the start |
| §4(d)(1), line 114 | "$0… except" followed by a list covering most services | the "$0" label is misleading; also income tiers at $75k individual / $150k household with no rule for which applies |
| §4(e) heading, line 123 | "Telemedicine Parity" | text pays 80% of in-person rates |
| §14(e)(2) vs §5(g)(3) | CHEF funded "only if" reserves meet a threshold defined as a condition for rate *reduction* | define the reserve threshold once |

In a statute these are not cosmetic; a court applies the text as written.

### L-36 — Severability — Minor — Med

**Text.** §9, line 331: "If any provision is held invalid, the remainder shall remain in effect. Co‑pay provisions are severable; if invalidated, default to $0 co‑pays for all until Congress acts."

**Problem.** A general severability clause is normal. Here it can produce bad results: if the financing provisions (or the state MOE) fall and benefits survive, the Act becomes an unfunded entitlement; if the MAC falls, §6(a)(3) still requires "MAC approval" for any change, freezing the program. The $0 fallback is a valid legislative choice.

**Fix.** Add targeted fallbacks: (a) if any MAC provision is invalid, MAC functions become advisory and the Secretary acts by rule; (b) if a financing pillar is invalid, an automatic alternative rate applies or the affected phase is suspended; (c) if the override/joint-resolution mechanism is invalid, the remainder of §6(e) is not severable from it.

### L-37 — Boards and ombuds offices — Minor — Med

**Text.** §5(e)(2), line 176 (Capital Budget Board "shall approve major capital expenditures and service‑line expansions"); §7(e) (TOO "may issue binding determinations… subject to judicial review"); §4(d)(8) (ombuds decisions "binding and judicially reviewable"); §19(d) PCAB.

**Problem.** The Capital Budget Board exercises significant authority over private hospitals' investment decisions; its composition and appointment are unspecified (same Appointments Clause issue as L-02, easier to fix). A federal certificate-of-need regime for private capital is within the commerce power but needs standards, deadlines, and review. "Judicially reviewable" provisions name no court, standard, or deadline. Adjudicators issuing binding determinations must be properly appointed (*Lucia*).

**Fix.** "The Secretary shall appoint…" for each body; state that determinations are final agency action reviewable under 5 U.S.C. ch. 7 in district court (or route benefit appeals through an ALJ/Appeals Council structure like Medicare's, 42 U.S.C. §1395ff).

### L-38 — IRS collection of co-pays; RFRA and conscience statutes — Minor — Low

**Text.** §8(a)(4), line 320: missed co-pays "may be collected by the IRS through normal processes." §3(2); §6(a)(2).

**Problem.** A co-pay is owed to the provider, a private party. The IRS has no "normal process" for collecting private debts; the Treasury Offset Program (31 U.S.C. §3716, §3720A) collects debts owed to federal agencies. The debt would need to be assigned to the HTF first, with notice and dispute rights. Separately: the Religious Freedom Restoration Act (42 U.S.C. §2000bb et seq.) applies to later federal statutes unless expressly excluded, and existing conscience provisions (Church, Coats-Snowe, Weldon amendments) interact with a mandate that all federally funded providers "participate" in a program whose defined benefits include contraception and pregnancy-related care. The bill is silent. Religious objections to *paying* the contribution are foreclosed by *United States v. Lee*, 455 U.S. 252 (1982).

**Fix.** HTF pays the provider the co-pay amount and takes assignment of the debt, collectable by offset with due-process notice (or drop IRS collection; the amounts are small). Add a one-paragraph statement on how RFRA and the conscience statutes apply, either way.

---

## Direct answers to the questions asked

1. **Would a joint resolution or an advisory MAC fix §6(e)?** A joint resolution fixes *Chadha* only. The Appointments Clause defect remains unless the MAC is advisory or its members are appointed by the Secretary and their output is adopted by the Secretary. Advisory MAC + mandatory "adopt or explain" + joint-resolution disapproval track is the combination that works. The two-thirds requirement cannot be saved in any form.
2. **§6(a)(3)–(5)?** (3) is constitutional but contradicts §6(e) and is unadministrable. (4) is a restatement of existing law. (5) does not work as written; replace with a cause of action, three-judge court, direct appeal, and a statutory interim-relief standard. None of it binds a later Congress.
3. **§11(b)?** Legally inert in a bill. Move to a separate joint resolution and redraft; the "borrow" and "three-fourths of states" language would damage the funds it aims to protect.
4. **Taxing/commerce?** Congress has the power (taxing clause). The bill does not yet exercise it: no determinable rate or base, no Code amendment, no collection authority. It amends no existing statute at all. Origination is a non-issue if introduced in the House.
5. **Federalism?** The state MOE is the single most serious constitutional defect in the financing. Preemption needs redrafting to regulate private actors; the reproductive-health clause will be litigated and its outcome is uncertain.
6. **Providers/insurers/ERISA?** Takings claims by insurers are weak; provider claims are stronger than under current law because the exit option is narrower — add a private-contracting opt-out. The ERISA "sunset" should be deleted; it does the opposite of what is intended.
7. **Eligibility?** Constitutional risk is low; definitional gaps are serious and will produce uncompensated care and litigation over who is "lawfully present."
8. **Penalties?** Eighth Amendment risk is low for the prison terms and moderate, as applied, for the patient and negligence fines. The larger problems are that no crime is actually defined, penalties have floors without ceilings, and administrative civil penalties run into *Jarkesy*. The penalty on the Secretary is dead text.
9. **Anything else?** Yes — the trust fund is not legally created and nothing is appropriated (L-30). That alone prevents implementation. Also: no insolvency rule, CBO as a legal trigger, and a stale effective date.

## Not analysed

Trade and investment-treaty exposure (insurers, pharmaceutical reference pricing, TRIPS); antitrust; HIPAA/privacy changes in §5(i)(3); the AI fraud-detection provisions; labour-law treatment of collectively bargained plans beyond the note in L-22; fiscal adequacy of the rates. The Medicare drug-negotiation takings litigation referred to in L-21 was not searched and is not cited by name.

---

## Citation log

Checked by web search on 2026-11-29. "Confirmed" means the search returned the case at that citation with a holding consistent with how it is used above. Fetching Justia directly was blocked (HTTP 403), so confirmation is from search results pointing to the listed sources, not from reading the full opinions. Pin cites and quotations should be checked against the reporter before any formal use.

| Authority | Status | Source |
|---|---|---|
| INS v. Chadha, 462 U.S. 919 (1983) | Confirmed (holding; reasoning extends to two-House vetoes per Constitution Annotated) | https://www.law.cornell.edu/supremecourt/text/462/919 ; https://law.cornell.edu/constitution-conan/article-1/section-7/clause-2/legislative-veto |
| Buckley v. Valeo, 424 U.S. 1 (1976) | Confirmed ("significant authority" test) | https://www.law.cornell.edu/constitution-conan/article-2/section-2/clause-2/officer-and-non-officer-appointments |
| Lucia v. SEC, 585 U.S. 237 (2018) | Confirmed | https://www.supremecourt.gov/opinions/17pdf/17-130_4f14.pdf |
| United States v. Arthrex, 594 U.S. 1 (2021) | Confirmed | https://www.supremecourt.gov/opinions/20pdf/594us1r50_m6io.pdf |
| Kennedy v. Braidwood Management, No. 24-316 (U.S. June 27, 2025) | Confirmed (holding, date, docket). U.S. Reports page not found — cite by docket | https://www.kff.org/affordable-care-act/kennedy-v-braidwood-the-supreme-court-upheld-aca-preventive-services-but-thats-not-the-end-of-the-story/ ; https://ballotpedia.org/Kennedy_v._Braidwood_Management,_Inc. |
| FCC v. Consumers' Research, No. 24-354 (U.S. June 27, 2025) | Confirmed (holding). 606 U.S. 656 is from the preliminary print — page VERIFY | https://www.supremecourt.gov/opinions/24pdf/24-354_0861.pdf ; https://www.law.cornell.edu/supremecourt/text/24-354 |
| Carter v. Carter Coal Co., 298 U.S. 238 (1936) | Confirmed (private delegation). No quotation used | https://www.law.cornell.edu/constitution-conan/article-1/section-1/private-entities-and-legislative-power-delegations |
| DOT v. Association of American Railroads, 575 U.S. 43 (2015) | Confirmed | https://www.govinfo.gov/content/pkg/USREPORTS-575/pdf/USREPORTS-575-43.pdf |
| Gibson v. Berryhill, 411 U.S. 564 (1973) | Confirmed | https://supreme.justia.com/cases/federal/us/411/564/case.html ; https://www.govinfo.gov/content/pkg/USREPORTS-411/pdf/USREPORTS-411-564.pdf |
| Miller v. French, 530 U.S. 327 (2000) | Confirmed (automatic stay mandatory; Seventh Circuit's separation-of-powers ruling reversed). Rationale from secondary sources | https://www.govinfo.gov/content/pkg/USREPORTS-530/pdf/USREPORTS-530-327.pdf ; https://www.law.cornell.edu/supremecourt/text/530/327 |
| United States v. Klein, 80 U.S. (13 Wall.) 128 (1872) | Confirmed via Bank Markazi's description | https://www.law.cornell.edu/supremecourt/text/14-770 |
| Bank Markazi v. Peterson, 578 U.S. 212 (2016) | Confirmed | https://www.govinfo.gov/content/pkg/USREPORTS-578/pdf/USREPORTS-578-212.pdf |
| Winter v. NRDC, 555 U.S. 7 (2008) | Confirmed (four-factor test). No quotation used | https://www.govinfo.gov/app/details/USREPORTS-555/USREPORTS-555-7 |
| Trump v. CASA (U.S. June 27, 2025) | Confirmed (holding). One CRS source gives 606 U.S. 831 — page VERIFY | https://www.congress.gov/crs_external_products/LSB/PDF/LSB11331/LSB11331.1.pdf |
| Massachusetts v. Mellon, 262 U.S. 447 (1923) | Confirmed | https://www.law.cornell.edu/constitution-conan/article-3/section-2/clause-1/states-and-parens-patriae |
| United States v. Texas, 599 U.S. 670 (2023) | Confirmed | https://www.supremecourt.gov/opinions/22pdf/599us1r47_8m58.pdf |
| Mississippi v. Johnson, 71 U.S. 475 (1867) | Confirmed | https://www.law.cornell.edu/supremecourt/text/71/475 |
| Marbury v. Madison, 5 U.S. 137 (1803) | Confirmed (Congress cannot enlarge original jurisdiction) | https://www.law.cornell.edu/constitution-conan/article-3/section-1/marbury-v-madison-and-judicial-review |
| 28 U.S.C. §1251 | Described consistently in secondary sources; statute text not retrieved | https://Wikipedia.com/wiki/Original_jurisdiction_of_the_Supreme_Court_of_the_United_States |
| Fletcher v. Peck, 10 U.S. 87 (1810) | Confirmed (including the quoted sentence, via secondary source) | https://www.govinfo.gov/content/pkg/USREPORTS-10/pdf/USREPORTS-10-87.pdf ; https://www.fjc.gov/history/cases/cases-that-shaped-the-federal-courts/fletcher-v-peck |
| Dorsey v. United States, 567 U.S. 260 (2012) | Case and citation confirmed. Its statement of the cannot-bind-a-later-Congress principle NOT confirmed by search — VERIFY | https://supreme.justia.com/us/567/260/ |
| Clinton v. City of New York, 524 U.S. 417 (1998) | Confirmed | https://www.law.cornell.edu/wex/clinton_v._city_of_new_york_(1998) |
| Hollingsworth v. Virginia, 3 U.S. 378 (1798) | Confirmed | https://www.law.cornell.edu/constitution-conan/article-5/role-of-the-president-in-proposing-an-amendment |
| Flemming v. Nestor, 363 U.S. 603 (1960) | Confirmed | https://www.ssa.gov/history/nestor.html |
| NFIB v. Sebelius, 567 U.S. 519 (2012) | Confirmed (commerce, taxing, Medicaid coercion holdings). No quotation used | https://www.law.cornell.edu/supremecourt/text/11-393 |
| Steward Machine Co. v. Davis, 301 U.S. 548 (1937); Helvering v. Davis, 301 U.S. 619 (1937) | Confirmed | https://www.ssa.gov/history/court.html |
| United States v. Munoz-Flores, 495 U.S. 385 (1990) | Confirmed | https://law.cornell.edu/supremecourt/text/495/385 |
| Sissel v. HHS, 760 F.3d 1 (D.C. Cir. 2014) | Confirmed (Origination challenge to ACA rejected; later history: reh'g en banc denied 2015, cert. denied) | https://media.cadc.uscourts.gov/opinions/docs/2014/07/13-5202-1504947.pdf |
| Skinner v. Mid-America Pipeline Co., 490 U.S. 212 (1989) | Confirmed | https://www.law.cornell.edu/supremecourt/text/490/212 |
| New York v. United States, 505 U.S. 144 (1992); Printz v. United States, 521 U.S. 898 (1997); Murphy v. NCAA, 584 U.S. 453 (2018) | Confirmed | https://www.law.cornell.edu/constitution-conan/amendment-10/anti-commandeering-doctrine ; https://www.supremecourt.gov/opinions/17pdf/16-476_dbfi.pdf |
| South Dakota v. Dole, 483 U.S. 203 (1987) | Confirmed | https://www.law.cornell.edu/supremecourt/text/483/203 |
| Part D clawback original-action attempt (2006; Texas, Kentucky, Maine, Missouri, New Jersey) | Event confirmed (Court declined to hear it). Caption and citation NOT confirmed — VERIFY | https://www.maine.gov/ag/news/article.shtml?id=48445 ; https://www.cms.gov/medicare/medicaid-coordination/about/state-phased-down-billing |
| Dobbs v. Jackson Women's Health Organization, 597 U.S. 215 (2022) | Case confirmed; reporter page not returned by search — VERIFY cite | https://www.kff.org/womens-health-policy/emergency-abortion-care-scotus-emtala/ |
| Moyle v. United States (U.S. June 27, 2024) | Confirmed (dismissed as improvidently granted; no merits ruling) | https://supremecourt.gov/opinions/23pdf/23-726_6jgm.pdf |
| Mathews v. Diaz, 426 U.S. 67 (1976) | Case, citation, and question confirmed; holding text not returned — VERIFY holding | https://www.govinfo.gov/content/pkg/USREPORTS-426/pdf/USREPORTS-426-67.pdf ; https://www.law.cornell.edu/wex/mathews_v._diaz |
| Plyler v. Doe, 457 U.S. 202 (1982) | Confirmed | https://supreme.justia.com/cases/federal/us/457/202/case.html |
| Harmelin v. Michigan, 501 U.S. 957 (1991) | Confirmed | https://www.law.cornell.edu/supct/html/89-7272.ZS.html |
| United States v. Bajakajian, 524 U.S. 321 (1998) | Confirmed | https://www.law.cornell.edu/supct/html/96-1487.ZS.html |
| SEC v. Jarkesy, 603 U.S. 109 (2024) | Confirmed | https://supremecourt.gov/opinions/23pdf/603us1r50_7lio.pdf |
| Garelick v. Sullivan, 987 F.2d 913 (2d Cir. 1993) | Confirmed (quoted by 11th Cir. 2014 for the voluntariness rule) | https://cases.justia.com/federal/appellate-courts/ca11/13-13917/13-13917-2014-08-14.pdf |
| Whitney v. Heckler, 780 F.2d 963 (11th Cir. 1986) | Case and citation confirmed; holding not independently confirmed — VERIFY | https://www.leagle.com/decision/19861743780f2d96311590 |
| Penn Central Transportation Co. v. New York City, 438 U.S. 104 (1978) | Confirmed | https://www.law.cornell.edu/constitution-conan/amendment-5/regulatory-takings-and-penn-central-framework |
| Gobeille v. Liberty Mutual Insurance Co., 577 U.S. 312 (2016) | Confirmed | https://www.govinfo.gov/content/pkg/USREPORTS-577/pdf/USREPORTS-577-312.pdf |
| OPM v. Richmond, 496 U.S. 414 (1990) | Confirmed | https://www.law.cornell.edu/supremecourt/text/496/414 |
| CFPB v. Community Financial Services Association, 601 U.S. 416 (2024) | Confirmed (definition of appropriation paraphrased, not quoted) | https://www.supremecourt.gov/opinions/23pdf/601us2r21_db8e.pdf |
| Maine Community Health Options v. United States, 590 U.S. 296 (2020) | Confirmed | https://www.supremecourt.gov/opinions/19pdf/590us1r31_1a7d.pdf |
| Bowsher v. Synar, 478 U.S. 714 (1986) | Confirmed | https://www.law.cornell.edu/supremecourt/text/478/714 |
| United States v. Lee, 455 U.S. 252 (1982) | Confirmed | https://www.law.cornell.edu/supremecourt/text/455/252 |
| 26 U.S.C. §223(c)(1) (HSA eligibility requires HDHP coverage) | Confirmed via IRS notice | https://www.irs.gov/pub/irs-drop/n-26-05.pdf |
| 2 U.S.C. §644 (Byrd rule); §641(g) | §644 confirmed, incl. that a §641(g) violation is extraneous; §641(g) heading confirmed, operative text not retrieved — VERIFY | https://www.law.cornell.edu/uscode/text/2/644 ; https://www.law.cornell.edu/uscode/text/2/641 |

**Statutes cited from memory, not searched** (standard provisions; confirm section numbers during drafting): 5 U.S.C. §801 et seq. (CRA); 5 U.S.C. ch. 10 (FACA); 18 U.S.C. §§24(b), 208, 287, 1035, 1347, 3282; 26 U.S.C. §§36B, 106, 1411, 3101(b)(2), 3121(b)(19), 4980H, 6103; 28 U.S.C. §§1253, 1498, 2284, 2462; 29 U.S.C. §§1144, 2101; 31 U.S.C. §§1341, 1349–1350, 3716, 3720A, 3729–3733; 35 U.S.C. §203; 42 U.S.C. §§401, 433, 1320a‑7, 1320a‑7a, 1320a‑7b, 1395a(b), 1395dd, 1395ff, 1395i, 1395t, 1396b(v), 1396u‑5(c), 2000bb; 8 U.S.C. §§1611, 1613, 1641; 15 U.S.C. §1012(b); 2 U.S.C. §602.
