# Concepts

The domain in plain language. Authoritative detail:
[domain-model.md](domain-model.md), [invariants.md](invariants.md),
[workflow-and-logic.md](workflow-and-logic.md) (code reading),
[DECISIONS.md](DECISIONS.md) (rulings).

## What Cheddar is for — and what is gained

Cheddar exists for human/AI alignment (domain-model.md §Purpose;
A8, 2026-12-04). The gain is stated in three layers
(NEXT_STEPS.md §3.5, on Addendum AX):

- **How — alignment.** Humans and AI stay aligned on the same
  signed record: vision verbatim and hash-recorded, AI judgment
  recorded rather than silently applied, signatures both ways
  with the human signature as the gate, KPIs as the shared
  measurable ground truth, blockers and bumps surfaced early as
  misalignment signals.
- **Who — impact at every position.** Enabling everyone in the
  stack to make an impact (Addendum AT): the top by direction,
  the middle by translation and carving, the leaves by evidence.
  No position is receive-only; a position that can originate
  nothing is a design defect, not a person defect.
- **What for — the overriding goal.** A more efficient
  organisation, every load-bearing part optimized in harmony,
  delivering the most capable product a customer can get, humans
  and AI working hand in hand (Addendum AX) — with "optimizing
  employees" fixed in meaning: everything around them, never
  ranking the person (Addenda AW/BG).

The named gains, in the commission's words (2026-12-14): agent
alignment, workflow discovery, and optimizing the workflow — one
process, not three products (MANIFESTO.md). The AI stance is
augmentation: built to make the human better, not to replace
them (Addendum AY). What is sold is the tool that implements
this on a signed record; the doctrine is spread for free
(§Doctrine and the app, below).

## Position, chart, chain

Work is addressed to **positions**, not loose people. A position is
`human` or `agent`, sits in one org chart, and may declare a
timezone and working window. Agent positions require a named
coordinator and a delegation note; human positions carry neither.
Above, below, and beside are computed from parent links, never
stored. Downward distribution follows the chart to direct reports
only — skip-level tasking is refused, because intermediate levels
must accept, carve, and answer for their scope. Visibility is
total upward along the chain, not lateral — visibility of the
work in the chain; Cheddar maps work, not people.

## Truckle

The base object: a sealed, signed, self-contained statement of
work. Business terms at the top, actionable and concrete as it
goes down. It carries the forwarding core, acceptance criteria,
root and originator, kind and cadence, loop length, parent ID and
hash, KPI, and SOW terms as built. Children are linked dispatches
under one root. Attachments ride the truckle; it is the object from
carving to reporting complete.

- **Forwarding core** — immutable intent, verbatim, cited by ID
  and hash. AI drafts sit beside it, never replace it.
- **Accept-local** — local terms offered and signed accept/decline,
  never inside the forwarding core.
- **Carving** — a recipient who has signed acceptance splits work
  to direct reports. There is no "slicing" operation.
- **Coverage and slots** — carved plus retained must equal the
  whole; uncarved and unaccounted scope is visible; slots derive
  as returned, blocked, or outstanding.
- **Two realizations** — a dispatch or carve carrying a method to
  be learned and reused carries two contrasting worked realizations
  of the same intent, never one canonical example: one example gets
  copied until it rots, two force the receiver to extract the
  shared pattern. Exemptions are named (template-cited, incident
  lane with the second realization owed, named unknown), never
  silent. Doctrine ruled 2026-12-21
  ([continuo-doctrine.md](continuo-doctrine.md) §3); **not built**.

Kinds are work, mission, vision, and KPI. Mission, vision, and KPI
truckles stay open collecting KPIs at the originator's cadence —
monthly, quarterly, yearly.

## Loop, custody, telemetry

A **loop** is one time-boxed period on a dispatch. Three days
recommended, org-definable; typed defaults are creation 3, testing
2, education 1, org posture wins. **Custody** is the holder while
a loop is open and the manager when it returns. **Telemetry** is
owed every period: work done, or a null report with a reason, or a
system auto-close labelled incomplete and never passed off as the
worker. Employees may annotate; the data goes either way.
Extensions need a signed, detailed holder request and a manager
decision. A loop never extends itself.

## Hole, blocker, question

A **hole** is a named missing thing, not silence — for example a
question return not followed by a work return on that dispatch. A
**blocker** names its unblock condition and who can unblock it, and
reaches that person when established. Questions and blockers are
work, not failure. A truckle does not close over a hole.

## Originator

The root truckle's creator and its ultimate closing authority.
Returns report; they never self-close. Closure is a signed act on
the root, refused over open question holes, resolving the tree.

## KPI

The shared measurable ground truth. Levels distribute the KPIs they
received and keep level-specific KPIs where they belong.
Measurements carry provenance; signed measurements are built, with
owner-only authority by default and org posture able to widen it.
Speed is not a metric. Nothing about a KPI ranks or grades a
person, and capacity is aggregate only.

## Foreign truckles

Work across chains or orgs moves only by signed act; raw cross-org
dispatch is refused.

- **Exposure** — scoped, revocable access for a helper, with dual
  telemetry: actuals to the owner in the original chain, helper
  effort up the helper's chain, correlated at height. The effort
  record has no content field.
- **Masked fork** — exposes the request, not the history;
  merge-back preserves the fork work without sharing prior
  confidential history.
- **Transfer** — a signed chain-assignment move. A truckle's home
  is the chain of the function that owns the work, not the chain of
  a person the work is about; an HR investigation is never exposed
  to its subject.

## Signing and custody of keys

Stock GPG only; no bespoke crypto. A signed act must verify against
the signer's registered public key before storage — no key, no
registration, or wrong key is a refusal and nothing is stored. A
non-root human signs only with a founder-countersigned registration
(2026-12-11). Records carry SHA-256 content hashes re-verified on
read; lineage over mutable records cites an identity hash so state
transitions cannot rot citations. Demo key files are a dev
convenience holding private keys in the clear — never production
custody, never committed.

## Threat model, values, fabric

Like KPIs, a running threat model for the org and the product it
builds: living, signed, updated from signed acts, current view
derived, history preserved, cadence review as re-certification.
Values travel in truckles and constrain real work, so bad values do
real damage — "make no mistakes" produces fewer reported mistakes,
not fewer mistakes. Questions asked and decisions made are fabric
the record keeps. Values records and diagnosis are designed, not
yet built — and a diagnosis, when built, is of the value or the
material deficit, never a grade of a person; the threat engine
is built with no UI yet.

## Variance diagnostic

Across comparable loop returns under one truckle, the pattern of
variation is a reading about the *dispatch*, never the person:
methods varying while outcomes converge means intent is
transmitting; identical methods with failing outcomes means the
carve was over-specified or an example was copied as a template;
outcomes varying means the intent or principles are ambiguous at
that level, and the fix belongs to the originator. It produces no
per-person score, ranking, or ordering — it gauges truckles and
documents, under the no-ranking boundary by name. Doctrine ruled
2026-12-21 ([continuo-doctrine.md](continuo-doctrine.md) §4);
**not built** — telemetry and returns exist, the derivation does not.

## One datum, one home

Data is not duplicated into multiple places to update. Mailboxes,
dashboards, coverage, and prompt packs are derivations from signed
source. One org, different schemas for different tasks.

## Doctrine and the app

Cheddar is a doctrine and an app. The doctrine — the way of
working, its principles and vocabulary — is spread for free; the
tool that implements it on a signed record is what is sold. The
doctrine informs the app: the app's mechanisms are the doctrine
made enforceable, and where the doctrine runs ahead of the app
the record says designed, not built. Ruled 2026-12-21;
[continuo-doctrine.md](continuo-doctrine.md) §1.
