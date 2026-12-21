# ADR-002: Ontos Is Governed as a Cheddar Programme

**Status:** Accepted  
**Date:** 2026-12-04  
**Deciders:** David Maynor (ruling, 2026-12-04)

---

## Context

Ontos (github.com/dmaynor/ontos) is the open-source auto-ontology layer:
certification-first (an LLM proposes terms, a human certifies them,
deterministic serving, provenance on every answer), Apache-2.0, public.
Cheddar is the governance framework in this repo: who certifies, how
changes are proposed and decided, and the provenance of every artifact
in the mission → flow_initiative → cheddar_track → automation_brief →
personal_artifact lineage.

The two projects already share material. The certified-terms dictionary
(lessons/certified-terms-2026-12-02, extended 2026-12-03) lives in both
repos and is cross-referenced by SHA-256 hash — each side cites the
other's source by hash rather than by copy. Issue #18 in this repo
recorded the pairing (Ontos certified terms as the dictionary, Cheddar
as the governance layer, plus a deterministic checker) as a PARKED
proposal on 2026-11-09, awaiting David's word.

On 2026-12-04 David ruled on two related questions:

1. TDD is a standing discipline in both projects. In Cheddar it landed
   as Verification invariants INV-060–062 in `docs/invariants.md`
   (commit `1058545`).
2. Asked whether the ontology should fold into Cheddar, he ruled:
   **fold the governance, keep two repos.**

## Decision

Effective 2026-12-04:

- **Ontos remains a standalone public repo and product.** It is not
  merged into this repo, and this repo does not absorb its code,
  issues, or release history.
- **Ontos is governed as a Cheddar programme.** Its work runs as
  Cheddar tracks under this framework's artifact hierarchy and
  invariants. Cheddar is the governance home; Ontos is the product
  surface.
- **The certified-terms dictionary is shared.** It continues to live
  in both repos, cross-referenced by SHA-256 hash, as established
  2026-12-02. Neither side's copy is authoritative over the other's;
  the hash citation is the link.
- **The TDD discipline has a single home: this repo.**
  INV-060–062 in `docs/invariants.md` are the governing text. Ontos
  incorporates them **by reference and hash**, the same mechanism as
  the certified terms:
  - Governing commit: `1058545` (cheddar_framework, main)
  - Governing file: `docs/invariants.md`
  - File SHA-256 at that commit:
    `a44889ea3ed0277744236f220fa88833f667c3aefc2507d0145d92be73959419`
  - File size at that commit: 9,971 bytes

  If the invariants file changes, the citation is re-issued against
  the new commit and hash; Ontos never carries a forked copy of the
  discipline text.
- **Issue #18 is the standing arrangement, not a parked proposal.**
  The pairing it describes is in effect as of this ruling. The
  language-standard build work it scopes (governance spec, interface
  contract, deterministic checker, naming) remains tracked there and
  proceeds as Cheddar tracks when staffed; the *pairing itself* is no
  longer awaiting a decision.

## Rationale

- The projects do different jobs for different audiences. Ontos is a
  product with a public front door — a fresh-clone demo, an MCP
  surface, adopters who clone it for the semantic layer. Cheddar is a
  governance/accountability framework. Folding the product into the
  framework repo would bury the front door and drag the framework's
  parked backlog into the product's path.
- The governance, however, was already converging: one dictionary,
  cited by hash from both sides; one certification pattern (propose →
  human certifies → deterministic serving) that is simultaneously
  Ontos's product design and Cheddar's governance model. Two
  governance texts would drift; one home, incorporated by reference,
  cannot drift silently — a changed hash is a visible event.
- A full repo fold was also a reversal of Ontos's founding decision
  (2026-11-02: standalone, clean-room, public on its own). Nothing in
  the record since then argues the founding call was wrong.

## Consequences

- Ontos work items that need governance weight (term certification,
  behaviour-changing builds, completion claims) are expressed as
  Cheddar artifacts and are bound by INV-060–062 via the citation
  above.
- Discipline changes are made once, here, and propagate by
  re-citation. A stale citation in Ontos is a defect of the same
  class as a stale certified-terms hash.
- The Ontos-side incorporation (a governance reference in Ontos's own
  docs, pointing at this ADR and at INV-060–062 by commit + hash) is
  the mirror half of this record; it lands in the Ontos repo under
  its own commit.
- Issue #18 stays open as the standing record of the pairing and the
  tracker for its remaining build scope; it is no longer PARKED.

## Implementation

1. This ADR (cheddar_framework) — the governance record.
2. Comment on issue #18 recording the ruling and the status change
   from PARKED proposal to standing arrangement.
3. Ontos-side governance reference in dmaynor/ontos, citing this ADR
   and INV-060–062 by commit SHA + file SHA-256.

## Alternatives Considered

- **Fold Ontos fully into cheddar_framework.** Rejected: buries the
  product's public front door inside a framework repo, merges two
  issue backlogs and release histories, and reverses the 2026-11-02
  founding decision without cause.
- **Keep the projects fully separate, no formal pairing.** Rejected:
  the shared dictionary and shared certification pattern already make
  them one system in practice; leaving the pairing informal leaves
  the discipline to drift in two copies — the failure mode the
  hash-citation mechanism exists to prevent.

## References

- Issue #18 — Ontos pairing (this repo)
- `docs/invariants.md`, INV-060–062 (Verification invariants, TDD),
  commit `1058545`
- `lessons/certified-terms-2026-12-02.yaml` / `.md` — the shared
  dictionary and its hash cross-reference pattern
- ADR-001 — Artifact Hierarchy is Canonical

## Revision History

| Date | Change |
|------|--------|
| 2026-12-04 | Recorded. David's ruling: fold the governance, keep two repos. |
