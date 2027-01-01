# Deal Desk — Framework Notes

Operational reference for `deal-desk` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

| Authority / Model | Operational Rule | Quantitative Threshold / Trigger |
|---|---|---|
| **Madhavan Ramanujam — Monetizing Innovation** | Price on willingness-to-pay (2x2: price sensitivity x differentiation), never cost-plus or competitor-minus | Select packaging (per-seat, usage, Good/Better/Best, flat-rate, enterprise custom) before quoting; avoid >15% unanchored price variance |
| **ValueSelling Framework** | Every price conversation must anchor to quantified current-state pain vs. future-state value | Business case must show conservative payback (<6–12 months) and >=3x ROI before presenting final commercial terms |
| **Force Management — Command of the Message** | Defend premium pricing through provable differentiation and required capabilities | Tie every discount tier to a documented, verifiable buyer capability or executive-sponsored business outcome |
| **Todd Caponi — The Transparency Sale** | Lead with known limitations and clear trade-off guardrails to accelerate buyer trust | Publish transparent give-get discount rules; never hide implementation or overage fees |
| **Eunice Buhler (G2) & Ironclad — Legal GTM** | Treat legal/procurement as a deal-velocity engine via pre-approved MSA variants and swimlanes | Run security questionnaire + DPA in parallel with commercial redlines; target <48h SLA on standard paper |

## Phase Decision Gates & Thresholds

1. **Phase 1 — Intake Gate:** Do not draft pricing or discount approvals until all 5 inputs are captured: deal size & stage, budget range, active competitors/pricing, champion strength & economic buyer (EB) access, and target close date.
2. **Phase 2 — Pricing Model Selection:** Match commercial structure to consumption pattern:
   - **Per-seat:** Collaborative workflows where value scales linearly with active users.
   - **Usage-based / Hybrid:** API, enrichment, or compute workloads with variable volume.
   - **Tiered (Good/Better/Best) or Enterprise Custom ($50K+ ACV):** Multi-team deployments requiring SLA, SSO, or custom procurement terms.
   - Run `scripts/pricing-margin-impact.py` to model gross margin, net ACV, and payback impact across discount/term scenarios.
3. **Phase 3 — Business Case Construction:** Quantify current-state labor/tool/risk cost, conservative future-state savings/revenue lift, total investment, payback period, and cost of inaction in `templates/business-case.md`.
4. **Phase 4 — Discount Authority & Give-Get Matrix:**
   - **0–10%:** AE discretion (standard negotiation; still require a give-get such as annual upfront payment or mutual close plan).
   - **10–20%:** Sales Manager approval (requires multi-year commit, competitive displacement proof, or case study rights).
   - **20–30%:** VP / CRO approval (strategic logo, expansion commitment, or referenceability).
   - **30%+:** CEO / CFO approval (exceptional platform or multi-year enterprise agreement).
   - Log every concession in `templates/discount-authority.md`; **zero unrequited discounts**.
5. **Phase 5 — Enterprise Security & Customer Data (GTM):**
   - **Discovery:** Confirm procurement/security timeline and share Trust Center URL.
   - **Evaluation:** Enforce synthetic/sandbox POC data; never ingest raw production PII without a signed DPA + security sign-off.
   - **Negotiation & Handoff:** Run DPA + MSA in parallel; complete `templates/customer-data-exchange-checklist.md` before CS handoff.

## Common Pitfalls to Prevent

1. **Discounting without a documented give-get:** Erodes ACV and trains buyers to ask for end-of-quarter cuts. Fix: require a signed concession (multi-year, upfront billing, case study, or expansion floor) for every % off list.
2. **Quoting price before establishing EB-validated ROI:** Makes list price feel arbitrary. Fix: validate current-state cost and payback math with the champion before sending an order form.
3. **Ignoring margin floor on usage/services-heavy deals:** High-discount + high-COGS deals destroy unit economics. Fix: verify contribution margin with `scripts/pricing-margin-impact.py`.
4. **Uncontrolled PII exchange in POCs:** Emailing CSVs or Slack-sharing customer data stalls InfoSec review. Fix: enforce approved secure upload + `templates/customer-data-exchange-checklist.md`.

## Artifact Quality Criteria

- [ ] Pricing model aligns with buyer value metric and ACV tier
- [ ] Business case quantifies current-state cost, future-state value, conservative ROI, and payback period
- [ ] Discount request specifies exact approval tier and signed buyer give-get concession
- [ ] Gross margin and multi-year ACV impact verified via `scripts/pricing-margin-impact.py`
- [ ] Security review, DPA timing, and customer data exchange boundaries documented for CS handoff

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Model pricing & margin | `scripts/pricing-margin-impact.py` | Offline net ACV, gross margin, and discount give-get simulator |
| Business case template | `templates/business-case.md` | ROI business case structure |
| Discount authority template | `templates/discount-authority.md` | Approval tier and trade documentation |
| Data exchange checklist | `templates/customer-data-exchange-checklist.md` | Pre/on/post-sale data exchange gates |
| Deep-dive references | `references/legal-gtm-playbook.md`, `references/gtm-data-exchange-playbook.md`, `references/security-questionnaire-deal-guide.md` | Legal velocity, data exchange SOP, and InfoSec timing |
