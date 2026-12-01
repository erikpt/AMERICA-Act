# DECISION NEEDED walk-through (bill on main; apply all at end in one PR)
Batch 1 (decided 2026-12-01):
- #1 §4(a) citizens abroad: CONTRIBUTION HISTORY TEST for non-emergency care (Medicare-style, e.g. 40 quarters). Emergency care stays untested.
- #12 §8 repeat-offender minimums: DROP minimums in paras (2),(3); keep max tied to 18 USC 1347(a).
- #13 §10 supplemental reimbursing 4(d) co-pays: KEEP THE BAR (current text); delete marker, keep HSA note.
- #4 §4(f) payer start dates: BY EMPLOYER SIZE (largest first, smallest last) WITH EARLY ELECTION; needs size tiers defined.
Batch 2:
- #2 §4 low-income supplemental credits: DROP placeholder; keep only para (8) credits.
- #8 §5 common-ownership ban: KEEP as drafted ([10%], [3 years]).
- #17 §23 supplemental premium exclusion (IRC 106/125): LEAVE UNCHANGED; delete marker, state the rule.
- #18 §25 State base: OPEN. User asked: is State Contribution required? Does Medicaid spending drop since it becomes HTF spending? (Answered: model has Medicaid+CHIP MOE $1,095B in 2026, State share 35.2% ~ $385B; States lose title XIX duty in Compact states.) Awaiting user choice.
- #18 RESOLVED: KEEP State Contribution on historical base (Medicaid/CHIP State funds, 2 yrs pre-enactment, Core CPI + population). Rationale: burden falls on residents either way; keeps money in HTF and off labor income. Delete marker; keep "author selected automatic adjustment" note.
Remaining markers: #3 #5 #6 #7 #9 #10 #11 #14 #15 #16
Batch 3 (after Opus model runs; report at scratchpad/model_runs_report.md, branch model-runs in scratchpad/wt-model, unpushed):
- #1(E) follow-up: untested citizens abroad billed at Visitor rate (HTF rate +20%), outside 5% cap; reword para (1) to match (Fable draft is on decision-edits; para (1) still says 'only if' -> must be reconciled).
- Merge plan: wait for all model runs/decisions, then ONE PR to main (+ rebuild downloads, sync website).
- #6 reserve floor, #9 transition steps, #11 startup grant: KEEP as drafted (0.4/0.75/1.0; 80/60/40/20/0; up to $20B), DROP brackets, update stale modeled-reserve note in #6 (modeled 0.55-0.73 mo PY2-6, 0.87 PY7, 1.14 PY8).
- #3 chronic list: up to [10] conditions PLUS dollar limit, e.g. total cost <= [0.15%] of prior-year HTF outlays (~$8B in PY3), Chief Actuary certifies.
- Sec 25(c) non-Compact States: OPEN. User asked 'what does HTF pays second mean; can we say non-participating (no MOE) states' citizens don't get coverage?' Need to answer + choose: (A) keep HTF second payer + maintenance-of-eligibility, (B) carve Medicaid/CHIP-eligible residents of non-Compact States out of HTF, (C) as drafted. Model Case A (State pays first) shows no shortfall; Case B (State cuts program) needs 0.9-1.4 pts at 25% of States out.
- #5 S-corp/partnership: user wants Covered Compensation for active owners = GREATER OF HHS reasonable-compensation rule OR 9.5% of distributive share. AMBIGUITY to resolve: 9.5% as deemed-compensation share (adds ~ labor rate x 9.5% ~ about 1% of distribution) vs 9.5% as contribution rate applied to the distributive share.
Remaining markers not yet walked through: #7 #10 #14 #15 #16
Batch 4:
- Sec 25(c): user chose CARVE-OUT (leaning; I concur). In a non-Compact State the HTF pays nothing for Medicaid/CHIP enrollees AND people eligible under the State's pre-Act (enactment-date, frozen) Medicaid/CHIP rules; they stay with State program. Everyone else in the State is covered normally (incl. coverage-gap uninsured not eligible under State rules). Para (2) emergency/communicable care unaffected. State may join any time. NO highway-funds lever (bill already says no other federal payment is conditioned; Dole/NFIB risk; keep that sentence).
- #5 S-corp: replace 9.5% idea with: active-owner contribution on business income = GREATER OF (a) labor-rate contribution on HHS reasonable compensation, or (b) [5%] of distributive share up to [$250,000] + [7%] above. (b) replaces (not adds to) the 1% non-wage charge on the same income. Active owners only (material participation). Arithmetic ceiling, not an estimate: SOI base $707.9B S corp + $283.2B partnership net income (TY2023), so at most ~$50-70B/yr before passive owners, wages already paid, losses, existing 1% charge.
Remaining markers not yet walked through: #7 #10 #14 #15 #16
Batch 5 (ALL 18 now decided):
- #5 REVISED: PARITY, not a floor. Active owners (perform services or materially participate) pay contributions on ALL S-corp/partnership income (wages + distributions) at the same labor rates as W-2/1099, both individual and employer-equivalent share (SECA-style). No reasonable-comp haircut, no 5/7% floor. Passive owners stay under the 1% non-wage charge above $400k AGI. Keep anti-conversion backstop so a working owner can't claim passive. Opus to run revenue sensitivity.
- #7 drug/device payback: KEEP 2% / $100M / 10%; drop brackets and marker.
- #10 milestones: re-base milestone years to start Plan Year 2 (first year HTF pays claims), mechanical; flag ambiguities.
- #14 Corps: fund (a)-(d) at up to [0.1%] of prior-year HTF outlays (~$5B); Secretary sets positions in the National Health Budget annually.
- #15 LTSS: STAY GATED, no auto-start; remains under State Medicaid plans until Chief Actuary certifies; state plainly; delete marker.
- #16 wage insurance: sunset after Plan Year [10] unless renewed, GAO review at Plan Year [8]; per-worker wage-insurance cap [$20,000]. Brackets for author to confirm; unmodeled.
- Also: fix README.md stale lines 38 (eligibility) and 53 (bracketed ban on common ownership).
Batch 6 (after Round 2 drafts; drafts in decision-edits, 23 commits ahead of main, 0 DECISION NEEDED in bill; report decision_edits_report2.md; Opus owner-parity sensitivity + carve-out proxy appended to model_runs_report.md, model-runs 0f21b44):
- 25(c) leak 1: DECIDED State pays pregnancy-related care (prenatal, labor/delivery) for carved-out people; HTF pays only emergency stabilization and communicable-disease care of 4(a)(2).
- 25(c) leak 2: DECIDED freeze State plan covered SERVICES at enactment date too (State may add at its own cost).
- 25(c) leak 3: DECIDED carved-out people STILL PAY the individual share and get a bare-minimum BASE TIER paid by the HTF. Base tier NOT yet defined: my proposal = emergency + communicable-disease care + preventive services/vaccines (USPSTF A/B); awaiting confirmation. Unmodeled cost.
- #5 owner scope: OPEN. User wants literal 'income is income' (no rent/interest/dividend/cap-gain carve-out); asked if that's the fairest flat approach. I answered: not parity with non-owners (their own investment income is only under the 1% charge; labor rates are progressive 8/9.5/12/15). Awaiting user confirmation of literal vs ordinary-business-income version.
- Defaults I will apply unless told otherwise: #3 add removal rule (if certified cost exceeds limit Secretary removes most recently added conditions); #15 make Sec 3(3) and 20(1) consistent with the gate; #10 mapping (every target one Plan Year later, global budget split $30B to end of PY3) to be reviewed; update stale AMERICA_Act_Voter_LandingPage.md and One-Pager's 'non-participation not run' sentence; Joint Resolution has its own 2 DECISION NEEDED markers (items 5, 6; ratification by 3/4 of States vs 3/5 Congress; split resolution) - NOT part of the 18.
- 25(c) BASE TIER DECIDED (09:11): for carved-out people the HTF pays a base tier = emergency, communicable disease, preventive services and vaccines, PRIMARY CARE. State pays pregnancy-related care (except emergency stabilization) and everything else its frozen plan covers. Carved-out still pay individual share.
Batch 7 (09:18):
- #5 / investment income DECIDED: S2b = S1 work parity (active owners pay full labor rates on ALL ordinary business income + guaranteed payments; no reasonable-comp haircut; replaces 1% on that income) PLUS labor-schedule rates on net investment income (IRC 1411-style base) for EVERYONE, only above [$400k] AGI (replaces the 1.0% non-wage contribution). Plus a RATE-REDUCTION TRIGGER (Chief Actuary certifies reserves above a level -> rates step down automatically; check whether Sec 5(g)(2) adjuster works downward). Model: model_runs_report.md sec 9 (S2b: +$361-560B in 2026, +$4.3-6.7T 10yr, rate cut 1.3-2.0 pts holds central path; ranges are assumptions; do NOT cut headline rates in text yet). Retiree exposure low confidence.
- Round 3 open items sent to user as 6 questions (primary-care payer reading; services in neither list; delivery as emergency; eligible-not-enrolled; hired after Transition Date; removal-rule tie-break).
Batch 8 (09:2x) carve-out answers:
- Base-tier primary care: HTF pays provider once, State reimburses its FMAP share (rate for person's eligibility category), billed quarterly; enforcement = interest + notice-and-cure like 25(e); NO funding offset.
- Services in neither list: HTF PAYS any Essential Service the State plan lacks (as drafted).
- Emergency delivery: HTF pays WITH CLAWBACK from non-joining State (State reimburses). Non-emergency prenatal/postpartum care: State pays.
- Eligible-not-enrolled: leave as drafted.
- Hired after employer's Transition Date: SAME as co-worker; full HTF coverage (employment cohort); carve-out only for Medicaid/CHIP-sourced coverage and uninsured.
- Chronic-list removal rule: LOWEST CLINICAL VALUE FIRST (MAC ranks by clinical effectiveness and equity; Secretary removes lowest ranked until cost within limit); effective later of next Plan Year or 180 days after rule.
Batch 9 (09:5x), Round 4 follow-ups DECIDED:
- Rate-reduction trigger: ADD RESTORATION STEP (if reserves fall below [1.25] mo after a cut, Chief Actuary certifies and rates restored up to cumulative cuts, [0.25] pt/yr).
- Investment-income bracket stacking: STACK ON AGI, top brackets (matches model S2b), not on top of pay.
- $25,000 de minimis: charge only the EXCESS over $25,000 (no cliff).
- Escaped income: CLOSE BOTH: undistributed trust/estate net investment income charged at schedule; gain on sale of active owner's interest treated as investment income (to extent reflecting business value).
- Owner losses: CARRY FORWARD against the same business only, up to [5] years; never against wages/other income.
- Old reduction rule in 5(g)(3): REPLACE (already done); keep 5(d)(1)(G) and 14(e)(2) references consistent.
Batch 10 (10:0x):
- Medicaid design: KEEP STATE-BY-STATE COMPACT (not national replacement). Opus sec 10: national replacement exposure is only State share; 100% non-joining needs +1.51 to +1.78 pts; kept for reference.
- Primary care definition: as drafted (office/home/telemedicine visits classified primary care in 4(d)(2) Benefit Schedule; no specialist/imaging/hospital/drugs). Remove brackets.
- Base-tier co-pays: NORMAL Sec 4(d) co-pays APPLY (not waived).
- Time limits: State pays quarterly bill in 90 days; State joining later needs 365 days notice (effective first Jan 1 at least 365 days after notice).
- Non-payment remedy: if a non-Compact State does not pay what it owes (primary care, emergency delivery reimbursement), REDIRECT OTHER FEDERAL DOLLARS the State would receive to fill the gap: dollar-for-dollar recovery only (never more than owed + interest), after notice and cure. Supersedes 'no offset' in 25(c)(5) and narrows 25(c)(11) ('no federal payment reduced or conditioned because a State has not joined' stays, except recovery of amounts owed). LEGAL RISK flagged (Dole/NFIB; Treasury offset). Keep Medicaid/CHIP payments excluded unless author says otherwise.
- Opus sec 10 job 2: updated Case A with base tier etc: 100% non-joining 2026 base tier $58-132B + emergency delivery $9-22B; net HTF cost after State reimbursement $62-162B; ten-year totals 25%: 1,341-1,025; 50%: 1,236-604; 100%: 1,113 to -151. Swing depends on whether 'emergency care' includes post-ER hospital admission.
