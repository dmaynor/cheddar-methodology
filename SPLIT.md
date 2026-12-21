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
   methodology's documents currently have no *general* mechanical
   checker of their own. **Follow-up (filed in docs/NEXT_STEPS.md,
   "Split follow-ups (2026-12-21)"): a docs checker for the
   methodology, or a cross-repo CI that runs it — NOT DONE in the
   split lane.** First instalment landed 2026-12-21 under
   D-2026-12-21-TEST-HOME: the classification-completeness check
   (item 5 below) now lives in this repo and runs in its CI — one
   document mechanically checked; the general checker remains open.
3. **The site generator and PDF builder live in cheddar-app** (`site/`,
   `tools/`) and read this repo's `docs/` at build time (`docs/MANIFESTO.md`,
   `docs/features.md`, and the docs set generally). Recorded as a
   dependency in cheddar-app's SPLIT.md; resolving it is a filed
   follow-up there, not done in this lane.
4. **AGENTS.md** (agent guidance for implementing tooling) has its
   primary home in cheddar-app. It is stale in the same family the
   2026-12-21 coherence pass flagged; not edited in this lane.
5. **One app test read a file from this repo — RESOLVED
   2026-12-21.** cheddar-app's
   `tests/test_classification_completeness.py` read
   `docs/principle-vs-posture-classification.md` here, and its 9 tests
   failed in the app repo on the missing file. By David's ruling
   (2026-12-21; DECISIONS **D-2026-12-21-TEST-HOME**) the test moved
   to this repo, where its subject lives: it now sits at
   `tests/test_classification_completeness.py` here, runs in this
   repo's CI (`.github/workflows/ci.yml`), and passes 9/9 against the
   real table, planted fixtures included. The seam is closed; the
   classification table is load-bearing for *this* repo's suite now,
   which is where the load belongs.
