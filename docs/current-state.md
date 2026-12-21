# Current state

Honest status as of 2026-12-21, read from code at `c12b997`
(main) and the dated records cited. `src/` and `tests/` are
unchanged since `0159e64` (2026-12-11); the commits since are
docs, the public site source (`site/`), and the docs PDF builder
(`tools/`). Cheddar has never
been run by a real organisation. A demo with a fictional org exists
behind authentication; it is not production and never public
writable. Demo conveniences — seat switcher, verbose logging, demo
key custody — are dev-only and named as such.

Test evidence: 428 tests collected 2026-12-14. Full suite run
2026-12-14: 428 passed in 424s. Re-run 2026-12-21 against code
unchanged since: 428 passed in 395s; lint
`run_all.py --examples --strict` ALL CHECKS PASSED, 0 errors.
Earlier dated evidence: 2026-12-10 build-out integration reported
the full suite passing after one fixture fix, fresh fuzz 960 acts
with 0 violations, org shapes 132 pass / 1 fail (zero-working-window,
remedy unruled) / 7 inconclusive, multi-seat harness pass
([integration-2026-12-10.md](integration-2026-12-10.md)). The demo
was verified 2026-12-10 at a pinned SHA with 304 tests and an
anonymous-access perimeter check; a signed-in browser walk was not
performed then.

## Built

- Org chart, human and agent positions, coordinator and delegation
  for agents, founding, founder-countersigned human keys (H5,
  2026-12-11), sponsored scoped expiring external participants.
- Truckles, forwarding core, accept-local, carving with coverage
  and slots, SOW terms, cadence kinds, vision lifecycle acts.
- Loops: typed defaults with org posture winning, signed override
  requests, manager extension decisions, telemetry, null reports,
  annotation, ledger, explicit sweep with system auto-close, sweep
  CLI and timer units (not installed).
- Returns, questions as holes, blockers and stinky state,
  originator-only closure refused over holes, derived mailbox,
  visibility-gated reads and allowlist-scoped search.
- Typed KPIs and signed measurements, owner-only authority by
  default; cascade still sums — declared rollup is stored, not yet
  derived; cadence measurements are not period-filtered.
- Foreign truckles, built 2026-12-10 night: signed exposure and
  dual telemetry, masked fork and merge-back, scope and transfer,
  HR-subject denial, raw cross-org dispatch refused.
- AI layer: translation proposals as drafts until the accountable
  human signs, labelled template fallback, deterministic
  freshness-checked prompt compiler scoped by visibility.
- Running threat model engine with signed-act hooks; no threat UI.
- Stock GPG signing, hash lineage with identity hashes, single
  transactions on SQLite, causal sequence, time model, incidents,
  intake, publication, river cases, releases, decisions, chat capture.
- CLI loop walk, mailbox web UI, lint tooling, multi-seat harness,
  org-shapes harness, logic fuzzer. See [getting-started.md](getting-started.md).
- Public site source (2026-12-14): `site/build.py` generates the
  Cheddar section of the TableX static site from the manifesto,
  features, and `site/graphs.json` (animated level graphs, honest
  built/designed status per graph, reduced-motion respected);
  publishing runs through TableX's route only and David sees the
  preview before anything goes live — the generator is built, the
  site is not self-published from this repo.
- Docs PDF builder (2026-12-14): `tools/build_docs_pdf.py`
  (documentation and manifesto PDFs in `docs/`).

Evidence pointers: `src/cheddar/`, `tests/`, `harness/`,
[workflow-and-logic.md](workflow-and-logic.md),
[buildout-2026-12-10.md](buildout-2026-12-10.md),
[ai-layer-2026-12-10.md](ai-layer-2026-12-10.md),
[threat-model-2026-12-10.md](threat-model-2026-12-10.md),
[sweep-h4-h5-m5-m6-2026-12-11.md](sweep-h4-h5-m5-m6-2026-12-11.md).

## Designed, not built

Values records and diagnosis; explicit human/AI pairing record;
two-realizations carriage and the variance diagnostic (CONTINUO
doctrine, ruled 2026-12-21 — [continuo-doctrine.md](continuo-doctrine.md)
§3–§4; no code exists);
outcome/feature typing, conversion records, feature-outcome miss
state; prompt problem-correction loop in full; MCP transport;
hosted SSO-bound production identity and key custody; matrix dotted
lines and capacity allocation; entitlement; starter templates;
calendars and PTO; prototype promotion workflow; dashboards in
full; installed scheduler; threat UI; typed-KPI rollup derivation;
budget-coverage arithmetic; exposure expiry; acting/delegate for
truckles; occupancy, vacancy, on-call rotation, joint appointments;
external-participant HTTP; product/codebase index; TableX
integration. Postgres later: SQLite first, Postgres on
DigitalOcean when it is working well and a box is built for it.

## Open rulings and gaps

From [integration-2026-12-10.md](integration-2026-12-10.md) and
[workflow-and-logic.md](workflow-and-logic.md), still David's:
zero-working-window loop remedy; custody past an absent manager;
decline effect, self-dispatch, closure over an open blocker,
returns before acceptance, vacant holders, sweep-clock trust;
utilisation grain and aggregate thresholds; holiday/PTO source;
KPI authority default if owner-only is too tight; lateral
beside/upward inside an org versus exposure-only lateral; threat UI
and detail policy; AI model adapter choice; state-as-acts versus
identity hash standing; PURPOSE.md wording questions.

Known code gaps, not rulings: no reopen function; a stinky tree
with no question hole can close; legacy unsigned blocker path on
the Python surface and unsigned blocker resolution; masked-fork
leak check is exact-substring only; key rotation and revocation not
modelled; GPG inside the transaction is the contention cost;
some docstrings predate the engine. (Corrected 2026-12-21: the
`docs/invariants.md` implementation-status table, which predated
the build-out and named enforcement files that do not exist, has
been rewritten from the code reading in
[workflow-and-logic.md](workflow-and-logic.md); the root README's
stale status table was already removed 2026-12-14 and it points
here.)

## Build discipline

TDD: failing test before code, red to green evidence in the
completion claim. Instrument failure is inconclusive, never a
verdict about the subject. File verification with a manifest is the
last step of jobs that create or edit files.
