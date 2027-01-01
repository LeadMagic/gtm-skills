# Event Analytics — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Segment CDP event taxonomy, Amplitude/Mixpanel behavioral analytics, Avo governance, Intercom event-driven messaging, and Snowplow pipelines.

## 1. Segment / Avo — Event Naming & Taxonomy Standards

Clean product and GTM event analytics depend on strict **Object-Action** naming (`snake_case` or `Title Case`, never mixed):

| Rule | Standard Convention | Anti-Pattern (Reject) |
|---|---|---|
| **Event Name Format** | `object_action` (`workspace_created`, `invoice_paid`) | `clickedSignUpBtn`, `page1_done`, `UserCreated` |
| **Property Types** | Strongly typed (`string`, `number`, `boolean`, `ISO-8601`) | Sending `"199"` as string on Web and `199` as int on iOS |
| **Identity Resolution** | `anonymous_id` stitched to canonical `user_id` + `account_id` (`group`) | Firing events with email as primary key (breaks on email change) |
| **Schema Governance (Avo)** | Versioned tracking plan validated in CI before prod deploy | Ad-hoc `analytics.track()` calls added directly in PRs |

## 2. Amplitude / Mixpanel — Activation & PQL Signal Design

Events must map directly to **Aha! Moment** and **Product-Qualified Lead (PQL)** triggers:
- **Minimum Core Event Cap:** Keep the core GTM tracking plan to `15 – 25` high-signal events (`signup_completed`, `workspace_configured`, `teammate_invited`, `first_value_achieved`, `paywall_hit`, `upgrade_started`). Tracking `200+` UI click events creates noise and slows queries.
- **Account-Level Rollup (`group` call):** Every B2B SaaS event must carry `account_id` / `organization_id` so Amplitude, Mixpanel, and Intercom can trigger PQL alerts when `>= 3` users from one domain hit activation.

## 3. Snowplow / Intercom — Pipeline Reliability & Activation Loops

- **Dead-Letter Queue / Schema Rejections:** Monitor failed schema validations daily; alert if invalid-event rate exceeds `0.5%`.
- **Event-Driven Messaging (Intercom):** Trigger onboarding nudges only on **missing milestone events** (e.g., `workspace_created` without `first_value_achieved` within `48h`)—never on raw login counts.
