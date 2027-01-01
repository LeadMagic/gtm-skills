# Legal and Compliance Reference

> **Disclaimer (Not Legal Advice):** This document is provided by **Lead Magic Corporation** for general informational and educational purposes only. It is **not** legal, tax, accounting, financial, HR, or regulatory compliance advice, and using this repository does not create an attorney-client or professional-client relationship. Laws, thresholds, and enforcement guidance change frequently; consult qualified legal counsel in your relevant jurisdictions before launching outbound, enrichment, tracking, call-recording, or AI automation workflows. Consistent with the [MIT License](../LICENSE), Lead Magic Corporation provides this repository "AS IS", without warranty of any kind, and disclaims all liability arising from its use. See also [LICENSE-NOTES.md](../LICENSE-NOTES.md).

---

## 1. United States Federal Laws

- **CAN-SPAM Act (15 U.S.C. § 7701 et seq.)**: Applies to commercial email messages, including **B2B** commercial emails (there is no general B2B exemption). Requires accurate header and routing information, non-deceptive subject lines, clear identification of the message as an advertisement where applicable, a valid physical postal address, and a clear, conspicuous opt-out mechanism that works for at least 30 days and is honored within **10 business days**. *(Note: mailbox providers impose stricter bulk-sender rules—such as 48-hour one-click unsubscribe—which are separate from CAN-SPAM's statutory floor.)*
- **Telephone Consumer Protection Act — TCPA (47 U.S.C. § 227)**: Restricts automated dialing, artificial or prerecorded voice messages, and SMS/text marketing without the required level of prior consent. Requires honoring internal and National Do Not Call (DNC) lists and honoring consent revocation promptly.
- **FTC Act Section 5, Endorsement Guides & Final Rule on Consumer Reviews and Testimonials (16 CFR Part 465, effective October 2024)**: Prohibits unfair or deceptive acts or practices. Requires truthful, substantiated claims in marketing and competitive comparisons, clear disclosure of material connections in endorsements/affiliates, and prohibits fake or AI-generated deceptive reviews or suppressed negative reviews.
- **Telemarketing Sales Rule — TSR (16 CFR Part 310)**: Governs telemarketing calls, recordkeeping, DNC compliance, and misrepresentation prohibitions; certain B2B exemptions are narrow and subject to specific exclusions (e.g., misrepresentations remain prohibited).
- **Computer Fraud and Abuse Act (CFAA) & Platform Terms of Service**: Automated scraping, credential sharing, or bypassing technical access controls can violate platform Terms of Service and, depending on access authorization, trigger CFAA or state computer-crime exposure. Always verify data-collection methods and third-party terms before automating collection.

---

## 2. United States State Laws

### California Consumer Privacy Act / California Privacy Rights Act (CCPA / CPRA)
- **CPPA CPI-Adjusted Thresholds (effective January 1, 2025):** Applies to for-profit businesses doing business in California that meet any one of:
  - Gross annual revenue exceeding **$26.625 million** (adjusted from $25M);
  - Buying, selling, or sharing the personal information (PI) of **100,000 or more** California consumers or households annually; or
  - Deriving **50% or more** of annual revenue from selling or sharing California consumers' PI.
- **No B2B or Employee Exemption:** California's temporary B2B and HR/employee exemptions **expired on January 1, 2023**. Business contact data, prospect enrichment records, and B2B CRM records of California residents are subject to full CCPA/CPRA notice, access, deletion, correction, and opt-out rights.
- **Global Privacy Control (GPC):** Businesses subject to CCPA/CPRA must recognize browser/device **GPC signals** as a valid request to opt out of the sale or sharing of personal information (including cross-context behavioral advertising).
- **Private Right of Action:** CCPA/CPRA provides a statutory private right of action (with statutory damages) specifically for certain **data breaches** resulting from a failure to maintain reasonable security procedures and practices.

### Multi-State US Comprehensive Privacy Laws
- States with enacted comprehensive privacy statutes include **VA, CO, CT, UT, TX, OR, FL, MT, DE, IA, NE, NH, NJ, TN, MN, MD, IN, KY, and RI** (with varying effective dates and applicability thresholds).
- **Key Operational Differences:** Unlike California, most other US state privacy laws currently retain **B2B and employment exemptions**, though scope, sensitive-data opt-in consent requirements, universal opt-out / GPC recognition mandates (e.g., CO, CT, TX, OR, MT, DE, NJ, NH, NE, MN, MD), and data-broker registration laws (e.g., CA, VT, TX, OR) vary significantly by state.

### US All-Party (Two-Party) Call Recording Consent States
- Federal law sets a one-party consent baseline, but **all-party consent states** generally require consent from **every participant** before recording a phone call or conversation (commonly cited jurisdictions include **CA, CT, DE, FL, IL, MD, MA, MI, MT, NH, PA, and WA**, subject to state-specific nuances such as in-person vs. electronic communications).
- For cold calling, sales dialers, and AI call-recording / transcription tools, implement pre-call disclosure prompts, automatic state/area-code routing rules, or counsel-approved consent flows before recording.

---

## 3. European Union / EEA & United Kingdom

- **GDPR (Regulation (EU) 2016/679) & UK GDPR:** Requires a valid **lawful basis** for processing personal data (e.g., explicit consent or documented **Legitimate Interest** supported by a Legitimate Interest Assessment / LIA), respect for data-subject rights (objection, erasure, access, restriction), data minimization, and cross-border transfer safeguards.
  - **Article 14 Notice (Third-Party Enriched Data):** When personal data (such as B2B work emails or phone numbers) is obtained from a third party rather than directly from the individual, Article 14 generally requires providing privacy notice information **within a reasonable period and no later than 1 month (30 days)**, or at the time of first communication if earlier.
- **ePrivacy Directive & National B2B Rules:** National implementations of electronic marketing rules differ sharply across Europe—even for B2B outreach:
  - **Germany (UWG § 7):** Generally requires **prior express opt-in consent** for unsolicited commercial email and cold telephone calls in B2B contexts (with narrow exceptions for existing customer relationships).
  - **United Kingdom (PECR + UK GDPR):** Permits B2B email outreach to **corporate subscribers** (e.g., limited companies) on an opt-out basis provided sender identity and a valid opt-out are included, while sole traders/partnerships are treated like individuals; outbound B2B telemarketing must screen against the **TPS (Telephone Preference Service)** and **CTPS (Corporate Telephone Preference Service)**; and underlying processing still requires a valid UK GDPR lawful basis.
- **EU AI Act (Regulation (EU) 2024/1689):** Establishes phased compliance obligations across **2025–2026**:
  - **February 2025:** Prohibited AI practices take effect.
  - **August 2025:** General-Purpose AI (GPAI) model obligations and governance rules apply.
  - **August 2026:** Broad transparency obligations (including AI interaction/synthetic content disclosures) and **high-risk AI system** requirements (including AI used in **recruiting, candidate screening, and HR/workplace management**) apply.

---

## 4. Canada

- **Canada's Anti-Spam Legislation (CASL):** One of the strictest commercial electronic messaging (CEM) regimes globally. Sending a CEM generally requires either **express opt-in consent** or a narrowly defined **implied consent** basis—such as an **Existing Business Relationship** (typically within 2 years of a transaction or 6 months of an inquiry) or the **conspicuous publication** rule (where the recipient's work address is publicly published without a no-solicitation statement and the message is directly relevant to their business role). Every CEM must clearly identify the sender, include valid contact details, and provide a working unsubscribe mechanism honored promptly (within 10 business days).

---

## 5. Operational Checklist Before Executing GTM Workflows

1. **Verify jurisdictional scope** based on where prospects and customers are located—not only where your company is incorporated.
2. **Maintain suppression and opt-out hygiene** across all email, SMS, phone, and ad-audience tools.
3. **Honor universal opt-out / GPC signals** on web properties and tag/pixel deployments.
4. **Gate call recording** behind counsel-approved consent disclosures.
5. **Review vendor terms and data provenance** before enriching, scraping, or feeding third-party data into automated sequences or AI models.
