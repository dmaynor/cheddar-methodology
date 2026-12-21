# Cheddar Domain Model

This document defines the canonical entities, relationships, and terminology for the Cheddar framework. All other documentation defers to this file for authoritative definitions.

---

## Purpose

Cheddar exists for **human/AI alignment** (A8, audit 2026-12-04; the framework owner's stated purpose, 2026-12-04).

The chain defined in this document is how a human's intent and an AI's work are kept measurably the same thing, from the CEO to every position on the org chart:

- The human's vision stays **verbatim and hash-recorded** — never paraphrased by the AI into something easier (see INV-063).
- The AI's judgment, alternatives, and disagreements are **recorded in the track**, not silently applied or silently suppressed.
- **Signatures run both ways**: AI attestation upward with evidence; the human signature as the gate on consequence (INV-020/021).
- **KPIs are the shared measurable ground truth** both sides answer to, embedded at every level of the chain and rolling up through it (see Measures and Roll-Up).
- **Blockers and bumps are misalignment signals**, surfaced early — the first visible symptom that the AI's model of the task and the human's intent have diverged (see `docs/dispatch-protocol.md`).

An implementation that reproduces the artifact shapes without carrying this purpose has not implemented Cheddar.

---

## Terminology

### Framework vs. Artifact Disambiguation

| Term | Meaning | Context |
|------|---------|---------|
| **Cheddar Framework** | The complete methodology for human/AI alignment — intent, work, and evidence on one signed record | When referring to the system as a whole |
| **Cheddar Track** | A specific artifact type capturing reproducible problems | When referring to `cheddar_track.yaml` artifacts |
| **Cheddar State** | Status enumeration for artifacts: `active`, `resolved`, `stinky` | When referring to the `cheddar_state` field |
| **Cheddar Stats** | Metrics about detected problems in documentation logs | When referring to the `cheddar_stats` block |

### Core Concepts

- **Artifact**: A signed, versioned YAML/JSON file that captures intent, work, or evidence within the accountability chain.
- **Lineage**: The cryptographic chain linking artifacts to their upstream sources and downstream dependents.
- **Truckle**: The sealed, signed package that travels between levels. A truckle's contents are the artifacts it carries, their lineage (IDs + hashes), and the sender's signature. It is sent **down** as a dispatch or **up** as a return / upward response — direction is a property of the journey, not of the package: one package type, two directions. A package is a truckle because it is sealed: its contents are enumerated and hashed, it is signed by its sender, and it is verifiable on arrival against the key registry. A package that cannot be verified on arrival is not a truckle; it is an unverified delivery. (Name, per David's ruling 2026-12-04: a truckle is the traditional small wheel a cheddar is made and shipped as — a whole, sealed unit.)
- **Alignment Fabric**: The merged context (`combined_context.yaml`) assembled from stacked artifacts that humans and AI consult before acting.
- **Principal Worker**: The human accountable for an artifact's correctness and completion.

---

## Entity Definitions

### 1. Mission Definition

The highest-level artifact defining organizational intent and success criteria.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `level` | string | ✓ | Always `"mission"` |
| `id` | string | ✓ | Stable unique identifier (e.g., `mission_qa_excellence_v1`) |
| `title` | string | ✓ | Snake_case identifier for the mission |
| `intent` | string | ✓ | Natural language statement of organizational purpose |
| `success_criteria` | list | ✓ | Measurable outcomes that define success; object entries are typed KPIs (see Measures and Roll-Up) |
| `authorized_roles` | list | ✓ | Roles permitted to modify this artifact (role-catalog IDs) |
| `org_unit` | string | | Org unit this artifact sits in |
| `org_level` | string | | Org level this artifact sits at |
| `cheddar_state` | string | | One of: `active`, `resolved`, `stinky` |
| `lineage` | object | ✓ | Cryptographic provenance (see Lineage Block) |

**Relationships:**
- Has no upstream artifact (root of chain)
- Enables one or more `flow_initiative` artifacts

---

### 2. Flow Initiative

Translates mission intent into departmental or system-level objectives.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `level` | string | ✓ | Always `"flow_initiative"` |
| `id` | string | ✓ | Stable unique identifier |
| `title` | string | ✓ | Snake_case identifier |
| `supports_upper_layer` | string | ✓ | ID of parent `mission_definition` or parent `flow_initiative` (same-type nesting, A3) |
| `objective` | string | ✓ | Concrete goal statement |
| `constraints` | list | | Guardrails and limitations |
| `telemetry_signals` | list | | Raw signal names to watch (untyped; superseded for measurement by `kpis`) |
| `kpis` | list | | Typed KPIs for this initiative (see Measures and Roll-Up) |
| `org_unit` | string | | Org unit this artifact sits in |
| `org_level` | string | | Org level this artifact sits at |
| `enables_lower_layer` | list | | What this initiative makes possible |
| `cheddar_state` | string | | One of: `active`, `resolved`, `stinky` |
| `lineage` | object | ✓ | Cryptographic provenance |

**Relationships:**
- Supports exactly one `mission_definition` or one parent `flow_initiative` (A3)
- Enables one or more `cheddar_track` artifacts

---

### 3. Cheddar Track

Captures reproducible problems, hypotheses, and candidate improvements.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `level` | string | ✓ | Always `"cheddar_track"` |
| `id` | string | ✓ | Stable unique identifier |
| `title` | string | ✓ | Snake_case identifier |
| `supports_upper_layer` | string | ✓ | ID of parent `flow_initiative` or parent `cheddar_track` (same-type nesting, A3) |
| `issue` | string | ✓ | Description of the problem |
| `hypotheses` | list | | Candidate explanations |
| `repro_steps` | list | | Steps to reproduce the issue |
| `measures` | list | | Typed measures this track is expected to move (see Measures and Roll-Up) |
| `org_unit` | string | | Org unit this artifact sits in |
| `org_level` | string | | Org level this artifact sits at |
| `upward_feedback` | string | | Conditions triggering escalation |
| `cheddar_state` | string | | One of: `active`, `resolved`, `stinky` |
| `lineage` | object | ✓ | Cryptographic provenance |

**Relationships:**
- Supports exactly one `flow_initiative` or one parent `cheddar_track` (A3)
- Enables one or more `automation_brief` artifacts

---

### 4. Automation Brief

Executable, testable contract binding human sign-off to automation.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `level` | string | ✓ | Always `"automation_brief"` |
| `id` | string | ✓ | Stable unique identifier |
| `title` | string | ✓ | Snake_case identifier |
| `supports_upper_layer` | string | ✓ | ID of parent `cheddar_track` |
| `owner` | string | ✓ | Principal worker accountable (typed principal reference: role-catalog ID or registered principal ID) |
| `deliverables` | list | ✓ | Concrete outputs |
| `tests` | list | ✓ | Validation criteria; `metric_threshold` tests may carry `metric` and `measured_value`/`measured_at`/`measured_source` |
| `kpis` | list | | Typed KPIs for this brief (see Measures and Roll-Up) |
| `change_management` | object | | Approvals, signature delegation chain, and rollback plan |
| `org_unit` | string | | Org unit this artifact sits in |
| `org_level` | string | | Org level this artifact sits at |
| `cheddar_state` | string | | One of: `active`, `resolved`, `stinky` |
| `lineage` | object | ✓ | Cryptographic provenance |

**Relationships:**
- Supports exactly one `cheddar_track`
- Enables one or more `personal_artifact` or `run_evidence` artifacts

---

### 5. Personal Artifact

Individual-level work contracts inheriting context from automation briefs or policies.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `level` | string | ✓ | Always `"personal"` |
| `id` | string | ✓ | Stable unique identifier |
| `title` | string | ✓ | Snake_case identifier |
| `supports_upper_layer` | string | ✓ | ID of parent artifact |
| `responsible_party` | string | ✓ | Individual accountable (typed principal reference) |
| `acceptance_criteria` | list | ✓ | Conditions for completion |
| `measures` | list | | Typed measures this person's work is expected to move (see Measures and Roll-Up) |
| `org_unit` | string | | Org unit this artifact sits in |
| `org_level` | string | | Org level this artifact sits at |
| `cheddar_state` | string | ✓ | One of: `active`, `resolved`, `stinky` |
| `lineage` | object | ✓ | Cryptographic provenance |

**Relationships:**
- Supports exactly one upstream artifact (typically `automation_brief`)
- Terminal node in hierarchy (no downstream artifacts)

---

### 6. Documentation Log

Append-only record of progress, blockers, and decisions.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `last_updated` | string | ✓ | ISO 8601 UTC timestamp |
| `author` | string | ✓ | Human or AI identifier |
| `entries` | list | ✓ | Ordered log entries |

**Entry Fields:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `date` | string | ✓ | ISO 8601 date |
| `summary` | string | ✓ | Brief description of progress |
| `what_we_are_doing` | string | | Current focus |
| `how_we_are_doing_it` | string | | Approach/methodology |
| `blockers` | list | | Current impediments |
| `cheddar_stats` | object | | Problem detection metrics |
| `cheddar_state` | string | | Current state |
| `next_steps` | list | | Planned actions |

---

### 7. Intent Node

Living statement of purpose replacing static tickets. Used in intent graph workflows.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | string | ✓ | Stable unique identifier |
| `description` | string | ✓ | Purpose statement |
| `dependencies` | list | | IDs of dependent nodes |
| `confidence` | float | | 0.0–1.0 certainty score |
| `entropy` | float | | Uncertainty measure |
| `owner` | string | ✓ | Accountable party |
| `updated_at` | string | ✓ | ISO 8601 timestamp |

**Note:** Intent nodes are a workflow pattern derived from the artifact hierarchy. The hierarchy remains canonical; intent graphs are computed views.

---

## Shared Structures

### Lineage Block

Every artifact includes a `lineage` block for cryptographic traceability.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `upstream_hash` | string | | SHA-256 hash of parent artifact (null for mission) |
| `hash` | string | ✓ | SHA-256 hash of this artifact's content |
| `signed_by` | string | | Typed principal reference (A4): role-catalog ID or registered principal ID that signed. INV-023 verification is implemented (see workflow-and-logic.md); a signature that does not verify is a refusal, not a claim |
| `timestamp` | string | ✓ | ISO 8601 signing timestamp |

### Measures and Roll-Up (A1/A2)

KPIs are embedded at every level of the chain in one typed shape, defined once in `schemas/common.schema.json` (`kpi`) and carried identically by every artifact schema:

| Level | Field | Carries |
|-------|-------|---------|
| mission | `success_criteria` (object entries) | The root metrics |
| flow_initiative | `kpis` | Initiative KPIs |
| cheddar_track | `measures` | What the track is expected to move |
| automation_brief | `kpis`; `tests[]` measured fields | Brief KPIs; observed values on metric-threshold tests |
| personal | `measures` | The individual-level measures |

A `kpi` object carries: `metric`, `comparator` (bounded enum), `target_value`, `unit`, `baseline`, `source`, `cadence` — and the roll-up fields:

- **`parent_metric`** — every non-mission measure names the metric declared by its parent artifact that it serves. The link is by declared reference, not by name coincidence in an example.
- **`rollup`** — a metric that has children declares how child values aggregate into it: `sum | weighted_mean | worst_case | all_children`.
- **`measured_value` / `measured_at` / `measured_source`** — where reality lands. A target with no observed-value field is a wish; these fields are the record.

**Orphan rule:** a measure whose `parent_metric` is missing, or names no metric its parent declares, is an orphan and fails lint — the same disposition the framework gives orphaned artifacts. Enforced by `lint/verify_measures.py` (runs in `lint/run_all.py`) under INV-052.

**Cascade obligation (ruled 2026-12-04):** publication of a vision creates a mandatory obligation for each of the publishing head's direct reports: publish a child vision that adds to the parent within their scope (citing the parent by ID + hash), create the tasks that carry their group's part of the work, and distribute the KPIs they inherited from their boss across their org — each inherited KPI either decomposed into child measures owned by named positions below (whose declared roll-up recomposes it) or carried whole by a named position. An inherited KPI with no owner below is *undistributed*, a named defect state, not a silent gap. The obligation recurses on each child publication down to leaf positions, whose obligation is tasks plus owning their measures directly. The orphan rule above is the bottom-up half of this discipline (a measure with no parent); distribution completeness is its top-down mirror (a KPI with no distribution) — see `docs/NEXT_STEPS.md` §3.5 for the follow-up work.

### Cheddar Stats Block

Metrics block for documentation logs.

| Field | Type | Description |
|-------|------|-------------|
| `total_cheddars_detected` | int | Total problems identified |
| `aligned_cheddars` | int | Problems with clear upstream traceability |
| `stinky_cheddars` | int | Problems without resolution path |

### Cheddar State Enumeration

| Value | Meaning |
|-------|---------|
| `active` | Work in progress |
| `resolved` | Completed successfully |
| `stinky` | Blocked, stale, or problematic |

---

## Relationship Hierarchy

```
mission_definition
    │
    └──► flow_initiative (1:N)
              │
              └──► cheddar_track (1:N)
                        │
                        └──► automation_brief (1:N)
                                  │
                                  └──► personal_artifact (1:N)
                                  │
                                  └──► run_evidence (1:N)
```

**Canonical Direction:**
- **Downward:** Intent flows from mission to personal artifacts
- **Upward:** Evidence and feedback flow from execution to mission

**Invariant:** The artifact hierarchy is canonical. Intent graphs are derived views computed from artifact relationships, not a separate data structure. See [ADR-001](adr/ADR-001-hierarchy-is-canonical.md) for rationale.

### Org Position and Nesting (A3)

The ladder is the canonical shape, not a claim that every org has exactly five layers:

- **Same-type nesting:** a `flow_initiative` may support a `flow_initiative`, and a `cheddar_track` may support a `cheddar_track`. An org with more intent layers than the base ladder (board → CEO → EVP → VP → director → manager → team lead → individual is ~8) nests initiatives or tracks rather than inventing new types. Lineage hash rules are unchanged by nesting, and cycle detection already forbids loops.
- **Org position:** every artifact may state `org_unit` and `org_level`, so where in the org a chain sits is recorded on the artifact, not inferred from prose.
- **Compression rule:** where an org chooses *not* to nest, adjacent org layers share one artifact layer and the artifact's `org_level` records the *highest* layer it represents; the compression is stated in the mission's `intent` or the initiative's `constraints`, never left silent. Silence about which org layers an artifact covers is the defect, not either choice.

### Verification Topology (A7)

At pilot scale, lineage verification is whole-set and file-based (`lint/verify_lineage.py` loads every artifact handed to it). That does not scale to a whole org, and the intended topology is stated now so the pilot shape is not mistaken for the design:

- **Repos:** one repo per org unit (the federation), not one global repo. Artifact IDs are namespaced by org unit (see ID Conventions), so the federation has one global uniqueness rule across repos.
- **Index:** a federated, persistent index over the per-unit repos replaces the in-memory index; verification reads the index, not a full glob of every artifact ever minted.
- **Incremental verification:** the steady-state check verifies the *changed chain* — the changed artifact, its ancestors to the mission root, and its declared measures' roll-up path — not the whole set. Whole-set verification remains the audit mode, run on a schedule, not the per-change gate.
- **Status:** this topology is specced here; the tooling is `[PLANNED]` (roadmap: `docs/NEXT_STEPS.md`, Tier 3.4). The current whole-set verifier is correct at pilot scale and must not be cited as evidence the topology exists.

---

## ID Conventions

Artifact IDs follow this pattern (A5):

```
{artifact_type}_{org_unit}_{descriptive_name}_v{version}
```

Examples:
- `mission_ml_platform_qa_excellence_v1`
- `flow_ml_platform_automated_regression_v2`
- `track_ml_platform_pr_coverage_gap_v1`
- `brief_ml_platform_prkin_v1`

**Uniqueness rule:** an ID is globally unique within the federation of repos — the org-unit segment is what makes hand-minting survivable at org scale. Two artifacts sharing one ID is a **collision**: `lint/verify_lineage.py` reports it as an error (INV-001), never a silent index overwrite. The resolution is to rename the later artifact (new ID, new version lineage recorded in its content), never to edit the earlier one in place.

**Legacy form:** IDs minted before A5 (`{type}_{name}_v{version}`, no org-unit segment) do not validate against current schemas. They are migrated by re-issuing the artifact under a namespaced ID as a new version, with the old ID named in the new artifact's content — not by silent rename.

Version numbers increment on semantic changes to the artifact's intent or contract.

---

## Field Naming Conventions

| Convention | Example | Usage |
|------------|---------|-------|
| Snake_case | `supports_upper_layer` | All field names |
| Snake_case | `reduce_false_positives` | Titles and IDs |
| ISO 8601 | `2026-01-06T00:00:00Z` | All timestamps |
| SHA-256 hex | `sha256:a1b2c3...` | All hashes |

---

## Validation Rules

1. Every artifact MUST have `level`, `id`, `title`, and `lineage` fields
2. Every non-mission artifact MUST have `supports_upper_layer` referencing a valid upstream ID
3. The `lineage.hash` MUST be computed from artifact content excluding the hash field itself
4. The `lineage.upstream_hash` MUST match the parent artifact's `lineage.hash`
5. The `cheddar_state` field, when present, MUST be one of: `active`, `resolved`, `stinky`

---

## Schema Files

Canonical schemas are defined in `/schemas/`:
- `mission_definition.schema.json`
- `flow_initiative.schema.json`
- `cheddar_track.schema.json`
- `automation_brief.schema.json`
- `personal_artifact.schema.json`
- `documentation_log.schema.json`

Example artifacts are in `/schemas/examples/`.
