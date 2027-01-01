# Executive Operating Cadence — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented executive operating methodologies. Authors and books are cited for educational reference only and do not imply endorsement.

## 1. Colin Bryar & Bill Carr — *Working Backwards* (WBR & Narrative Memos)

**Core Premise:** Slides hide fuzzy thinking behind bullet points and formatting. Written narratives force clear causal reasoning, while WBRs keep leaders anchored on weekly operational reality.

| Ritual | Frequency | Format | Primary Purpose |
|---|---|---|---|
| **WBR (Weekly Business Review)** | Weekly (45–60 min) | Automated KPI deck (no prose) | Spot Red/Amber anomalies in leading/lagging metrics |
| **MBR (Monthly Business Review)** | Monthly (90 min) | 2- to 6-page narrative memo | Diagnose 1–2 structural bottlenecks and decide trade-offs |
| **Internal GTM QBR** | Quarterly (3–4 hours) | Pre-read + OKR scoring | Grade OKRs, reallocate budget/headcount, set next-Q bets |

## 2. Andy Grove — *High Output Management* (Leading Indicators)

**Core Premise:** Output metrics (Closed-Won ARR) are already locked by the time you measure them. Executive reviews must pair every lagging metric with a leading indicator:
- **Lagging:** Net New ARR → **Leading:** Qualified Stage-2 Pipeline Created/Week, AE Discovery-to-Demo Conversion.
- **Lagging:** Gross Retention → **Leading:** Time-to-First-Value (TTFV), 30-day Executive Sponsor engagement.

## 3. Matt Mochary — *The Great CEO Within* (Meeting & Decision Hygiene)

**Core Premise:** High-trust teams separate *information sharing* (async pre-read) from *decision making* (live meeting):
1. **Pre-read deadline:** 24 hours before meeting; 10–15 minutes silent read at meeting start.
2. **Exception-only agenda:** Green items are acknowledged async; live time goes strictly to Red/Amber blockers.
3. **Decision Log:** Every decision records `Decision`, `Single Owner`, `Date`, and `Review Trigger` (the condition under which the team revisits the call).

## 4. Worked Hypothetical Example: Series B GTM WBR Exception

- **Metric:** Enterprise Outbound SQLs/Week (`Target: 18`, `Actual: 11`, `Variance: -39%`, **Status: RED**).
- **Root Cause:** SDR connect rate on VP Finance titles dropped from `6.2%` to `2.8%` after switching dialer caller-IDs; 40% of sequences lacked mobile numbers.
- **Corrective Action & Owner:** Re-register STIR/SHAKEN caller IDs and enable waterfall mobile enrichment on Tier-1 accounts (`Owner: Director of Sales Dev`, `Due: Friday 2026-05-08`).
- **Decision Log Entry:** `DEC-014 | 2026-05-04 | Reallocate $8k/mo from display retargeting to mobile enrichment for Enterprise SDR pod | Owner: VP Marketing | Review Trigger: 2026-06-01 SQL recovery >= 16/wk`.
