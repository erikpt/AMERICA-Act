# Prices & Savings Input Ledger — Notes

Companion to `inputs_prices_savings.csv` (210 rows; retrieved 2026-11-29). Row IDs in brackets.
Prefixes: PR = prices/provider finance, CG = cost growth & global budgets, AD = admin, benchmarks, utilization,
DS = drugs, site-neutral, Medicare Advantage, RU = rural, NB = NHE base composition.

**Sourcing caveats**
- cbo.gov returned 403 to automated fetches. The CBO 2022 price reports [PR-15, PR-16, PR-20] were read from web.archive.org copies. Every other CBO figure comes from CRFB, KFF, testimony, or a reposted copy, so it is rated Med or Low.
- UNVERIFIED rows: CG-19 (CBO excess cost growth), AD-08 (CBO 2020 lower-rate scenario provider payment cut), AD-10 (CBO WP 2022-02), DS-15 (cycle-3 negotiated prices, which were not yet published), RU-24 (all-payer rural per-capita ratio, for which no source exists). The CBO figures should be checked by hand against the CBO PDF (56811-Single-Payer.pdf).
- Not obtained: the MedPAC count of hospitals with negative Medicare margins, MedPAC June 2026 material, and a CBO cap-at-%-of-Medicare score. CBO has never published that score; PR-20 gives its 1% price-cut sensitivity instead.

---

## Bottom line

The model's $430B in savings is 8.6% of its base [AD-40]. That is above the median single-payer study's net saving (3.46%, [AD-14]) and below Galvani's 13% [AD-16]. The individual lines, however, are mostly at or above the ceiling of the published evidence. Two things matter more than any single line.

1. **Provider repricing is missing, and it is bigger than every savings line combined.** The bill pays 100% of Medicare, but the base is priced at current, mostly commercial, rates. The model does not apply the rate cut, so it does not count the resulting saving.
   - **Formula:** repriced commercial hospital and physician payments: Δ = PHI_spend × (1 − 1/relative_price).
   - **Inputs:** PHI hospital spending is $558.9B [PR-28] and PHI physician/clinical spending is $505.1B [PR-29].
   - **Relative prices:**

     | Case | Hospital | Physician |
     |---|---|---|
     | Low | 1.8 | 1.2 |
     | Central | 2.2 | 1.4 |
     | High | 2.54 (RAND [PR-01]) | 1.6 |

   - **Gross reduction:** $333B / $449B / $528B per year (2024$) [PR-35, PR-38, PR-41].
   - **Medicaid offset:** raising Medicaid to Medicare rates adds back $37.5B on physicians [PR-42] and $0–90B on hospitals [PR-43]. The net central figure is **$322–412B/yr** [PR-44, PR-45], and the full range is $205–491B. Scaled to the model's $5.9T base, the central gross figure is about $502B [PR-46].
   - **Flagged assumptions:**
     - RAND ratios cover employer plans, while the NHE PHI line also includes the individual market.
     - Enrollee cost-sharing paid at commercial prices is excluded, which understates the base.
     - The NHE hospital and physician categories include non-acute and clinical-services lines.
     - The estimate is static (no volume response), and MA is already paid near Medicare rates.
   - **Provider viability:** with no cost cuts, the hospital all-payer margin would fall from 6.5% [PR-07] to about −15% [PR-47, Low]. MedPAC's FFS Medicare margin is already −12.1% [PR-05], and even "relatively efficient" hospitals are at −1% [PR-06]. Rates are also indexed to Core CPI, not MEI or the hospital market basket. The MEI rises 2.7% in 2026 [PR-21 notes], physician pay fell −33% in real terms over 2001–2026 [PR-24, AMA], and the gap compounds every year.
   - **Implication:** "100% of Medicare for everyone" is either a $300–500B saving the model leaves on the table, or a payment level that cannot hold without add-ons. The model has to pick one explicitly. Site-neutral and global-budget savings overlap heavily with repricing and cannot simply be stacked on top of it.
2. **Induced demand is under-provisioned.** The model's 2% surge compares with the following estimates:

   | Source | Utilization increase |
   |---|---|
   | CBO Option 3, net of supply constraints | ~4% (≈$272B) [AD-09, Low] |
   | Cai median across studies | 9.3% (range 2.0–19.3%) [AD-35] |
   | PERI | 12.0% [AD-30] |
   | Blahous | 11.3% |
   | Oregon experiment | +25% spending [AD-34] |
   | RAND HIE, free care vs. 95% coinsurance | ~+43% [AD-32] |

   About 27–28M people are uninsured [AD-36, AD-37], and 23% of insured working-age adults are underinsured [AD-38]. On a $5.0T base, each 1pp of utilization costs about $50B, so a 4–9% effect is **$200–450B/yr** against the model's ~$95B surge.

These two items roughly offset each other, which is why CBO's 2020 options span −$0.7T to +$0.3T in 2030 NHE [AD-01, AD-02]. The model includes neither.

A third unmodeled item: MA payments run $76B/yr above FFS in 2026 [DS-42]. $57B of that is favorable selection and $22B is coding [DS-43, DS-44]. Under a single FFS-rate payer, part of this becomes a saving, but the $57B selection piece is a pricing artifact rather than a real resource saving.

---

## Claim-by-claim

### Admin simplification, $150B/yr — *partly supported; internally inconsistent*
- **Payer-side pool:**
  - All insurer non-medical spending plus government administration totals $372.1B [AD-22]. Private insurers alone account for $176.5B [NB-02].
  - The model keeps a 6% HTF admin load of $300.9B [AD-23], much higher than CBO's 1.5–1.6% single-payer rate [AD-06]. Urban uses 6% [AD-28].
  - That caps payer-side savings at about $71B. **$108.8B of the claimed $180B in admin plus profit has no payer-side source [NB-12]** and must come from provider billing costs. CBO did assume those costs fall: hospital admin from 19% to 12% of revenue, physicians from 15% to 9% [AD-07].
- **Literature:**
  - Himmelstein/Woolhandler put total US admin at $812B (34.2% of NHE) and estimate $600B in savings at Canadian levels [AD-12, AD-13]. That is an upper bound covering both payers and providers.
  - Shrank estimates administrative-complexity waste at $266B [AD-18].
  - McKinsey/Sahni estimates $265B of savings is achievable *without* single payer [AD-19].
  - The Cai median admin saving is 8.8% of costs [AD-15].
- **Defensible range:** $70–250B for admin and profit combined. $150B for admin alone holds only if the model states that most of it is provider-side and cuts its own 6% load toward 2–3%.

### Insurer profit, $30B/yr — *not supported at current vintage*
- NAIC industry net income was $6B in 2025 (0.4% margin) and $9B in 2024. $31B was the 2020 peak [AD-24, AD-25; verified against the NAIC PDF].
- Profit is also already inside the $176.5B non-medical line [NB-02], so stacking it on top of the admin saving double-counts.
- Larger figures require counting vertically integrated profits (Optum and similar businesses, PBMs). Those profits are embedded in provider and drug prices, not in insurer overhead.
- **Defensible range:** $5–15B, carved out of the admin line rather than added to it.

### Drugs, $60B base + $40B expansion = $100B/yr — *upper bound; requires all-payer brand reference pricing*
- **IRA negotiation:**
  - Cycle 1 saves $6B (22%) and cycle 2 saves $12B (44%), about $18B/yr for Medicare [DS-08, DS-11, DS-16].
  - CBO scored IRA negotiation at $96B over 10 years and $25B in 2031 [DS-01, DS-06].
  - These savings are **already in the current-law baseline**. If the model's "base" is IRA-like, it double-counts.
  - The July 2026 CBO revision reportedly shrinks IRA savings [DS-07, Low].
- **H.R.3, negotiation with an international cap:** $456B over 10 years, about $46B/yr on average and about $65B/yr in effective years [DS-21, DS-23]. That is federal only, plus commercial spillover.
- **Price gap:**
  - RAND puts US brand prices at 3.08× net (4.22× gross) [DS-26, DS-27], while generics are 0.67× [DS-28].
  - Total US net spending is $606B [DS-20] and NHE retail spending is $467B [DS-19]. $100B is about 16.5% of net spending.
  - Cost-plus generics are small, about $3.6B for Medicare [DS-24].
- **Defensible range:** $20–60B/yr with expanded negotiation plus generics. $100B is reachable only with all-payer international reference pricing on brands, which §5(h)(2) permits "for launches" only.

### Site-neutral, $60B/yr — *at the ceiling of the evidence*
- **Medicare-only:** CBO's broadest option is $156.9B over 10 years, and CRFB's re-estimate is $180B over 10 years, about $18B/yr [DS-29, DS-32, DS-33]. MedPAC's 66-APC policy is $7.5B/yr [DS-34].
- **Commercial:** CRFB's broadest commercial design is $458B over 10 years, about $46B/yr [DS-35, DS-37]. Murray et al. find $10.8B/yr [DS-39].
- **All-payer:** the broadest combined estimate is about $64B/yr [DS-40, which mixes windows].
- **Overlap:** most of the commercial site-neutral saving disappears once commercial rates are repriced to Medicare. The two cannot be stacked.
- **Defensible range:** $20–60B/yr standalone, and about $15–25B on top of full repricing.

### Global hospital budgets, $90B/yr — *above Maryland evidence; mostly a mechanical cap*
- **Model's claim:** $90B is 4.8% of 2026 hospital spending of $1,870B [CG-33, CG-14].
- **Maryland scaled nationally:**
  - Applying Maryland's Medicare hospital savings rate to all US hospital spending gives $76.7B [CG-34]. This is optimistic: it applies Medicare's result to all payers and ignores non-hospital offsets.
  - Maryland's whole-system result gives $24.1B [CG-35].
  - Medicare-only gives $20.9B [CG-36].
- **Why the Maryland evidence is weak:**
  - Commercial *total* spending did not fall [CG-22].
  - TCOC hospital savings were offset by +3.1% non-hospital spending [CG-24], and HSCRC reports savings "leveling off" [CG-26].
  - Pennsylvania's rural model produced no savings [CG-28]. Vermont saved about $37M/yr [CG-27].
- **The cap itself:**
  - CMS projects hospital growth of 5.2%/yr over 2025–34 and 4.9% over 2029–34 [CG-15]. Core CPI+0.5pp is about 2.0pp/yr below that, about 17.5% below baseline after 10 years [CG-16].
  - US per-capita NHE has run 2.58pp above Core CPI since 2000, and 1.63pp above it even in 2010–19 [CG-07].
  - OECD real per-capita growth is 2.5–2.7%/yr [CG-31]. Aging drives about 29% of growth [CG-18], and the 65+ population grows 2.7%/yr in 2026 [CG-17].
  - Back-of-envelope (not a CSV row): years 3–5 at CPI+1.5pp ≈ 4.0%/yr vs CMS 5.2%. The gap is about 1.2pp × 3 years ≈ 3.6% of about $2.1T ≈ $75B by year 5. The $90B is therefore roughly what the cap *imposes*, not what evidence shows budgets deliver.
  - No country in the data sustains +0.5pp over CPI. Year 11+ implies roughly flat real hospital spending per capita.
- **Defensible range:** $20–77B/yr as an achieved saving. Long-run CPI+0.5pp should be modeled as a funding shortfall or access risk, not banked.

### Rural bonus, +$75B/yr — *larger than any rural-specific benchmark, though rate cuts make some bonus necessary*
- **Population:** nonmetro (RUCC 4–9) is 13.56% of the population, 46.3M people [RU-19, RU-20]. That maps directly to RUCC 4–9.
- **Spending:** at an assumed 0.95 per-capita ratio, rural-resident NHE is about $683B ($647–719B) [RU-26, RU-27, Med]. The 0.95 is an assumption [RU-24 UNVERIFIED]; the only anchor is Medicare FFS parity of 0.99 [RU-23].
- **What $75B equals:**
  - A 10% bonus on *all* rural-resident care, which would be about $68B [RU-28].
  - About 62% of estimated rural hospital revenue (about $120B, [RU-29], Low).
  - 7.5× the $10B/yr Rural Health Transformation Program [RU-16].
  - 37× CHQPR's $2B/yr to erase small-hospital patient-care losses [RU-09].
- **Distress:**
  - Chartis: 41.2% of rural hospitals are in the red and 417 are vulnerable [RU-01, RU-03].
  - CHQPR: about 700 at risk and 260 at immediate risk [RU-06, RU-07].
  - MedPAC "other rural" IPPS hospitals have a Medicare margin of −3.4% and an all-payer margin of 1.3% [RU-13, RU-14].
  - At 100% of Medicare across all payers, many rural PPS hospitals fall below cost, so part of the bonus backfills the bill's own rate cut.
- **Definitions:** Chartis, CHQPR and Sheps use FORHP rural, which is broader than RUCC 4–9.
- **Defensible range:** $12–20B for a 10% hospital-revenue bonus; about $65–72B for 10% of all rural care. State which one the bill means.

### 85% "essential" share of $5.9T — *matches the PHC share; the price basis is the problem*
- Personal health care is 85.4% of NHE ($4,510.2B of $5,278.6B in 2024) [NB-01, NB-10]. The 85% therefore treats all personal health care as essential, including dental ($189.2B), OTC and other non-durables ($128.7B), and residential/personal care ($320.5B).
- The 2026 equivalent is about $5,138B [NB-11], so the $5,015B base is in range.
- **Problem:** that base is at current commercial prices [PR-38]. It also has no utilization adjustment (point 2 above) and no explicit coverage-expansion cost (27–28M uninsured [AD-36, AD-37]).

---

## Summary table

| Model claim | Evidence range | Key sources |
|---|---|---|
| Admin $150B | $70–250B combined with profit; payer-side capped at ~$71B given the model's 6% admin load | AD-06, AD-07, AD-12/13, AD-15, AD-18/19, AD-22, NB-02, NB-12 |
| Insurer profit $30B | $5–15B (NAIC 2024–25: $9B / $6B) | AD-24, AD-25, NB-02 |
| Drugs $60B + $40B | $20–60B; $100B only with all-payer brand reference pricing | DS-01/06, DS-08–16, DS-21/23, DS-26–28, DS-19/20 |
| Site-neutral $60B | $20–60B standalone (~$64B broadest all-payer); ~$15–25B after repricing | DS-29, DS-32–35, DS-37, DS-39, DS-40 |
| Global budgets $90B | $20–77B achieved (Maryland scaled); the $90B mostly comes from the cap mechanics | CG-14/15/16, CG-20–28, CG-33–36, CG-07, CG-31 |
| Rural bonus $75B | $12–20B (10% of rural hospital revenue) to ~$68B (10% of all rural care) | RU-01–16, RU-19–30 |
| 85% essential share | 85.4% = PHC/NHE (OK), but priced at commercial rates | NB-01, NB-10, NB-11, CG-13 |
| *Unmodeled:* provider repricing | −$322B to −$412B/yr net central (range −$205B to −$528B); hospital margin ~−15% | PR-01–47 |
| *Unmodeled:* induced demand and coverage | +$200–450B/yr (4–9%) vs the model's ~$95B surge | AD-09, AD-30–37 |
| *Unmodeled:* MA overpayment | $76B/yr above FFS ($57B selection, $22B coding) | DS-41–45 |
