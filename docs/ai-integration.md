# AI Integration & Governance Framework

AI in Cheddar is a participant—not a manager. It observes, correlates, and augments while remaining transparent and accountable.

## Responsibilities by Layer
| Layer | AI Responsibilities | Human Responsibilities |
|:--|:--|:--|
| Mission Definition | Aggregate market data and telemetry for KPI validation; generate trend summaries. | Define intent and approve KPI changes. |
| Flow Initiatives | Correlate telemetry signals to detect drift and emerging Cheddars. | Interpret and prioritize findings. |
| Cheddar Tracks | Parse logs, group patterns, and suggest reproducible recipes. | Confirm causality and document impact. |
| Automation Briefs | Generate code/tests; run sandbox simulations. | Review, approve, and sign for production. |
| Personal Artifacts | Assist with reminders and documentation summaries. | Perform actions and sign completion — and originate: blockers, annotations, and questions travel up from this level; no position is receive-only. |

> **AI amplifies cognition; humans own consequence.**

## Prompt & Context Governance
```yaml
ai_session:
  context_source: "compiled prompt pack"   # visibility-scoped, freshness-checked (ai-layer-2026-12-10.md); the combined_context.yaml scheme is superseded
  prompt_scope:
    - "mission_definition"
    - "flow_initiative"
    - "cheddar_track"
    - "automation_brief"
  write_permissions:
    - "append_documentation_logs"
    - "suggest_tests"
  prohibited_actions:
    - "deploy_to_production"
    - "alter_signatures"
```

### Safeguards
- AI session logging with hashes tied to the artifacts used is the designed safeguard; built status lives in [current-state.md](current-state.md) — this page is not a build claim.
- Write permissions are explicit and scoped; production changes always require human signatures.
- Context is immutable for the duration of a session to prevent prompt drift.
