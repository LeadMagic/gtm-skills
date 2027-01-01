# Sending Platforms — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of ColdIQ Multi-Channel Cadence, Eric Nowoslawski's Cold Email Infrastructure, Jed Mahrle's Practical Prospecting, and Google Bulk Sender Guidelines.

## 1. Platform Selection Matrix (Smartlead vs. Instantly vs. Salesforge vs. Apollo)

Match the sequencer to your **sender volume, ESP mix (Google vs. M365), and CRM workflow**:

| Platform | Best-Fit Team | Core Strength | Watch-Out |
|---|---|---|---|
| **Smartlead** | Agencies & high-volume RevOps teams | Unlimited sender rotation, strong API/webhooks, ESP matching (Google->Google, Outlook->Outlook) | UI learning curve for non-technical reps |
| **Instantly** | Lean founders & growth teams | Fast campaign launch, built-in warmup pool, clean Unibox | Less granular API/custom-webhook control than Smartlead |
| **Salesforge** | Mid-market teams wanting AI + infra | Built-in Infraforge/Mailforge provisioning & multilingual AI | Newer ecosystem integrations |
| **Apollo** | All-in-one SMB prospecting + sequencing | Native database + dialer + sequence in one seat | Shared sending infrastructure; keep high-volume cold outbound off primary domain |

## 2. Mandatory Configuration Guardrails (Every Platform)

- **ESP Matching:** Enable provider matching (Google Workspace -> Gmail targets; M365 -> Outlook targets) where supported to lift inbox placement by `8%–15%`.
- **Disable Open Tracking:** Turn off pixel open tracking on cold outbound; measure **positive reply rate** and **bounce rate** instead.
- **Global Blocklist Sync:** Sync customer domains, open opportunities, competitors, and opt-outs across *all* campaigns via global blocklist before launching Step 1.
- **Staggered Sending:** Set `5–12` minute randomized delays between sends per inbox and cap daily volume at `25–35` cold emails/inbox.

## Operational Audit & Execution Checklist (`sending-platforms`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to ColdIQ Multi-Channel Cadence, Eric Nowoslawski Cold Email Infrastructure, Jed Mahrle Practical Prospecting, Google Bulk Sender Guidelines rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (User asks "which email sending platform should I use" or "Smartlead vs; User says "compare sending platforms" or "evaluate email tools" →; User wants to "migrate from Apollo to Smartlead" or "switch sending) and hands off cleanly to `adjacent GTM skills` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
