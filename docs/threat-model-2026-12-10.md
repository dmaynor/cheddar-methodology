# Running threat model — org and product (2026-12-10)

David, 19:12 ET: "Also like kpis we should have a running threat
model for the org and the a product they build." 19:13 ET: updates
in real time like KPIs — event-driven from signed acts, not just
cadence review; cadence remains the human re-certification.

`src/cheddar/threat_model.py`, new records only in `schema.py`
(delimited block; no field on any existing record, old databases
load), tests `tests/test_threat_model.py` +
`tests/test_threat_model_fuzz.py`. Generic structure only — assets,
actors, surfaces, assumptions; STRIDE/kill-chain are optional free
tags. No private methodology imported. Threats are about the org
and the product: nothing here ranks, scores, or watches a person.

## The shaping rule: fact now, judgement signed

- **Fact lands immediately.** `current_view` is derived from the
  append-only records on every call — no stored snapshot, no cache,
  nothing to go stale (the KPI cascade pattern). Ingesting an event
  changes the next view, full stop.
- **Judgement waits for a signature.** A fact may *propose* a status
  ("this incident challenges that assumption"). It sits in
  `pending_judgements` until the model owner signs acceptance or
  rejection. An incident never silently rewrites the model; a closed
  truckle never declares itself a mitigation in place.
- **Cadence is re-certification.** Overdue review is a named,
  org-visible hole, not silence and not the update mechanism.

Ordering is the store causal sequence (#19), never timestamps.
`as_of_seq` is authoritative time-travel; `as_of_time` is a
wall-clock filter applied in causal order (wall clocks lie — a
clock-jumped act timestamped last January still lands now, and the
test proves the past seq does not contain it). Every signed act
cites `prior_state_hash`, the derived state the signer saw.

## Records

| Record | What |
|---|---|
| `ThreatModel` | scope org\|product (+product id/name), owner position, cadence, `detail_policy`, named positions; owner-signed |
| `ThreatAsset` / `Threat` / `ThreatAssumption` / `Mitigation` | summary org-visible, restricted detail; initial status and **labelled** impact/likelihood (`severe`/`possible`, never 8.73 — schema refuses numbers); signed by model owner or named |
| `ThreatEvent` | ingested fact, **pointer only** (source kind+id+content hash, generated fact label, no copied text — a blocker reason cannot ride in), optional proposed status. Unsigned and never passed off as signed; authority is the source record, and the view re-checks `source_state` verified/changed/missing |
| `ThreatModelAct` | signed update / review / accept_event / reject_event, `prior_state_hash`, public summary + restricted body |
| `ThreatCitation` | truckle cites threat/mitigation, signed by a party to the truckle (Truckle gains no field) |
| `ThreatKpiThreshold` | owner-signed KPI line bound to a threat |
| `ThreatReview` | cadence re-certification linked to a work truckle |

Entity text is immutable; current status/judgements are derived
from acts. A correction is retire + new entity (named gap below).

## Real-time sources and the exact hook points (coordinator wires)

This lane may not edit `loop.py`/`incident.py`/`kpi.py`, so the hooks
exist and are tested, but **nothing calls them yet in production
paths**. *(Superseded in part the same night: [integration-2026-12-10.md](integration-2026-12-10.md) records the threat hooks wired inside the caller's transaction — closure and KPI-threshold automatic. The threat UI remains unbuilt; see [current-state.md](current-state.md).)* Exact call sites, in order of how automatic they can be:

1. **Truckle closure — fully automatic.** End of `close_truckle`
   (`loop.py:817`), after the ClosureAct is stored:
   `ingest_truckle_closure(store, closure_id=closure_id, created_at=created_at)`.
   Citations were pre-signed, so no new judgement is needed: a
   mitigation citation proposes `in_place`, a threat citation is a
   fact only (closed work ≠ mitigated threat). Idempotent.
2. **KPI measurement — fully automatic.** End of `record_measurement`
   (`kpi.py:47`): `ingest_measurement(store, measurement_id=..., created_at=...)`.
   Only strict crossings of owner-signed thresholds become events.
   (Engine lane is making KPI measurements signed; the hook is
   indifferent — it cites the measurement record's hash.)
3. **External participant — automatic per model.** End of
   `register_participant` (`intake.py:156`): call
   `ingest_external_participant` for the org model (and any product
   model the sponsor names). Which models is a coordinator/UI choice.
4. **Incident / blocker — fact automatic, linkage is human.** Nothing
   in `create_incident` (`incident.py:95`) or `blocker_file`
   (`loop.py:437`) knows which threat it touches, and guessing would
   be fake precision. Two honest options: (a) hook creation to
   ingest a model-level fact into the org model
   (`subject_type="model"`, no proposal) so the exposure is real-time,
   then a human links subject+proposal in UI; (b) link-only. This
   lane recommends (a); the API already supports it. Note the
   idempotency key is (model, kind, source, subject), so a later
   subject link is a second event, not a conflict.
5. **Foreign truckle — waits for AE/BA/AZ.** `ingest_foreign_truckle`
   exists and is tested; what counts as foreign is the engine lane's
   classification, absent from this tree. Wire where that
   classification is made, not in `dispatch_create` generally.

Duplicate hook firing is idempotent (same event returned); a
duplicate proposing a *different* status is refused loudly.

## Visibility (coordinator decision, conservative default)

Titles, summaries, statuses, judgement labels, act summaries, and
the overdue hole: every position in the org — a threat model nobody
can see aligns nobody. Restricted detail (detail text, actor,
surface, tags, act bodies, citation reasons, **event pointers** —
which incident/blocker — pending proposals, KPI thresholds): model
owner + entity owner + named positions, plus per-model posture
`detail_policy`: `owner_chain` (default; owner's chain of command),
`owner_only`, or `org`. Agent positions get exactly the same rule.
Citations additionally require `visible_to` on the truckle.
`scoped_view` is built by **allowlist**, so a future field is
restricted until listed public. `current_view` is raw/internal and
must never be served to a seat.

Prompt compiler interface (AI lane): `threat_context_for(store,
position_id, now=None) -> {"position_id", "models": [scoped...],
"text": str}`, deterministic, text rendered only from the scoped
dicts. Unknown position → empty.

**Leakage fuzz** (seed 20261210): 40 orgs, 350 positions (agents
included), 83 models, 341 subjects, 3,102 position×subject checks
(1,617 allowed / 1,485 denied), canary in every restricted field
including event source IDs and act bodies — 0 leaks, 0 missing,
across scoped view and prompt context dict+text. The rule is
reimplemented in the test, not imported.

## Cadence review

Truckle kinds are a closed enum (`work/mission/vision/kpi`) and a
cadence truckle must name a KPI (#21), so `ThreatReview` + an
ordinary work truckle from the owner's manager (chain gate holds),
one open review per due date, summary-only brief. **Integration
point:** if the coordinator wants a first-class `threat_review`
kind, that is a loop.py/schema-enum change in the engine lane.
Calendar cadence (weekly 7d; monthly/quarterly/bi-yearly/yearly in
months, day clamped). No scheduler is claimed: `open_review_truckle`
is explicit, like `sweep_loops`.

## UI

Not built: `webui/app.py` is shared surface under parallel lanes and
a page there is not cleanly additive this round. API + tests are
complete for a page that mirrors `/kpi`: models list, scoped model
page, pending-judgement accept/reject for the owner, citation picker
on the dispatch form, overdue hole in the mailbox. Named gap, not a
silent one. No live-demo reseed; `build_meridian_example` is a
fictional builder for tests/docs through the real API.

## Gap pass (states, failure modes, unverified)

- **`discovery.search_records` is unscoped** (`discovery.py:50`): it
  scans every `ENTITY_TYPES` record's every string field, so
  restricted threat detail is searchable by anyone who can call it.
  Not wired into the web UI in this tree (grep-verified), but it must
  be scoped or threat records excluded **before** search is exposed
  to a seat. Coordinator item; this lane did not edit discovery.py.
- Source records for incidents/measurements/participants are not
  themselves signed acts in this tree (closure and signed blocker
  returns are). Events say so honestly; `source_state="changed"` also
  fires on normal state transitions of mutable records (dispatch
  resolved), so it is a "look" signal, not tamper proof.
- Signatures verified at write against the registered key (stock GPG
  via the existing adapter), not re-verified on read; only
  `signature_value` is stored — the existing codebase pattern, named.
- Direct `store.put` bypasses all authority (single-writer trust,
  every module). The fuzz uses that deliberately.
- A pending proposal can go stale (status moved since); acceptance
  still applies it — the owner sees the pending list and signs, that
  is the judgement. No expiry.
- No owner-transfer act (owner position vacant = model frozen for
  judgements; facts still land). No entity text correction short of
  retire+new. Review anchor is the last review's `created_at`, so a
  clock-jumped review timestamp moves the due date.
- `as_of_time` can include an act whose subject/event is filtered
  out; derivation tolerates it rather than inventing the subject.
- Performance: derivation scans record types per call (fuzz: 40 orgs
  in ~13s, mostly repeated scans). Fine at demo scale; a cache would
  need invalidation proof and was deliberately not built.
- Unverified: HTTP/UI (not built), AE foreign classification (not in
  tree), KPI signed measurements (engine lane), prompt-compiler
  consumption (AI lane wires `threat_context_for`).
