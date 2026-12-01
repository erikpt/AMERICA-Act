# AMERICA Act
### American Medical and Essential Rights to Inclusive Care Act

Open-source model legislation for a hybrid single-payer healthcare system in the United States. We're building this in the open — combining policy expertise, lived experience, and collaborative problem-solving to craft a framework that guarantees essential care for U.S. citizens, nationals and lawful residents (with the limits noted in the Executive Summary) while preserving supplemental innovation.

Our mission is to convene patients, clinicians, researchers, technologists, advocates, and public servants to shape legislation that is inclusive, sustainable, and ready for congressional consideration. Whether you bring personal stories, data-driven insights, or drafting skills, your contribution helps strengthen the AMERICA Act.

Explore the current working draft of the bill [here](Bill_Text.md), then share feedback, propose amendments, or suggest new ideas that advance the goal of equitable health care access.

Please make comments, and suggestions by opening an [Issue](issues) or if you'd like to edit the bill text directly submit a [pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests).

## Repository Guide

Use the links below to quickly find the major reference documents in this project:

* **Core Texts**
  * [Bill Text](Bill_Text.md) – Full legislative language for the AMERICA Act.
  * [Executive One-Pager](AMERICA_Act_One_Pager.md) – High-level summary for legislative staff briefings.
  * [Voter Landing Page](AMERICA_Act_Voter_LandingPage.md) – Short, scannable summary for web and social.
  * [Voter Handout](AMERICA_Act_Voter_Handout.md) – Print-ready summary for town halls and mailers.
  * [Best Ideas World One-Pager](AMERICA_Act_Best_Ideas_OnePager.md) – Comparative insights that shaped the proposal.
  * [Companion Joint Resolution](Companion_Joint_Resolution.md) – The Article V constitutional amendment, split out of the bill because it cannot be proposed inside one.
* **Financial Modeling**
  * [Financials Overview](Financial%20Modeling/Financials.md) – One-page summary of the financing and the modeled central case.
  * [Back-of-the-Envelope Model](Financial%20Modeling/AMERICA_Act_BOTE_updated_with_waterfall.md) – Waterfall view of simplified financial modeling.
  * [Microsimulation & Reform Financials](Financial%20Modeling/AMERICA_Act_microsim_and_reform_financials.md) – Detailed modeling for long-term sustainability.
* **Review and Supporting Analysis**
  * [HTF Model workbook](Review/Excel/HTF_Model.xlsx) – Live-formula model of the Healthcare Trust Fund: scenarios, sensitivities, bridge from the earlier model, and checks.
  * [Sourced Inputs workbook](Review/Excel/Sourced_Inputs.xlsx) – Every model input with its public source (CBO, CMS, SSA, IRS SOI, BEA) or a flag that it is an analyst assumption.
  * [Fix log](Review/working/fix_log.md) – What the full-bill review found and how each finding was resolved, plus the open decisions.

Additional context and supporting materials can be found in the `Background Information/` directory and related documents within the repository.



# Executive Summary

The AMERICA Act of 2026 (American Medical and Essential Rights to Inclusive Care Act) establishes a hybrid single-payer model in which the **Healthcare Trust Fund (HTF)** becomes the primary payer for **essential services** while allowing **supplemental private insurance** and continued use of **HSAs** for non-essential care. Citizens, nationals and lawful residents are covered for essential services; visitors are billed, and emergency, pregnancy-related and communicable-disease care is paid for anyone present. Two limits apply: a citizen living abroad without a contribution history (bracketed 40 quarters) is billed at the visitor rate for non-emergency care, and in a State that has not joined a State Participation Compact, people enrolled in or eligible for that State's Medicaid or CHIP stay in the State program for the services it covered at enactment (including pregnancy care) and get a base tier from the HTF (emergency screening and stabilization, communicable-disease, preventive and vaccine, and primary care) at the normal co-pays, while still paying the individual share. The State reimburses its share of primary care and emergency deliveries, and an unpaid amount is recovered dollar for dollar from other federal payments to that State. Cost-sharing is income-based with a strict annual cap of **5% of Co-Pay Income**, and preventive, vaccine and pediatric services remain **$0** at point of care. Funding comes from contributions on gross pay with no income cap, applied the same way to W-2 employees and 1099 contractors (a payer share and an individual share) and to the ordinary business income of active S-corporation and partnership owners, plus the individual-share rates on net investment income of households above a bracketed $400,000 AGI, a contribution on retirement income, Medicare and Medicaid dollars redirected to the HTF, and a transitional employer maintenance-of-effort floor. **Anti-raiding** safeguards in the bill are backed by a separate companion constitutional amendment.

Administration rests with **HHS**, with strong guardrails against unilateral executive changes and a **Medical Advisory Committee (MAC)** that updates covered services biannually. Powerful anti-fraud provisions, a **National Health Portal** with expanded HIPAA protections, price transparency mandates, and a **Healthcare Innovation Fund** ensure sustainability and modernization. The Act phases in over Plan Years 2–5 (Plan Year 6 for premiums and rates, Plan Year 7 for the last employer transition floor), sunsets ERISA for health benefits, realigns Medicaid and ACA funds to the HTF through State Participation Compacts, and coordinates state transitions via regional offices. A hard **Aggregate Outlay Cap**, a reserve floor and automatic rate adjusters are meant to keep the fund balanced. GAO and CBO conduct ongoing reviews; corrective mechanisms ensure administrative overhead ≤ **7%** and timely provider payment.

**Financial status:** the author's modeled central case is a deficit in Plan Year 2 only (about −$26B), positive from Plan Year 3, and about **+$1.4T over ten years** (thin in 2029–2030), and it depends on the outlay cap being enforced (about −$0.9T without it). That result does not include the owner and investment-income changes, which are modeled only as sensitivity ranges (+$361–560B in 2026, +$4.3–6.7T over ten years; model runs report, section 9). Reserves run about 0.55–0.73 month of outlays through Plan Year 6. These are the author's modeled estimates from public data, with wide ranges, not an independent or official score; see [`Review/Excel/HTF_Model.xlsx`](Review/Excel/HTF_Model.xlsx).

**Plan Year 1 (no coverage or contribution changes):** HTF setup, MAC selection, fraud-tech and portal buildout, fee schedules, hospital budget pilots, and guardrails preventing executive disruption. **Plan Year 2:** coverage and contributions begin for the first cohorts (including Medicare). **By Plan Year 5:** private coverage for essential services is phased out, with dental, hearing and vision (Plan Year 3) added to essential services, long-term care added no earlier than Plan Year 4 and only after an actuarial cost estimate and certification (no automatic start), and interoperable digital records nationwide.

---

# Key Impact Overview

* **Coverage & Access**: Universal eligibility; patient choice without networks or prior auths; preventive care at $0; telemedicine reimbursed at 80% with equal co-pays.
* **Affordability**: Income-based co-pays with an annual out-of-pocket cap of 5% of Co-Pay Income, no co-pay for protocol care of MAC-listed chronic conditions from Plan Year 3, and no up-front payment beyond the co-pay; HSAs preserved for extras; hardship waivers. Contributions are on gross pay, so employers can compute them without knowing an employee's AGI.
* **Providers**: Medicare-level base rates (reached over Plan Years 2–6) indexed to Core CPI; +10% rural adjustment; simplified billing; loan forgiveness and training expansion.
* **Pharmacy**: Generics prioritized; national **cost-plus** and class-based negotiation; no donut holes or phase gaps; drug OOP counted toward the annual cap; e-prescribing from Plan Year 3, the HTF pays pharmacies directly with no pharmacy benefit manager for covered drugs (conduct rules for any other plan, and a ban on common ownership with a bracketed 10% threshold), and a manufacturer payback if drug and device spending overshoots its Sector Target.
* **States**: Regional coordination, State Participation Compacts, and Medicaid/ACA fund realignment; state portals interoperable with national standards.
* **Economy**: Consolidation reduces administrative waste; portability improves labor mobility; small-business formation facilitated by decoupling insurance from employment.
* **Governance**: five stated guiding principles (public administration, comprehensive and universal coverage, portability, access) that guide the Secretary without creating a right to sue; MAC lottery depoliticizes benefits; limits on how HHS can change benefits, rates and co-pays; a bar on withholding or redirecting HTF money, with expedited judicial review; robust OIG/GAO/CBO oversight.
* **Security & Privacy**: NIST-aligned cybersecurity; 24-hour breach notifications; patient-owned records with opt-in data sharing; AI bias/accuracy audits.
* **Resilience & Innovation**: 2% surge fund for emergencies; 1% innovation fund; five-year GAO reviews; a hard Aggregate Outlay Cap with Sector Targets and automatic rate adjusters; a free NHP Card for real-time eligibility.

---

*Prepared for legislative review and stakeholder briefings. Bill text is Sections 1–25; cross-references were checked in the review. Items marked PROVISIONAL, and values in [brackets], in the bill are open.*
