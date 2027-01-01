# Usage-Based AI Pricing — Framework Notes

## 1. Hybrid Commit + Drawdown Architecture (Poyar & Metronome)

Pure pay-as-you-go creates revenue volatility for the vendor and budget anxiety for CFOs. Pure seat pricing caps expansion and exposes gross margin to heavy inference users. The industry-standard pattern is **Hybrid Base + Commit Pool**:
1. **Platform / Base Fee:** Predictable ARR floor covering core seats, SSO, and support.
2. **Prepaid Credit Commit:** Annual or quarterly dollar commit converted to credits at a volume-discounted rate (`Effective Rate = Committed Spend / Included Credits`).
3. **Drawdown & Rollover:** Draw down oldest/expiring credits first. State an explicit **Rollover / Expiry Rule** (e.g., unused monthly credits expire; annual commits allow 15% rollover upon renewal).
4. **Overage Rating:** Once the commit pool hits 0, meter overages at `Overage Rate` (typically 1.15x–1.35x the commit effective rate) with Stripe/Metronome 80% and 100% webhook alerts.

## 2. P50 / P95 / P99 Inference Margin Stress Test

Never price an AI unit on mean (P50) token consumption alone. Agentic retries, long-context RAG, and tool calls create fat-tailed P95/P99 costs:
- `Gross Margin % = ((Unit Price - Unit Cost) / Unit Price) * 100`
- Require `Unit Price > P95 Unit Cost` for every standard unit. If P99 goes negative, enforce per-run step caps or model-routing fallbacks.

## 3. Worked Hypothetical Rate Card & Margin Example

*Note: All numbers, rates, and personas below are hypothetical examples for planning.*

- **Unit:** 1 AI Research Brief (`1 Credit` @ `$0.50` commit effective rate; `$0.65` overage rate).
- **Commit Tier (Growth):** `$12,000` annual commit -> `24,000` included credits (`$0.50/credit`); unused credits expire at term end (0% rollover).
- **Unit Margin Scenarios (Unit Price = `$0.50`):**
  - **P50:** Cost `$0.08` -> Gross Margin `84.0%`
  - **P95:** Cost `$0.22` -> Gross Margin `56.0%`
  - **P99:** Cost `$0.41` -> Gross Margin `18.0%`
- **Migration Guardrails (vs legacy $1,000/mo flat seat bundle):**
  - **Low persona** (800 credits/mo): `$400/mo` (-60%, minimum platform floor `$500/mo` applies)
  - **Median persona** (2,000 credits/mo): `$1,000/mo` (0% neutral)
  - **High persona** (4,500 credits/mo): `$2,250/mo` (+125%, 90-day transition cap at +35%)
