# Build-out integration + fixes — 2026-12-10 night

David: "Build out cheddar as much as you can and keep testing with
harness and creating different types of orgs and shapes", "Basicly
fuzz the product logic" [sic], documentation/purpose, AI
translations/prompts scoped by level, running real-time threat
model like KPIs. Six lanes from `e08174c` merged in order (engine
b0bfaa1, AI a15b4d6, threat 24ed272, shapes 6918da4, fuzz f8eb6f1,
docs c00bdcc); conflicts only in `schema.py` append blocks +
ENTITY_TYPES, resolved as delimited unions (75 types incl.
BlockerResolutionAct). `feat/unified-chrome` NOT merged; conflict
surface is webui/app.py + base.html/CSS (engine touched app.py).

## Wiring

`src/cheddar/integration.py`: threat hooks inside the caller's
transaction — closure and KPI-threshold automatic; incident/
blocker/external-participant/AE-foreign model-level facts in
org-scope models, no guessed subject/proposal; signed and legacy
measurements both. `threat_sections(store)` feeds the prompt
compiler's `extra_sections` with scoped threat context only.
`discovery.search_records` allowlist-scoped: threat/translation/
prompt/key/signature never searchable, dispatch-linked requires
visible_to, no seat = public identity only. Canary-tested.
Org-shapes AE adapter drives real HTTP exposure; fuzzer AE hook
ACTIVE (ExposureAct/EffortRecord/ChainTransferAct/ForkAct).

## Fixes per finding

- FUZZ-01 descendants seen-set. 02 chart write validation (org,
  parent same org, no second root, self/cycle, coordinator),
  tolerant reads. 03/12 single BEGIN IMMEDIATE service transactions,
  validate kinds/days, real timestamps 1970-2200. 04/05 store
  refuses duplicate immutable ids and identity changes on mutable
  records; dispatch creation refuses existing id. 06 identity_hash
  (below). 07 resolved terminal everywhere incl. legacy blocker.
  08 one closure. 09 loop-state guards. 10 extension needs pending
  request. 11 days bounded (loop 1-3660, grant 1-366). 13 multiline
  blocker JSON form, old 3-line still parses. 14 BlockerResolutionAct
  lifecycle (+ honest legacy migration acts). 15 KPI self/cycle
  refused, legacy cycles named orphans. 16 finite only. 17 owner
  must exist. 18 transactions serialize check-then-sign-then-put
  across connections; 20/20 race rounds clean. Corpus 24/24, all
  xfails retired.
- Shapes (3) unkeyed dispatch refused; raw cross-org refused.
  (2) telemetry to manager + ancestors PASS; custody escalation
  UNRULED. (1) zero-working-window still FAIL, remedy UNRULED.

### FUZZ-06, no migration

`content_hash` unchanged = snapshot hash; every live record and
signature stands, no DB rewrite. New signatures/lineage over
mutable records cite `identity_hash` (type + immutable fields).
Legacy Dispatch citations verify exactly (3 state snapshots).
SignatureRequests pin their target hash at request time and are
verified as pinned. Remaining: other mutable types' legacy
snapshot citations are current-only (none were cited by hash in
code paths); a future state-as-acts record shape is David's call.

## Verification (this VM, real GPG; contention noted)

- Full suite: 406 passed + 1 fixture failure fixed and re-passed
  (407 total; final rerun number in the lane report).
- Fresh fuzz: 24 seeds x 40 = 960 acts, 0 violations; 16 invalid
  orgs all refused; concurrency 5 scenarios x 4 = 20 rounds,
  0 broken; HTTP 8 seeds x 30, 0 violations.
- Org shapes full 15: 132 PASS, 1 FAIL (zero-window, unruled
  remedy), 7 INCONCLUSIVE model gaps/unruled custody.
- Multi-seat harness: PASS, findings=0.

## David rulings queued (numbered)

1. Zero-working-window loop: (a) window-aware close, (b) zero-budget
   refusal at carve, (c) distinct never-in-window act, (d) calendar
   span + net budget only (AG literal).
2. Custody past absent manager: (a) none, (b) dotted-line capacity
   act, (c) skip-level appeal/acting record.
3. Decline effect; self-dispatch; closure over open blocker;
   returns before acceptance; vacant holders; sweep-clock trust.
4. Decline record type; utilisation grain; holiday/PTO source;
   KPI authority default if owner-only is too tight.
5. Lateral beside/upward inside an org vs AE-only lateral.
6. Threat UI + detail policy default (owner_chain) confirmation;
   AI model adapter choice; PURPOSE.md draft adoption.
7. State-as-acts record shape someday vs identity_hash standing.

## Gaps

Threat UI, BE dotted lines, occupancy/acting/rotation/joint,
external HTTP, typed rollup derivation, budget coverage, exposure
expiry, cadence period filtering, unsigned legacy blocker Python
path + unsigned blocker resolution, GPG-in-transaction contention,
demo seat switcher/verbose are dev-only. Instrument failure was
kept distinct from verdicts throughout.
