# Cheddar workflow and logic

What the code does after the 2026-12-10 build-out integration
(base `e08174c` + six lanes + fixes), plus clearly
marked specced work. Code is truth here; where a docstring and
behaviour disagree, behaviour wins and the disagreement is
named in the gap pass. Decisions: `docs/DECISIONS.md`.
Purpose: ruled in `docs/domain-model.md` §Purpose (A8, 2026-12-04); `docs/PURPOSE.md` is a draft rendering of it whose wording questions remain open.

## Terms

| Term | Meaning |
|---|---|
| Position | A node in the org chart, `human` or `agent`. Work is addressed to positions, not loose people. |
| Truckle | The signed package / self-contained SOW envelope for one dispatch: forwarding core, acceptance criteria, root, originator, kind, cadence, loop length, parent ID+hash, KPI. Children are linked dispatches under one root at base. |
| Forwarding core | Immutable intent that travels verbatim down the chain (R, INV-063). AI drafts sit beside it, never replace it. |
| Accept-local | Built: signed offer + accept/decline, never in the forwarding core. |
| Carving | A recipient who has signed acceptance splits work to direct reports. No “slicing” operation exists. |
| Coverage | Built: carve declaration; carved+retained must equal the whole; uncarved/carved_unaccounted visible; slots RETURNED/BLOCKED/OUTSTANDING derived. |
| Hole | A named missing thing, not silence. At base: a question return not followed (causally) by a work return on that dispatch; also missed briefings / unacknowledged announcements in their modules. |
| Loop | One time-boxed period on a dispatch. Default 3 days, org-definable. |
| Custody | Holder while a loop is `open`; manager when `returned_to_manager`. |
| Originator | Root truckle's creator; ultimate closing authority. |
| Current owner | Owning-chain manager for telemetry, not holder/helper (chain-slice reading). |
| Foreign truckle | Built (AE): signed scoped revocable exposure, dual telemetry, anti-hijack effort record with no content field. BA masked fork, AZ scope/transfer built too. |
| Stinky | Dispatch state for blocked/problematic (INV-040). |

## Org and positions

`Org` (slug, name), `Position` (org, title, kind, parent,
optional timezone+working window together), `KeyRegistration`,
`Mission` — `src/cheddar/schema.py`, `founding.py`.

- Agent positions require `coordinator_position_id` and a
  `delegation_note`; human positions must carry neither.
- Founding state is derived: until a second human exists whose
  key registration the founder countersigned.
- Above/below/beside are computed from parent links, never
  stored (`loop.ancestors/descendants/direction_of`).
- External participants are sponsored, scoped, expiring, and
  are not chart positions (`intake.py`, O-09).
- Chart writes validate org/parent/coordinator/no second root/no cycle (FUZZ-02); reads tolerate legacy charts. Raw cross-org dispatch is refused; cross-org work is signed AE exposure/fork/transfer only. Unkeyed positions cannot dispatch. Matrix
  dotted lines, signed org posture profile, starter templates,
  entitlement, MCP transport: specced, not built.

## Truckle lifecycle

Dispatch state is only `active | resolved | stinky`. Acceptance,
holes, custody and telemetry are acts/derivations, not extra
dispatch states.

```mermaid
stateDiagram-v2
    [*] --> active: dispatch_create (+Truckle +loop)
    active --> active: signed acceptance
    active --> active: carve child (direct report, after acceptance)
    active --> active: work / questions / decline / null_report return
    active --> stinky: blocker filed
    stinky --> active: named unblocker unblocks
    active --> resolved: root originator ClosureAct, no holes
    stinky --> resolved: originator closure if no question holes
    resolved --> [*]
```

| Transition | Actor | Guard in code |
|---|---|---|
| create root | any known position | Downward only to a direct report (skip-level refused); upward/beside not gated by `validate_downward`; cadence root must name a known KPI |
| carve child | parent recipient | Direct report only; signed AcceptanceAct on parent; parent not resolved; forwarding core/root/originator inherited, parent hash recorded |
| accept | recipient | Active only; signature verifies against registered key; repeat acceptance is idempotent |
| return | recipient | Not resolved; signed `dispatch/kind/body`; kinds `work, questions, decline, null_report, blocker`; **never resolves** |
| block | holder (HTTP) | Unblock condition required, unblocker known, signed; dispatch → `stinky` |
| unblock | named unblocker (with actor) | Must be `stinky`; → `active` |
| close | root originator | Root only; no open question holes in tree; signed; whole tree → `resolved` |

Legacy dispatches without a Truckle are implicit work roots.
There is no reopen function at base, despite INV-041 listing
`resolved → active` as a valid path.

## Loop state machine

```mermaid
stateDiagram-v2
    [*] --> open: dispatch created / send_back
    open --> open: override request (signed, detail required)
    open --> open: extension granted (closes_at += days)
    open --> returned_to_manager: holder close telemetry
    open --> returned_to_manager: extension declined
    open --> returned_to_manager: explicit sweep, auto_close (system)
    returned_to_manager --> closed: manager send_back
    closed --> [*]: next loop opens
```

A loop opens at dispatch creation, `closes_at = created_at +
loop_days` (calendar days, UTC timestamps; working windows do
not yet shape loop periods). Auto-close body says INCOMPLETE,
lists logged return IDs or `none`, actor `system`,
signature value `system-auto-close` — never passed off as the
worker. `sweep_loops` is explicit; no scheduler is claimed.
Typed loops built (creation 3d/testing 2d/education 1d, org posture wins), annotation (AV), ledger (AB), null report, sweep CLI + timer units (not installed). Extension requires a pending holder request; closed/resolved are terminal; days bounded. Zero-working-window loops still auto-close INCOMPLETE — remedy unruled.

## Acts

| Act / function | Actor | Preconditions | Effects | Refusals |
|---|---|---|---|---|
| `dispatch_create` | sender | known positions/KPI | Dispatch+Truckle+loop | skip-level, cadence without KPI, unaccepted parent, non-direct child |
| `accept_dispatch` | recipient | active, registered key | AcceptanceAct | wrong seat, unsigned/wrong key |
| `return_submit` | recipient | not resolved | Return+ReturnAct (signature persisted) | wrong seat/key |
| `blocker_file` | holder | condition+unblocker | Blocker+blocker Return(+act if signed), stinky | complaint without condition |
| `blocker_resolve` | named unblocker | stinky | active | wrong seat |
| `request_signature` / `sign_signature` | requester / named signer | target ID+hash, pending | Signature, request approved | wrong signer/key, not pending |
| `request_loop_override` | holder | open loop, detail | LoopAct to manager | non-holder, empty detail |
| `decide_loop_extension` | manager | signed | grant extends, decline returns custody | non-manager |
| `close_loop` | holder | signed | telemetry, custody to manager | non-holder |
| `sweep_loops` | system/caller | expired open, unresolved | auto_close, custody to manager | — (skips others) |
| `send_back` | manager | returned_to_manager | old loop closed, next opened | not with manager |
| `close_truckle` | originator | root, no holes | ClosureAct, tree resolved | child, non-originator, holes |
| KPI create/measure | owner / posture (#22 default owner-only) | owner exists, known KPI | KPI / signed MeasurementAct (HTTP) | unknown owner/KPI, non-owner, NaN/inf, cycle |
| Intake conversion, participant act | position / participant | source citation, scope/expiry | signed acts | unsigned, expired, out of scope |
| Announcement, release, case, incident, decision, chat capture | per module | signed publish/go-no-go/custody/votes etc. | derived coverage/flow/quorum | see `publication.py`, `release.py`, `river.py`, `incident.py`, `decision.py`, `discovery.py` |

HTTP adds: `visible_to` gates every dispatch action; blockers
are holder-signed; sweep names one real visible dispatch;
override needs an open loop and days (`docs/harness-bugs-19-22-2026-12-10.md`).

## Visibility, mailbox, holes, closure

- `visible_to`: sender, holder, ancestors of either, root originator, named unblocker, validly exposed AE helper (not their chain); HR-investigation subject denied. `GET /dispatches/<id>` read view is visible_to-gated. Search is allowlist-scoped (threat/translation/prompt records never searchable).
- Mailbox is derived, no copies stored: dispatches received
  (unresolved), returns on sent dispatches, blocker alerts to
  the unblocker, pending signature requests, loop
  override/telemetry (to manager AND ancestors) and decisions (to holder), foreign truckles and helper-chain effort.
- `open_holes`: per dispatch in the root tree, latest question
  after the last work return, in causal sequence. A blocker or
  decline after a question does not fill it; a work return does.
- Closure is originator-only and hole-refused. A stinky tree
  with no question hole can still be closed at base — named gap,
  not a ruling.

## KPIs and cadence

Kinds `work, mission, vision, kpi`; cadences `none, weekly,
monthly, quarterly, bi-yearly, yearly, company`. Children
inherit KPI/kind/cadence unless overridden as coded.
`truckle_kpi_measurements` returns measurements for the KPI and
its descendants — **not filtered to the cadence period** at
base. Rollup is sum-over-children, an engineering choice, not a
ruling; orphans are reported, not attached. Measurements are
unsigned on the legacy Python path; typed KPI definitions and signed measurements built (HTTP measures signed, default owner-only authority, org posture may widen). Declared rollup is stored, not yet derived (cascade still sums). Finite values only; owner must exist; cycles refused, legacy cycles named orphans.

## AI translation and prompts — built 2026-12-10

Core design (F/G/AN/AO, David 2026-12-10 19:11), in `translation.py`/`prompts.py`: AI translates between business and action language at
each level, and generates system prompts and work prompts scoped
to the user's level and the knowledge needed at that org level.
Translation proposals signed by the human (template fallback labelled), a deterministic freshness-checked prompt compiler, and a `visible_to` leakage invariant
(a prompt may contain only what that seat may see). Rules from
the spec: the LLM creates a draft, each level verifies it
against the verbatim forwarding core; intent is never
translated away; uncertified material cannot travel; a draft
that cannot be verified is a failed translation, not a human
failure. Mistranslation is the load-bearing failure: the chain
will faithfully execute it in signed, verifiable form.

## Threat model — built 2026-12-10, hooks wired

David 2026-12-10 19:12–19:13, in `threat_model.py` + `integration.py`: a running threat
model for the org and the product it builds, like KPIs. It
updates in real time, event-driven from signed acts (coordinator
brief examples: blockers, incidents, mitigations landing, new
external participants, KPI moves); the current view is derived
and history preserved. Cadence review is re-certification, not
the update mechanism. Truckles can cite it; detail is restricted. Fact now, judgement signed: closure/KPI-threshold hooks automatic; incident/blocker/participant/foreign land model-level facts, no guessed subject. Prompt context is scoped. No threat UI yet.

## Time and causal sequence

Timestamps are `YYYY-MM-DDTHH:MM:SSZ`. Positions may declare an
IANA timezone + working window; `time_model.py` computes
working-time elapsed, waiting-on-window vs overdue, and refuses
to guess a window. Causality is `records.seq`: monotonic store
metadata outside payloads, allocated under `BEGIN IMMEDIATE`,
updates keep first sequence, reads via `list_causal` — never
random IDs or second-resolution `created_at` (#19). Pre-sequence
rows backfill from rowid; a replaced row carries its
last-replace rowid.

## Signing and hash lineage

Stock `gpg` only (`signing.py`); no bespoke crypto under `src/`.
A signed act must verify against the signer's registered public
key before storage; no key, no registration, or wrong key is a
refusal and nothing is stored for that act. Every record's
`content_hash` is SHA-256 over canonical JSON excluding the hash;
store reads re-verify it. Truckle lineage is parent ID + parent
identity hash (FUZZ-06): `content_hash` remains the full-snapshot hash (live DBs unchanged), but new signatures/lineage over mutable records cite `identity_hash` (type + immutable fields), so state transitions cannot rot them; legacy Dispatch citations verify against the 3 state snapshots. Store refuses duplicate immutable ids; service operations are single transactions.

## Invariants mapped

| Invariant | Enforcing code / tests at base |
|---|---|
| Meta: never claim reality it cannot enforce | This doc's built/specced marks; harness INCONCLUSIVE |
| INV-001/004 identity, hash | `schema.Record`, `store.py`; `test_schema.py`, `test_store.py` |
| INV-002/003/005 version, upstream, chain | Artifact lint / partial (truckle parent ID+hash); `lint/`, `test_chain_slice.py` |
| INV-010–012 logs | Append-only acts in practice; log lint planned |
| INV-020/021 human ownership/production | Coordinator+delegation for agents; signed gates in release/signature flow; no deploy gate in engine |
| INV-022 policy | Planned |
| INV-023 signatures | `signing.py`, `_require_verified_signature`; `test_signing_service.py`, `test_verify_signature.py` |
| INV-030–032 sessions | Planned (no agent session runtime) |
| INV-040/041 states | `DISPATCH_STATES`, loop transitions; reopen not implemented |
| INV-050–052 hierarchy/flow | Derived mailbox/cascade; chain gate |
| INV-060–062 TDD | Practised by lanes; mechanical enforcement planned |
| INV-063 intent verbatim | Forwarding core inheritance; no restatement detection |
| PROHIBIT-001–005 | Hash-on-read, signed acts; not all mechanically proven |
| No ranking / aggregate only (AW/BG) | Principle, held by absence — no per-person metric code; the standing no-ranking surface check required by NEXT_STEPS §3.5 (Addendum AW) is not built |
| Originator closure, holes, custody (Dec-10) | `loop.py`; `test_chain_slice.py`, `test_harness_bugs_19_22.py`, harness |

`docs/invariants.md` implementation table predates much of the
engine and still says `[PLANNED]` broadly; this mapping is the
base code reading, not a claim every invariant is enforced.

## Other built modules

Time model, incidents (BD wrappers, handoff, emergency
delegation, briefing holes), intake/participants, publication
coverage, river cases (derived flow, signed custody), releases,
decisions (quorum/proxies/escalation), search + chat capture.
See beachhead walkthrough and each module docstring. External
push delivery does not exist; wrappers are records.

## Demo vs production

Demo/dev only: position seat switcher (not per-position auth),
verbose logging (`--verbose`/`CHEDDAR_VERBOSE`, off by default),
demo key custody file, fictional seed. Production needs real
SSO-bound identity, key custody, sweep trigger, and the #22
rulings. Serial HTTPServer; harness is loopback-only with fresh
keys/SQLite per scenario.

## Specced, not yet built

Built 2026-12-10: AE/BA/AZ, coverage/slots, typed loops, AV, AB,
typed KPI/signed measurements, vision lifecycle, SOW terms, AI
translation/prompt layer, running threat model + hooks, org-shapes
harness, fuzzer (FUZZ-01..18 fixed). Still specced: values records
and diagnosis, prompt problem-correction loop in full, product/
codebase index, matrix capacity allocation (BE), entitlement,
hosted SSO/MCP, starter templates, calendars/PTO (AG), prototype
promotion, dashboards in full, installed scheduler, threat UI,
typed-KPI rollup derivation, budget-coverage arithmetic, exposure
expiry, acting/delegate for truckles, occupancy/vacancy record,
on-call rotation, joint appointments, external-participant HTTP.

## Gap pass

- Stale docstrings: `loop.py` module and `return_submit` still
  say direction never gates / a return resolves. Behaviour is
  the opposite for downward distribution and closure.
- Cadence measurements are not period-filtered; cadence truckles
  also get an ordinary loop.
- Beside/upward dispatch inside an org is allowed (S6.4); raw
  cross-org is refused. Whether AE should be the only lateral
  path inside an org is unruled.
- Legacy unsigned blocker path (`by=None`) remains Python-only;
  HTTP/CLI sign. Blocker resolution itself is unsigned (named
  actor, named-unblocker gate).
- Zero-working-window loop auto-close and custody escalation past
  an absent manager: remedies unruled, options in
  `docs/integration-2026-12-10.md`.
- Decline effect, self-dispatch, closure over an open blocker,
  vacant holders, sweep-clock trust: fuzzer ambiguities, not
  silently decided (`harness/FUZZ_FINDINGS.md`).
- Transactions serialize writers on one SQLite file; GPG signing
  inside the transaction is the contention cost. Postgres later.
- AD "same truckle" vs linked child dispatches stands.
