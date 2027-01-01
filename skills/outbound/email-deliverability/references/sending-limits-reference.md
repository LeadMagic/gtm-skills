# Sending Limits Reference

Extracted from `SKILL.md` to keep SKILL.md marketplace-efficient while preserving implementation depth.

## Table 1 — Official Google Workspace / Gmail Technical Sending Ceilings

Source: Google Workspace Admin Help (`https://support.google.com/a/answer/166852`, `https://support.google.com/a/answer/2956491`) and Gmail Help (`https://support.google.com/mail/answer/22839`).

| Account / Service | Technical Ceiling | Window & Enforcement Notes |
|---|---|---|
| Paid Google Workspace | **2,000 messages/day** (`1,500/day` for mail merge / multi-send) | Rolling 24-hour window (includes aliases and delegated sends). Exceeding limits blocks sending up to 24h while inbound continues. |
| Trial Google Workspace | **500 messages/day** | Paid limits unlock only after >= $100 cumulative spend and up to 75 days. |
| Free `@gmail.com` | **500 messages/day** | Rolling 24-hour window; stricter automated anti-spam throttling on cold outreach. |
| Google Workspace SMTP relay service | **10,000 messages/day** | For authorized server/app relay traffic; subject to Workspace tenant policies and spam thresholds. |

*Note: Per-domain bulk-sender rules (Google/Yahoo 2024, Gmail Nov 2025 enforcement ramp, Microsoft May 5, 2025 >5,000/day consumer threshold) apply at the **domain** level and are separate from per-mailbox cold-sending budgets.*

## Table 2 — Conservative Cold-Outbound Operational Budgets

These are **self-imposed deliverability safety budgets** to protect domain and inbox reputation—**not** vendor hard limits.

| Mailbox Provider | Operational Cold Budget | Notes |
|---|---|---|
| Google Workspace | **30–50 cold emails/inbox/day** | Recommended `30–40/day` for sustained sending; leaves headroom for replies and warmup. |
| Microsoft 365 | **30–50 cold emails/inbox/day** | Watch for aggressive outbound spam throttling on newer tenants. |
| Zoho Mail | **30–50 cold emails/inbox/day** | Depends on plan; free/entry tiers have lower technical ceilings. |
| Custom SMTP | Varies | Provider-specific; check terms of service and warm up gradually. |

Never mix cold outbound and transactional email (password resets, invoices, notifications) on the same domain—cold reputation hits will degrade transactional inbox placement.
