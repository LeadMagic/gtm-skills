# Headless Support — Framework Notes

Operational reference for `headless-support` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Intercom** — Fin AI Agent and Resolution Bot
- **Zendesk** — AI Agents and Answer Bot
- **Plain — API-first headless support and BYOAI via MCP** — Model Context Protocol — tool servers for agent-safe CRM and enrichment access.
- **Ada** — Conversational AI for Support
- **Forethought** — AI-First Customer Support
- **Amazon** — Working Backwards (deflection reduces cost and improves CSAT)

## Process & Threshold Guardrails

- **Phase 1: Knowledge Base Architecture**: Follow the phase sequence and verify inputs before advancing.
- 1. Title = the exact question customers ask: "How do I connect my CRM?" not
- 2. Answer in first paragraph (no fluff, no "In this article we'll cover...")
- 3. Screenshots for every step (Loom video for complex workflows)
- 4. "Next steps" section: related articles, contact support if stuck
- 5. Updated monthly — stale KB articles erode trust
- **Phase 2: AI Agent Deployment**: Follow the phase sequence and verify inputs before advancing.
- 1. Run 50 historical tickets through AI agent
- **Phase 3: In-Product Self-Serve**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Automated Triage and Routing**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **AI agent launched too early.** 5 help articles and an AI agent = 70% wrong
2. **No escape hatch.** AI agent that can't escalate to human is a customer
3. **AI persona mismatch.** A chirpy, emoji-filled support bot for an
4. **Not measuring CSAT per channel.** If AI CSAT is 3.8 and human CSAT is 4.5,
5. **Static knowledge base.** Articles written once and never updated become
6. **Deflection as the only goal.** "100% deflection = 0 support tickets" sounds

## Artifact Quality Criteria

- [ ] Output matches the user's stated request
- [ ] Named frameworks or sources are reflected in the recommendation
- [ ] The deliverable is specific enough for an agent to execute
- [ ] Any assumptions, risks, or dependencies are explicit
- [ ] No unsupported claims, invented facts, or private/internal references are included

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/byoai-headless-stack.md` | Domain reference material |
