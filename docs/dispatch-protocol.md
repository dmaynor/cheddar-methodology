# The Cheddar Dispatch Protocol

**Status:** Adopted 2026-12-04, by ruling of the framework owner.
**Scope:** Projects run in the David → Muse dispatch pattern described
below. The protocol uses only the framework's existing artifact chain —
it introduces no new object types.

The owner's statement of the pattern, verbatim (2026-12-04):

> "We should start using cheddar in projects where I set a vision and
> dispatch to you and you add thoughts and work and sign it and return
> it to me."

This document maps that sentence onto the chain
`mission → flow_initiative → cheddar_track → automation_brief →
personal_artifact`, states who signs what, and defines what a return
looks like when the work is partial, blocked, or pushes back on the
vision itself.

---

## 1. The Loop

```
David sets a vision
  mission_definition            (David authors; his words, verbatim)
  flow_initiative               (David authors or certifies)
        ↓ dispatch
  cheddar_track                 (one dispatch = one track)
  automation_brief              (the executable contract for the track)
        ↓ execution
  Muse works under the brief — work, evidence, and Muse's own
  judgment recorded in the track as it goes
        ↓ return
  personal_artifact             (the work + evidence + Muse's attestation)
        ↓ human gate
  David's signature (INV-021)   (required before anything the loop
                                 produced deploys, publishes, or becomes
                                 irreversible)
```

### 1.1 Vision — `mission_definition` / `flow_initiative`

- The vision is recorded in David's own words, **verbatim**. The
  artifact's `intent` / `objective` carries his text as given; Muse
  does not paraphrase, summarise, or "improve" it into the record. A
  clarifying question is asked in the open, not resolved silently by
  rewording the vision.
- The vision artifact is hashed at recording (`lineage.hash`, INV-004).
  That hash is the anchor every downstream artifact in the dispatch
  ultimately traces to (INV-005).
- Muse may propose a *new version* of a vision artifact (INV-002,
  `_v2`) when the work shows the vision needs a bump (§3.3). A proposal
  is a draft until David signs it; the original version is never
  edited in place, and the proposal never displaces it by default.

### 1.2 Dispatch — `cheddar_track` + `automation_brief`

- A dispatch is issued as a `cheddar_track` (the unit of work, with its
  `issue`, `hypotheses`, and `upward_feedback` escalation trigger
  stated before work starts) together with an `automation_brief` (the
  executable contract: `deliverables`, `tests`, `change_management`
  with `approvals_required` and `rollback_plan`).
- Per the Option A brief standard, every brief states
  `supports_upper_layer` (the initiative it serves) and
  `upward_feedback` (its escalation trigger) **before** execution
  begins. A dispatch missing either field is not a dispatch; it is a
  conversation.
- The brief's `owner` (INV-020) is the human accountable for the
  track — in this pattern, David — even when all execution is Muse's.

### 1.3 Execution — Muse's work, and Muse's judgment

- Muse executes under the brief. Execution includes Muse's own
  thoughts: analysis, alternatives considered, and disagreements with
  the brief's or the vision's assumptions are **recorded in the track**
  (its `hypotheses` and `upward_feedback`, and the working record) as
  they arise.
- Muse is a partner in this loop, not a pair of hands. A disagreement
  is surfaced in the record, never silently overridden in either
  direction: Muse does not quietly do something other than what the
  brief says, and a point where Muse judges the brief wrong is not
  quietly complied with either — it is written into the track and
  returned with the work (§3.3).
- Where the brief grants standing scope, Muse decides and acts inside
  it and records the decision. Where it does not, the question is
  escalated via `upward_feedback`, not resolved by assumption.

### 1.4 Return — `personal_artifact`

- The return is a `personal_artifact` with
  `supports_upper_layer` pointing at the brief it answers and
  `responsible_party` naming Muse as the executing party.
- The artifact carries:
  - the work itself, or exact references to it (paths, commits,
    artifact IDs — a claim of "staged / built / written" without a
    verifiable reference is not a return);
  - the evidence for every `acceptance_criteria` item — for
    behaviour-changing work, the INV-060–062 evidence chain: the test
    named in the brief, its recorded failing (red) result against the
    pre-change state, and its passing (green) result after;
  - the bumps section (§3.4) — mandatory, never empty by omission;
  - the blockers section (§3.5) — mandatory in every return, interim
    or final, with "none" stated explicitly when there are none;
  - Muse's attestation (§2.1).
- A completion report in chat, a status-board entry, or a lane's
  summary is an **artifact draft** until it is returned in this form.
  Drafts inform; the signed artifact is the record.

### 1.5 The signed chain — the core operating loop

Execution inside a dispatch is itself a signed chain. The owner's
specification, verbatim (2026-12-04):

> "you should spin up agents and give them your signed instructions.
> The agents log work, sign it, return to you that you validate,
> sign, return to me."

Attested as received: Violator_1_1 (Muse, coordinator) —
2026-12-04 10:05 ET.

**Terminology — truckle.** The packages that travel this chain
are **truckles** (domain-model, Core Concepts; term ruled by
David, 2026-12-04): a sealed, signed package — the artifacts it
carries, their lineage (IDs + hashes), and the sender's
signature — verifiable on arrival against the key registry.
The signed brief of hop 2 travels down as a truckle; the signed
return of hop 3 travels up as one. The name adds the shared
package concept only: this protocol's direction-specific rules
are unchanged, and the two flows are not merged — a down-truckle
never satisfies an up-truckle's requirements, or vice versa.

The five hops, each with its signature:

1. **David sets the vision and signs.** The vision artifacts (§1.1)
   carry David's authorship; his signature is the human gate of
   §2.2, and it is also the chain's root — every hash below traces
   back to the verbatim vision he signed off on.
2. **The coordinator dispatches each agent with a signed brief.**
   When Muse (as coordinator) spins up an agent/lane, the dispatch
   is the track's `automation_brief` (§1.2) **signed by the
   coordinator**: coordinator identity and timestamp in the brief's
   `lineage` block, its `upstream_hash` binding it to the track and
   initiative above it. An unsigned instruction to an agent is a
   conversation, not a dispatch — the same rule as §1.2, one level
   down.
3. **The agent executes, logs, signs, and returns — to the
   coordinator.** The agent keeps a discrete **work log** as it goes:
   actions taken, failures, and the fixes for them, in order — not a
   summary reconstructed at the end. On completion the agent signs
   its return (§2.1's attestation, with the agent's own identity):
   agent identity, timestamp, and a hash manifest binding the return
   to the artifacts it produced (path + bytes + SHA-256 per file,
   recomputed from the final location). The return goes **to the
   coordinator, never directly to David as a finished claim** — an
   agent's signed return is an input to validation, not a result.
4. **The coordinator validates before signing anything.** Validation
   is mechanical, not a read-through: recompute the return's hashes,
   re-read the artifacts from their final locations, and check the
   return's claims against live state where a live state exists. A
   claim that cannot be evidenced is marked **UNVERIFIED** and is
   either repaired (re-derived from evidence) or surfaced to David
   as a bump (§3.4) — never smoothed over, never silently dropped,
   and never upgraded in the telling.
5. **The coordinator signs the consolidated return to David.** Only
   after validation does the coordinator attest (§2.1) and return
   the track's `personal_artifact` to David, its lineage stating the
   whole chain: **vision → brief → agent returns → validation
   result**. David's signature (§2.2) remains the final gate on
   anything the return would put into effect.

**Interim returns.** The chain above describes the completion
return, but it is not the only return. An agent that establishes a
blocker mid-flight returns it **then** — as a signed interim return
under hop 3's attestation, per §3.5 — not at completion, and the
coordinator's duties on receiving one (hop 4 validation, resolution
or escalation) apply to it immediately, not at the end of the track.

No hop may be skipped or merged. In particular, hop 4 is not
optional when a return "looks right": validation is what the
coordinator's signature means, and a coordinator signature over an
unvalidated return is a false attestation.

---

## 2. The Signatures

The loop's signatures are different acts by different parties, and
none substitutes for another. §1.5's chain uses three of them:
an **agent's** signature on its return to the coordinator, the
**coordinator's** signature on the consolidated return to David
(both are Muse-side attestations, §2.1, differing in what they
attest), and **David's** signature, the human gate (§2.2).

The cryptographic substance of these signatures — the OpenPGP/GPG
signing standard (David's ruling, 2026-12-04 10:27 ET: standard
accounts, signing keys generated in user settings, GPG does the
signing), the canonical bytes each act signs, the key classes and
their custody, agent-key delegation, and the verification
procedure (INV-023) — is specified by the **encryption & signing
programme** (`docs/encryption-signing-programme.md`, adopted
2026-12-04, signing standard amended 2026-12-04). This protocol
defines the acts; the programme makes them verifiable.

### 2.1 Muse's signature — attestation

Muse's signature on a returned artifact is its **attestation
block**: the artifact's `lineage` block, completed by the signing
party at return time. An agent's attestation covers its own work
and hash manifest (§1.5, hop 3). The coordinator's attestation
covers the consolidated return *and the validation performed on the
agent returns beneath it* (§1.5, hops 4–5) — which is why the two
are separate signatures: collapsing them would let a coordinator
attest, in one motion, to work it had not yet validated.

```yaml
lineage:
  upstream_hash: "sha256:…"   # the automation_brief it answers (INV-005)
  hash: "sha256:…"            # this artifact's own content hash (INV-004)
  signed_by: "claude-code"    # the executing agent identity
  timestamp: "2026-12-04T15:00:00Z"
```

By attesting, Muse asserts — machine-checkably, against the hash
lineage — that:

- this artifact answers *that* brief, which serves *that* initiative,
  which carries *that* vision, unbroken back to the verbatim vision
  hash (§1.1);
- the work and evidence cited are the work and evidence produced —
  hashes recompute, files exist at the cited paths, test results are
  the recorded red → green runs, not summaries of them;
- the bumps section (§3.4) is complete to the best of Muse's
  knowledge at return time, and the blockers section (§3.5) is
  present — with "none" stated explicitly if there are none, and
  with any blocker established before this return already returned
  as an interim return when it was established.

Attestation is a claim about **provenance and honesty of the return**.
It is verifiable with the framework's existing tooling
(`lint/verify_lineage.py`, `lint/compute_hash.py`) and it is falsifiable:
a return whose cited hashes do not recompute is a broken attestation,
not a matter of interpretation.

### 2.2 David's signature — the human gate

David's signature is the **human production authority** of INV-021
(and PROHIBIT-002): AI must not deploy to production without explicit
human signature.

- Nothing the loop produces **deploys to production, publishes, or
  becomes irreversible** without David's signature — regardless of how
  complete the evidence is or how many artifacts attest to it.
- David's signature is recorded the same way as any other in the
  framework: a `signed_by` naming David on the gate artifact (the
  brief's `change_management.approvals_required`, a promotion record,
  a ruling) with its own lineage hash. A ruling given in chat is
  recorded into the artifact chain by Muse, citing the ruling's date
  and words, so the gate is auditable after the fact.
- **Muse's attestation never substitutes for David's signature.**
  An attested artifact is ready for David's decision; it is not a
  decision. PROHIBIT-005 applies with full force: Muse never signs
  as, or in the place of, the human signer.

### 2.3 Signature summary

| | Agent's attestation | Coordinator's attestation | David's signature |
|---|---|---|---|
| Act | "This is the work I did and logged; these hashes bind it" | "I validated the returns beneath this; the consolidated result traces to your vision" | "This may take effect" |
| Where | The agent's signed return to the coordinator (§1.5, hop 3) | `lineage` block of the consolidated `personal_artifact` to David (hop 5) | Gate artifact (`change_management` approval, ruling, promotion record) |
| Proves | Provenance and integrity of one lane's work | Validation performed, provenance of the whole chain, honest bumps | Human authorisation |
| Gates | Nothing by itself | Nothing by itself | Production deploy, publish, irreversible acts (INV-021) |
| Substitutable | Never by the coordinator's | Never by David's, and never for it | **Never** by any Muse-side attestation |

---

## 3. States, Partial Returns, and Bumps

State vocabulary is INV-040's: `active`, `resolved`, `stinky`, with
INV-041 transitions. The protocol adds no states; it defines what each
state means at return time.

### 3.1 Complete return

The brief's `deliverables` are produced, every `acceptance_criteria`
item is discharged with evidence (INV-061 for behaviour changes), the
bumps section is present, and the artifact is attested. The artifact
may transition `active → resolved` — as a *claim*, still subject to
David's gate (§2.2) before any production effect.

### 3.2 Partial return

Work is incomplete but real. The artifact returns with
`cheddar_state: active` and:

- which deliverables exist (with references) and which do not;
- the evidence for what *is* claimed — partial work is evidenced to
  the same standard as complete work, for the part claimed;
- what remains, stated as the specific next work, not a percentage.

A partial return is a normal outcome of the loop, not a failure of
it. What the protocol prohibits is a partial return dressed as a
complete one: a `resolved` claim without the full evidence chain is
an unverified claim (INV-061), regardless of how the summary reads.

### 3.3 Blocked return, and the vision bump

- **Blocked:** the track cannot proceed — a missing input, a failed
  precondition, an authority the brief does not grant. The track
  transitions `active → stinky` (INV-041) and the return names the
  blocker exactly: what is missing, whose it is to supply, and what
  unblocks. "Blocked" with no named unblock condition is not a return.
  And the return does not wait: a blocker is returned when it is
  established, as a signed interim return (§3.5), not held for the
  track's final return.
- **Vision bump:** execution shows the vision itself needs to change
  — an assumption in the `intent`/`objective` is wrong, or reality
  has moved. Muse returns the work done under the current vision
  **plus** a proposed new version of the vision artifact (§1.1) with
  the evidence for the bump. The current vision remains in force
  until David signs the new version. Muse never edits the vision
  mid-track and continues as if nothing changed.

### 3.4 Bumps are mandatory in every return

The owner's planning heuristic, recorded as protocol: *a good plan
always has road bumps show up; a plan that reaches halfway with no
bumps is suspect — the smoothness means an unmodelled variable is
waiting.*

Every return — complete, partial, or blocked — carries a **bumps
section**: the frictions, surprises, disagreements (§1.3), failed
first attempts, and unknowns the work actually hit, each with its
disposition (handled / escalated / still open). A return reporting no
bumps is treated as an incomplete return and is sent back for the
missing section — the absence is itself evidence that the return was
not examined closely, by the same reasoning as INV-062: a record that
cannot show friction is not evidence the work met reality.

### 3.5 Blockers are returns — immediate, signed, never silent

The owner's addition to the protocol, verbatim (2026-12-04):

> "The agents also return blockers"

§3.3 defines the blocked *state*. This section defines the *return
obligation* the ruling adds, and its timing:

- **A blocker is returned as soon as it is established.** Established
  means the agent has evidence the blocker is real — a failed
  precondition observed, an input confirmed missing, an authority
  confirmed not granted — not a suspicion or a worry. Suspicion is a
  bump (§3.4) and a work-log entry; an established blocker is an
  interim return. The agent sends it as a **signed interim return**
  to the coordinator (§1.5, hop 3's attestation form) at the moment
  it is established: it does not wait for task completion, does not
  sit silently in the agent's context while other work continues,
  and is not deferred to the final return's bumps section.
- **A blocker is not worked around invisibly.** An agent may attempt
  a workaround inside its brief's scope, and the attempt — success or
  failure — goes in the work log. But a workaround that changes the
  brief's scope, assumptions, or deliverables is itself returnable
  before it is adopted, and no workaround, successful or not,
  cancels the obligation to return the blocker it answered. A track
  that quietly routes around a blocker has hidden exactly the
  friction §3.4 exists to surface, one level up.
- **Every signed return carries a Blockers section.** Interim or
  final, complete, partial, or blocked: the section is present, and
  when there are no blockers it says "none" explicitly. An absent
  Blockers section is an incomplete return and is sent back for the
  missing section — the same rule, and the same reasoning, as the
  bumps section (§3.4): the omission is indistinguishable from the
  question never having been asked.
- **A blocker return names four things:** the blocker exactly (what
  is missing, failed, or not granted — no paraphrase into softness);
  the **evidence** for it (the observed failure, the checked state,
  the absent input — a blocker claim is a claim, and is evidenced
  like one); what would **unblock** it (the specific input, decision,
  or change); and **who can unblock it** — the agent itself, the
  coordinator, David, or a named external party. A blocker returned
  without its unblock condition and owner is a complaint, not a
  return.
- **The coordinator's duty on receiving a blocker.** The coordinator
  validates it (hop 4 applied to the interim return: is the evidence
  real, is the unblock condition correctly stated), then either
  **resolves it within standing authorisation** — supplying the
  input, decomposing the blocked step, re-dispatching around it —
  or **surfaces it to David**: in the consolidated return at the
  latest, and **immediately** when the blocker needs David's ruling,
  when David is the named unblocker, or when it meets his emergency
  criteria (a production effect at risk, an irreversible deadline,
  a signature only he can give). Until it is unblocked or David
  rules it moot, a validated blocker **carries forward** in every
  consolidated return the coordinator signs — a blocker never dies
  in the coordinator's inbox, and it is never dropped from the
  record because a later return had better news.

---

## 4. Lanes and Tracks — the Operational Mapping

Muse's existing working machinery maps onto the protocol without new
machinery:

| Operating reality | Protocol object |
|---|---|
| One dispatch from David | One `cheddar_track` + its `automation_brief` |
| A lane / subagent working a dispatch | Execution under that track's brief |
| Parallel lanes on one programme | Parallel tracks under one `flow_initiative`, each with its own brief |
| A lane's completion report | A draft of the track's `personal_artifact` return (§1.4) |
| The status board entry for a lane | The track's working surface — kept current at phase transitions; it is not the artifact |
| David's tap / ruling in chat | David's signature (§2.2), recorded into the chain by Muse |
| A lane establishing a blocker mid-flight | A signed interim return to the coordinator (§3.5) at the moment it is established — the track's `upward_feedback` firing; the track transitions to `stinky` (§3.3) if the blocker stops progress |
| The coordinator's dispatch message to a lane | The signed brief of §1.5, hop 2 — coordinator identity, timestamp, lineage to the vision/brief |
| A lane's running notes / board updates | The agent's work log (§1.5, hop 3) — discrete, in order, failures and fixes included |
| A lane's completion report to the coordinator | The agent's signed return (hop 3): identity, timestamp, hash manifest — an input to validation, not a result shown to David as finished |
| The coordinator checking a return before relaying it | Validation (hop 4): hashes recomputed, artifacts re-read, claims checked against live state; unevidenced claims marked UNVERIFIED, repaired or surfaced as bumps |

Rules that follow from the mapping:

- **One dispatch = one track.** Work that arrives as one instruction
  is one track even if several lanes execute it; lanes are an
  execution detail inside the track, not separate accountabilities.
  Conversely, a genuinely separate instruction is a separate track,
  not a silent extension of an existing one.
- **Parallel tracks share the initiative, not the brief.** Each
  parallel lane works under its own brief (its own deliverables,
  tests, escalation trigger) so its return can be attested
  independently; a shared brief would make per-lane evidence
  unattributable.
- **Completion reports are drafts.** A lane's report becomes a return
  only when it is assembled into the track's `personal_artifact` —
  work + evidence + bumps + attestation. The coordinator assembling
  returns does not upgrade a draft's claims in the assembly; a claim
  the lane did not evidence stays marked as such.
- **Coordination gates are respected.** A lane that finds another
  lane's work in flight in the same surface does not write over it;
  the conflict is recorded in its own track and returned as a bump
  (§3.4) or — if it stops the lane's work — as a blocker, returned
  immediately per §3.5.

---

## 5. Worked Example — the APEX Benchmark Overhaul (retro-mapping)

**This is a retro-mapping.** The work below ran 2026-12-03 – 04 under
the operating conventions then in force; it did not run under this
protocol at the time. It is mapped here after the fact because it is
the clearest recent instance of the pattern, and the mapping is exact
enough to show what the protocol would have recorded.

**Vision (`mission` / `flow_initiative`).** David, 2026-12-03: build a
master tool in Python — one entry point, modules per page / function /
transform, templates read at runtime, one schema'd Postgres store —
replacing the relay of standalone scripts. Recorded in
`overhaul-spec-2026-12-03.md`, in his words, with his follow-on rulings
(Postgres over JSONL/SQLite; seals bind data, not pages) appended as
ruled, not rewritten into the original text.

**Dispatches (`cheddar_track` + `automation_brief`, parallel tracks
under the one initiative).** Among others, 2026-12-04:

- the overnight red team of the spec (returned 15 findings, each with
  a safe path — a red team under this protocol is a track whose brief
  is to attack the initiative's assumptions);
- the F-09 migration-inventory lane;
- the Stage 1 store-plan lane;
- the master-tool scaffold lane;
- the independent-verifier lane;
- the golden-corpus lane;
- the onlymodels-1 provisioning lane.

**Returns (`personal_artifact`).** Each lane returned its artifact
with a file-verification manifest — path, bytes, SHA-256 per file,
re-read from the final location — which is the attestation pattern of
§2.1 in working form: the claims recompute. The red team's return fed
fifteen amendment artifacts; David ruled on them in three passes on
2026-12-04 (seven security amendments as written; F-08 modified —
local Docker primary + DigitalOcean replica; the remaining seven with
two adjustments), and the amendments entered the spec as items 6–20
only on his ruling.

**The human gate (§2.2) in the example.** Muse's lanes produced and
attested everything above; nothing in it took production effect on
attestation. The amendments became spec only when David ruled. The
store build remains gated on his inventory dispositions and host
rulings; the master tool sits in a local repo, unpushed to any GitHub
home, until he names one.

**Bumps (§3.4) in the example.** The returns surfaced, among others:

- the golden-corpus lane **blocked** (§3.3): its scan of the site repo
  tripped an execution-risk check; it returned the plan complete and
  the copy unexecuted, naming the exact approval that unblocks it —
  rather than copying anyway or reporting a corpus that does not
  exist;
- the store-plan lane's evidence **bumped the vision's assumption**
  (§3.3): the spec had floated the Spark as the store host; the lane
  returned that the Spark is ARM (physical replication to an x86_64
  replica is impossible) and that park-1 is a 512 MB box — facts that
  changed the F-08 ruling David then made;
- the scaffold lane's first test run went **25/26**, because a test
  was wrong, not the code; the return said so, fixed the test, and
  re-ran 26/26 — the red → green record includes the false start.

Under the protocol, each of these is a required section of the
return, not a courtesy. The overhaul's returns happened to carry
them; the protocol makes carrying them the rule.

---

## 6. Adoption

- This protocol applies to projects David designates, starting with
  the projects already running in this pattern (the APEX Benchmark
  overhaul and the Ontos programme, per ADR-002's governance fold).
- **No retroactive signing.** Lanes dispatched before this protocol
  was adopted (including the overhaul lanes of §5) are not
  retroactively signed — their dispatches were conversations under
  the old conventions, and the record does not pretend otherwise.
  Their returns still pass through coordinator validation (§1.5,
  hop 4) before being relayed, and the protocol binds **every new
  dispatch** from adoption onward.
- Per Option A, the chain lives in the tools already in use — the
  status board, the dispatch texts, the completion reports, the
  spec files — with the field discipline of §1.2 and §1.4 applied.
  No Cheddar runtime is stood up to run this protocol.
- Enforcement status, honestly stated per the meta-invariant: the
  protocol's mechanical checks (hash lineage, schema conformance)
  ride on existing `[PLANNED]` enforcement (INV-001–005, INV-023);
  the attestation, bumps, and blocker-return requirements are
  discipline, verified by the human at the gate, until tooling
  exists. The protocol claims the discipline, not an enforcement
  reality it does not have.

## References

- `docs/invariants.md` — INV-003 (upstream traceability), INV-004/005
  (lineage), INV-020 (human ownership), INV-021 (human production
  authority), INV-023 (signature verification), INV-040/041 (states),
  INV-060–062 (TDD evidence), PROHIBIT-002/005
- `docs/artifact-hierarchy.md`, `docs/personal-artifacts.md`,
  `docs/ai-integration.md` — the chain and the AI/human split this
  protocol operationalises
- `docs/adr/ADR-002-ontos-governed-as-cheddar-programme.md` — the
  governance fold; Ontos work under this protocol runs as Cheddar
  tracks
- Option A adoption record (`cheddar-revisit/ADOPTION.md`) — the brief
  standard (§1.2) and the tools-not-runtime adoption form (§6)

## Revision History

| Date | Change |
|------|--------|
| 2026-12-04 | Adopted. David's ruling: Cheddar is the dispatch protocol for vision → dispatch → work → signed return. |
| 2026-12-04 | Signed-chain addendum folded in (§1.5, §2, §4, §6): David's full chain — signed briefs to agents, agent work logs and signed returns to the coordinator, coordinator validation, coordinator-signed consolidated return — attested as received by Violator_1_1 (Muse, coordinator), 2026-12-04 10:05 ET. |
| 2026-12-04 | Blocker-return amendment (§3.5, with §1.4, §1.5, §2.1, §3.3, §4): David's ruling "The agents also return blockers" — a blocker is returned as a signed interim return the moment it is established, naming the blocker, its evidence, its unblock condition, and who can unblock it; every signed return carries an explicit Blockers section ("none" stated, never omitted); the coordinator validates, resolves within standing authorisation, or surfaces it — a blocker never dies in the coordinator's inbox. |
