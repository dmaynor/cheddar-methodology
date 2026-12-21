# Cheddar Invariants

This document defines the non-negotiable rules that Cheddar enforces. These invariants are mechanical guarantees, not guidelines. Violation of any invariant indicates a broken implementation. Scope note (2026-12-21): these are guarantees where the Implementation Status table below reads `[EXISTS]`; invariants marked `[PLANNED]` or Partial there are design obligations the current build does not yet enforce — the status table and current-state.md win where this preamble and they disagree.

---

## Meta-Invariant

> **Cheddar must never claim reality it cannot enforce.**

Aspirations are documented as `[PLANNED]`. Claims of existence are verified by implementation.

---

## Artifact Invariants

### INV-001: Stable Identity
Every artifact MUST have a stable, unique `id` that does not change across versions.

**Enforcement:** Schema validation on artifact creation.

### INV-002: Explicit Version
Every artifact MUST include a version indicator in its `id` (e.g., `_v1`, `_v2`).

**Enforcement:** ID pattern validation.

### INV-003: Upstream Traceability
Every non-mission artifact MUST reference exactly one upstream artifact via `supports_upper_layer`.

**Enforcement:** Reference resolution validation.

### INV-004: Lineage Hash Integrity
Every artifact MUST include a `lineage.hash` computed from its content (excluding the hash field).

**Enforcement:** Hash verification on load.

### INV-005: Lineage Chain Continuity
Every non-mission artifact's `lineage.upstream_hash` MUST match its parent's `lineage.hash`.

**Enforcement:** Chain verification on context assembly.

---

## Documentation Invariants

### INV-010: Append-Only Logs
Documentation log entries MUST NOT be modified after creation. New information is added as new entries.

**Enforcement:** Log entry immutability checks.

### INV-011: Freshness Enforcement
Documentation logs MUST be updated within the configured evaluation frequency. Stale logs trigger linting failures.

**Enforcement:** `last_updated` timestamp validation.

### INV-012: Author Attribution
Every documentation entry MUST identify its author (human or AI agent).

**Enforcement:** Required field validation.

---

## Governance Invariants

### INV-020: Human Ownership
Every automation MUST have an identified human owner (`principal_worker` or `owner` field).

**Enforcement:** Required field validation on automation artifacts.

### INV-021: Human Production Authority
AI MUST NOT deploy to production without explicit human signature.

**Enforcement:** Signature verification on deployment gates.

### INV-022: AI Policy Compliance
AI MUST NOT bypass governance policy. All AI actions are bounded by `policy.yaml` rules.

**Enforcement:** Policy evaluation before AI write operations.

### INV-023: Signature Verification
Artifacts with `signed_by` claims MUST have verifiable signatures.

**Enforcement:** Cryptographic signature validation.

**Sequencing (A6, 2026-12-04):** signature verification is specced as a *prerequisite*, not a backlog item. Until `lint/verify_signature.py` exists and passes, `signed_by` is an unverifiable claim — typed as a principal reference (A4) but not proven — and **no whole-org rollout may be claimed** on the strength of the signature chain. Pilot-scale use may proceed with the gap named; per the meta-invariant, the framework must not claim a reality (an accountable, verifiable signature chain at company scale) that its tooling cannot yet enforce. Signature *delegation* is specced in the automation brief schema (`change_management.delegation`: approver role, delegated-from, delegation depth, and the catalog's depth cap), so the throughput path exists on paper before the verification it depends on lands.

**Tooling update (encryption & signing programme, adopted 2026-12-04):** the programme is adopted with all nine of its recommendations and is canonical in `docs/encryption-signing-programme.md`. `lint/verify_signature.py` now **exists**, implementing the programme's section 4.6 procedure (structured verdicts, named failure classes, planted-variant conformance fixtures in `tests/test_verify_signature.py`), and the lineage carries the cryptographic content the verification checks: the `signature` object and `signer_key_id` (programme section 2.4) in the common and artifact schemas, plus the per-org key-registry format (`schemas/key_registry.schema.json`). A6's approval-chain delegation and the programme's cryptographic agent-key delegation are distinct, complementary mechanisms (programme reconciliation R1). **Signing-standard amendment (David's ruling, 2026-12-04 10:27 ET):** the mechanism is **OpenPGP/GPG** — standard accounts generate a signing key in their user settings, the registry stores the armored public key + OpenPGP fingerprint, the verifier checks signatures with stock `gpg`, and an account with no registered signing key fails verification closed with the named reason `no-signing-key`. This supersedes the draft's bespoke Ed25519 path and replaces the separate key ceremonies with the in-settings generation flow. **Enforcement status remains `[PLANNED]`, honestly:** what has landed is spec + schema + verifier tooling. The in-settings key generation flow (including gate holders' first-registration fingerprint confirmation and the coordinator key generation into the vault), the born-signed dispatch phase-in (born-signed first, human gate signing second, no retro-verification of history), and registry-entry authorizing-signature enforcement are still to come, and the sequencing rule above stands in full — no whole-org rollout may be claimed until they complete.

---

## Session Invariants

### INV-030: Context Immutability
The assembled context (`combined_context.yaml`) MUST NOT change during an AI session.

**Enforcement:** Context hash verification at session boundaries.

### INV-031: Explicit Write Permissions
AI write operations MUST be explicitly enumerated in session configuration.

**Enforcement:** Permission checking before writes.

### INV-032: Audit Trail
All AI session operations MUST be logged to `ai_audit_log` with artifact hashes.

**Enforcement:** Mandatory logging middleware.

---

## State Invariants

### INV-040: Valid State Values
The `cheddar_state` field MUST be one of: `active`, `resolved`, `stinky`.

**Enforcement:** Enumeration validation.

### INV-041: State Transition Rules
State transitions MUST follow valid paths:
- `active` → `resolved` (completion)
- `active` → `stinky` (blocked/problematic)
- `stinky` → `active` (unblocked)
- `resolved` → `active` (reopened) — *not implemented: the built engine has no reopen function (current-state.md, 2026-12-21)*

**Enforcement:** State machine validation.

---

## Hierarchy Invariants

### INV-050: Single Canonical Representation
The artifact hierarchy is the single source of truth. Intent graphs are derived views.

**Enforcement:** No direct intent graph persistence; computed on demand.

### INV-051: Downward Intent Flow
Intent (goals, constraints, success criteria) flows from mission toward personal artifacts.

**Enforcement:** Structural validation of artifact references.

### INV-052: Upward Evidence Flow
Evidence (telemetry, feedback, completion status) flows from execution toward mission.

**Enforcement:** Evidence attachment validation.

---

## Verification Invariants (TDD)

Added 2026-12-04 by ruling of the framework owner. Cheddar work that
changes behaviour is test-driven: the failing test comes before the
change, and completion is an evidence claim, not an assertion.

In Cheddar's own terms:

- An `automation_brief` already carries a required `tests` list. Under
  this discipline, the test for a behaviour change is named there
  *before* implementation, run against the pre-change state, and its
  failing (red) result is recorded as a first-class artifact in the
  brief's lineage — hashed and traceable like any other artifact.
- A `personal_artifact` claiming completion of behaviour-changing work
  discharges its `acceptance_criteria` by citing that red → green
  evidence chain, not by asserting the work is done.
- The discipline binds work done *under* Cheddar (tracks, briefs, and
  personal artifacts) immediately. It does not retroactively claim a
  test suite for the framework itself. (Corrected 2026-12-21: the
  framework's own suite now exists — `tests/`, 428 tests collected
  2026-12-14, full suite re-run 2026-12-21 (428 passed) — and the discipline is practised by the build lanes;
  *mechanical* enforcement on briefs and artifacts remains
  `[PLANNED]`, per the meta-invariant: the framework must not claim
  reality it cannot enforce.)

### INV-060: Test-First for Behaviour Changes
An `automation_brief` or `cheddar_track` whose deliverables change
behaviour MUST name the test for each behaviour change before
implementation begins, and that test MUST be recorded failing (red)
against the pre-change state. The failing test and its red result are
first-class artifacts in the lineage.

**Enforcement:** Brief review and evidence attachment validation. A brief with no named, recorded-red test for a behaviour change MUST NOT transition to `resolved`.

### INV-061: Completion Claims Cite Red → Green Evidence
A `personal_artifact` or `automation_brief` claiming `cheddar_state: resolved` for behaviour-changing work MUST cite the red → green evidence: the test, its failing result before the change, and its passing result after the change. A completion claim without that evidence chain is an unverified claim, not a completion.

**Enforcement:** Evidence attachment validation on the transition to `resolved`.

### INV-062: A Test That Cannot Fail Is Not Evidence
A test cited under INV-060 or INV-061 MUST be capable of failing. A test that passes against both the pre-change and post-change states, or that cannot exercise its data, does not satisfy this discipline and MUST be reported as such, loudly, in the artifact's evidence. A green-only history is not evidence.

**Enforcement:** Evidence review; non-falsifiable tests are flagged in the artifact's evidence record.

---

## Alignment Invariants

Added 2026-12-04 (A8, audit 2026-12-04). Cheddar's purpose — human/AI
alignment — is stated in `docs/domain-model.md` (Purpose). This class
makes the purpose enforceable-shaped in the authoritative rulebook
rather than decorative in the introductory docs: an agent implementing
from the domain model and these invariants must meet the purpose here.

### INV-063: Intent Is Referenced, Never Paraphrased
A downstream artifact MUST NOT restate its upstream intent in its own words as a substitute for the upstream artifact. Downstream artifacts reference upstream intent by ID and lineage hash; the upstream text stands as written. Any restatement of intent is a *new* artifact (a new version of the upstream artifact) and requires the upstream owner's signature before downstream work may cite it. An AI participant MUST NOT silently narrow, widen, or soften a human's stated intent anywhere in the chain — the divergence between the human's words and the AI's reading is recorded in the track as a bump or blocker (see `docs/dispatch-protocol.md`), never resolved by editing the words.

**Enforcement:** Brief and artifact review against the lineage chain; restated intent without an upstream signature is an unverified claim, not a completion. Mechanical detection (restated-text similarity against the upstream artifact) is `[PLANNED]`.

## Prohibited Actions

### PROHIBIT-001: Retroactive Edits
Modifying historical log entries is prohibited.

### PROHIBIT-002: Unsigned Production Changes
Deploying to production without human signature is prohibited.

### PROHIBIT-003: Policy Bypass
Circumventing governance rules via any mechanism is prohibited.

### PROHIBIT-004: Lineage Falsification
Creating artifacts with false upstream references is prohibited.

### PROHIBIT-005: Identity Spoofing
AI claiming to be a human signer is prohibited.

---

## Enforcement Mechanisms

| Invariant Class | Enforcement Point | Mechanism |
|-----------------|-------------------|-----------|
| Artifact (INV-001–005) | Artifact creation/load | Schema validation, hash verification |
| Documentation (INV-010–012) | Log operations | Append-only storage, field validation |
| Governance (INV-020–023) | Write operations | Policy engine, signature verification |
| Session (INV-030–032) | Session lifecycle | Context hashing, permission middleware |
| State (INV-040–041) | State transitions | State machine validator |
| Hierarchy (INV-050–052) | Context assembly | Reference resolver, structural checks |
| Verification (INV-060–062) | Brief review, transition to `resolved` | Failing-test artifact in lineage, red → green evidence citation |
| Alignment (INV-063) | Brief and artifact review | Upstream intent cited by ID + hash; restatement requires upstream owner's signature on a new version |

---

## Implementation Status

Corrected 2026-12-21 from the code reading in
`docs/workflow-and-logic.md` ("Invariants mapped"). The table this
replaces predated the 2026-12-10 build-out: it marked every
invariant `[PLANNED]` and named enforcement files that do not
exist (`lint/validate_log.py`, `lint/check_freshness.py`,
`lint/validate_state.py`, `governance/deploy_gate.py`,
`governance/policy_engine.py`, `runtime/`). Statuses below are a
code reading, not a test run of every invariant.

| Invariant | Status | Enforcement Location |
|-----------|--------|---------------------|
| INV-001 / INV-004 | `[EXISTS]` | `src/cheddar/schema.py` (`Record`), `src/cheddar/store.py` (identity + content hash, re-verified on read); artifact side: `lint/validate_artifact.py`, `lint/compute_hash.py`; `tests/test_schema.py`, `tests/test_store.py` |
| INV-002 / INV-003 / INV-005 | Partial | Artifact lint (`lint/verify_lineage.py`) and truckle parent ID + identity hash in the engine; `tests/test_chain_slice.py` |
| INV-010 – INV-012 | Partial | Append-only acts in practice: the store refuses duplicate immutable IDs and identity changes on mutable records; a dedicated log lint does not exist |
| INV-020 / INV-021 | Partial | Coordinator + delegation for agent positions; signed gates in the release/signature flow; no deploy gate in the engine |
| INV-022 | `[PLANNED]` | No policy engine exists |
| INV-023 | `[EXISTS]` | `src/cheddar/signing.py`, `_require_verified_signature` (verify before storage); `lint/verify_signature.py`; `tests/test_signing_service.py`, `tests/test_verify_signature.py` |
| INV-030 – INV-032 | `[PLANNED]` | No agent session runtime exists |
| INV-040 / INV-041 | Partial | `DISPATCH_STATES` and loop transitions in `src/cheddar/loop.py`; the `resolved` → `active` reopen path in INV-041 is **not implemented** (no reopen function) |
| INV-050 – INV-052 | Partial | Derived mailbox/cascade and the chain gate in the engine (was "documentation only" before the build-out) |
| INV-060 | `[PLANNED]` enforcement; practised | Build lanes work test-first; mechanical brief-level enforcement (named test + recorded red result) not built. The framework's own suite exists: `tests/`, 428 tests collected 2026-12-14, re-run 2026-12-21 (428 passed) |
| INV-061 | `[PLANNED]` | Evidence attachment validation on the `resolved` transition not built |
| INV-062 | `[PLANNED]` enforcement; practised | Evidence review; non-falsifiable-test flagging is a review act, not a tool |
| INV-063 | Partial | Forwarding-core inheritance in the engine (intent travels verbatim, cited by ID + hash); mechanical restatement detection not built |
| PROHIBIT-001 – 005 | Partial | Hash-on-read and signed acts in the engine; not all mechanically proven (see `docs/workflow-and-logic.md`) |

---

## Adding New Invariants

New invariants MUST:
1. Have a unique ID following the pattern `INV-NNN` or `PROHIBIT-NNN`
2. State the rule in unambiguous terms
3. Specify the enforcement mechanism
4. Be added to the implementation status table
5. Not weaken existing invariants

Invariant changes require sign-off from `vp_of_engineering` role.
