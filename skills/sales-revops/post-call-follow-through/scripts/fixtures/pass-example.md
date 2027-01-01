# Post-Call Follow-Through: Acme Logistics — 2026-12-30

## Call Metadata & Outcome Classification

| Field | Value |
| :--- | :--- |
| **Account** | Acme Logistics |
| **Call Date** | 2026-12-30 |
| **Call Type** | Technical Discovery & Security Review |
| **Buyer Attendees** | Maya Chen (VP Operations), Marcus Reid (Head of IT) |
| **Seller Attendees** | Jesse Ouellette (AE) |
| **Outcome Classification** | Advance |
| **Outcome Evidence** | 38:12 — Maya Chen confirmed pilot kickoff review for 2027-01-06 with VP Ops |

## Buyer-Facing Recap Email

**Subject:** Acme Logistics + LeadMagic: Pilot scope & staging credentials (2026-12-30)

Hi Maya and Marcus,

Thanks for walking through your warehouse dispatch latency targets today. Sharing our agreed scope so we stay on track for the 2027-01-06 pilot review.

**What we aligned on:**
- Pilot scope covers 3 East Coast hubs before national rollout (14:20)
- Okta SAML SSO and SOC2 Type II review are required before production cutover (27:45)

**Next steps:**
- **Jesse Ouellette** (Seller): Share sandbox API credentials for staging test by **2027-01-02** (31:10)
- **Maya Chen** (Buyer): Confirm VP Ops availability for pilot kickoff by **2027-01-04** (38:12)

**Open questions to confirm before 2027-01-05:**
- Does Marcus need IP allowlisting enabled on the staging environment?

Best,
Jesse

## Reviewable CRM Field Diff

| Object.Field | Current CRM Value | Proposed Value | Action | Transcript Evidence |
| :--- | :--- | :--- | :--- | :--- |
| `Opportunity.NextStep` | Technical call scheduled | Pilot kickoff review on 2027-01-06 | Update | 38:12 — "Let's lock Jan 6 for the pilot kickoff" |
| `Opportunity.CloseDate` | 2027-01-31 | 2027-01-31 | Confirm | 40:05 — "We still target Q1 go-live end of Jan" |
| `Opportunity.EconomicBuyer` | Blank | Maya Chen, VP Operations | Add | 08:15 — "I hold the ops tooling budget for East Coast" |

## Action Items & Commitment Ledger Update

| ID | Owner | Side | Action | Due Date | Status | Transcript Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| C-103 | Jesse Ouellette | Seller | Share sandbox API credentials for staging test | 2027-01-02 | open | 31:10 — "I will send staging keys by Jan 2" |
| C-102 | Maya Chen | Buyer | Confirm VP Ops availability for pilot kickoff | 2027-01-04 | open | 38:12 — "I'll confirm calendar slot by Jan 4" |

## Internal Handoff & Risk Notes

- **Stakeholder Dynamics:** Maya is actively championing the 3-hub pilot; Marcus is neutral and focused purely on Okta SSO and IP allowlisting.
- **Technical / Security Prerequisites:** SOC2 Type II delivered; Okta SAML metadata needed before production.
- **Commercial / Procurement Signals:** Standard MSA preferred; legal review takes 5 business days.
- **Next-Call Objective:** Obtain signed pilot success criteria and confirm production security sign-off date.
