# SPLIT — how this repo was separated from cheddar_framework

**Date:** 2026-12-21 · **Ruling:** David, 2026-12-21 — "create two new
repos… Cheddar-methodology maybe and then cheddar app. Separate the
methodology from the app." · **Source:** dmaynor/cheddar_framework @
`c1999a7c19242b108e29431b3ae44554512d9ebf`, snapshot, no history surgery.
The combined history remains intact in cheddar_framework, the archive of
record; nothing was deleted there.

## What lives here (methodology / doctrine)

`docs/` (the full document framework, including DECISIONS, NEXT_STEPS,
invariants, MANIFESTO, PURPOSE, concepts, domain model, dispatch protocol,
CONTINUO doctrine, posture examples, ADRs, bannered legacy stubs, and the
docs PDFs), `lessons/` (the certified-terms dictionary), `governance/`
(policy definitions), `examples/` (planned narrative examples),
`ai_audit/` and `artifacts/` (specification READMEs for planned
structures), `ground_truth_audit.yaml` (the 2026-01-06 truth audit
record), `LICENSE` (Apache-2.0).

## What lives in cheddar-app (the tool)

`src/`, `tests/`, `schemas/`, `lint/`, `registry/`, `roles/`, `harness/`,
`ops/`, `tools/`, `site/`, `pyproject.toml`, `.github/`, `AGENTS.md` —
see that repo's SPLIT.md for the full classification table.

## Cross-repo dependencies (named, not hidden)

1. **Code references inside these docs.** Many documents cite app paths
   (`src/cheddar/…`, `lint/run_all.py`, `site/build.py`). Those paths now
   live in cheddar-app. The citations stand as written — they are the
   historical and status record — and this note is the standing
   cross-reference: read any code path here as cheddar-app at the source
   commit or later.
2. **Docs validation.** The lint suite (`lint/run_all.py --examples
   --strict`) validates the *schema examples* in cheddar-app's
   `schemas/examples/`; it has never linted this repo's prose. So the
   methodology's documents currently have no mechanical checker of their
   own. **Follow-up (filed in docs/NEXT_STEPS.md, "Split follow-ups
   (2026-12-21)"): a docs checker for the methodology, or a cross-repo CI
   that runs it — NOT DONE in the split lane.**
3. **The site generator and PDF builder live in cheddar-app** (`site/`,
   `tools/`) and read this repo's `docs/` at build time (`docs/MANIFESTO.md`,
   `docs/features.md`, and the docs set generally). Recorded as a
   dependency in cheddar-app's SPLIT.md; resolving it is a filed
   follow-up there, not done in this lane.
4. **AGENTS.md** (agent guidance for implementing tooling) has its
   primary home in cheddar-app. It is stale in the same family the
   2026-12-21 coherence pass flagged; not edited in this lane.
5. **One app test reads a file from this repo.**
   cheddar-app's `tests/test_classification_completeness.py` reads
   `docs/principle-vs-posture-classification.md` here. Until that test
   or table gets a decided home (follow-up recorded in cheddar-app's
   SPLIT.md item 3), that one document is load-bearing for the app's
   test suite — edits to it should be made knowing the app tests
   against its table.
