# The logic of the process

Why Cheddar is an alternate tool for aligning human and AI workers
at every level of a company. This page is the causal argument;
[MANIFESTO.md](MANIFESTO.md) is the commitment, [DECISIONS.md](DECISIONS.md)
is the ruled record, and [current-state.md](current-state.md) says
what is built. Where this page describes designed machinery, it
says so.

## The problem is mechanical

Most misalignment is not people refusing to align. It is:

- **Translation loss.** Work changes form as it descends: outcomes
  at the top, features in the mid stack, explicit loops near the
  dev (the conversion gradient, ruled 2026-12-04). Each conversion
  is a judgment. Unrecorded, it cannot be checked, appealed, or
  learned from — and the level that made it can blame the top for
  the outcome or the devs for the conversion.
- **Intent drift.** Summaries of summaries. By the leaf, the task
  no longer cites the words it serves, so nobody can tell faithful
  execution from a game of telephone.
- **Evidence loss upward.** Blockers, questions, and bad news are
  filtered by every level they pass. Leadership gets a rendering.
  The people closest to the work have the best evidence and the
  weakest channel.
- **State reconstruction.** Without a trustworthy current record,
  companies rebuild state in rooms, from memory: planning,
  stand-ups, reviews, status meetings. That was expensive for
  humans. For agents it does not work at all — an agent has no head
  between sessions, and a stand-up cannot synchronise one.
- **Unwitnessed AI speed.** Acceleration decoupled from judgment
  about what is worth building produces more output and flat
  outcomes. Output volume starts to impersonate progress.

## Mechanism → failure removed

| Mechanism | Failure it removes | Status |
|---|---|---|
| Forwarding core, verbatim, cited by ID + hash | Intent drift; paraphrase at each level | Built |
| Signed acts, stock GPG, registered keys | Unattributed claims; "someone decided" | Built |
| Chain-of-command distribution, direct reports, signed acceptance before carving | Skip-level tasking; shadow org charts | Built |
| Truckle as self-contained SOW | Tickets that need a meeting to explain them | Built, fields still growing |
| Carving with coverage and slots (returned / blocked / outstanding) | Work lost between tickets; silent unaccounted scope | Built |
| Questions as named holes; closure refused over holes | Silence mistaken for progress | Built |
| Blockers with unblock condition + named unblocker, delivered when established | Blocker latency until tomorrow's meeting; complaints with no exit | Built |
| Short loops, telemetry owed, null report, system auto-close labelled as system | Long silent periods; status reconstructed from memory | Built; scheduler not installed |
| Custody back to manager at loop end | Work stranded with no accountable next act | Built |
| Originator-only closure | Work declaring itself done | Built |
| KPIs with provenance, signed measurements | Numbers with no source; proxy metrics | Built; typed rollup derivation open |
| AI translation drafts, human certification per level | Unchecked mistranslation executed faithfully | Built layer; full correction loop designed |
| Level-scoped prompt compilation, visibility-bound | Agents aligned by ad-hoc prompts; leakage across seats | Built compiler |
| Agent positions with coordinator + delegation | AI as unaccountable side channel | Built positions; explicit pair object designed |
| Human/AI pair as unit of work | Unwitnessed acceleration | Ruled; pairing record designed |
| Mailbox derived from the record, above and below | Pull-only tools; copies that drift | Built mailbox; MCP transport designed |
| Foreign truckles: exposure, masked fork, transfer, dual telemetry | Hijacked employees; invisible cross-chain work | Built 2026-12-10 |
| Running threat model from signed acts | Annual binder nobody reads | Built engine; no UI yet |
| No ranking, no grading, aggregate capacity only | Graded people optimising for the grade, corrupting every input | By absence + boundary |
| TableX discovery → truckles → telemetry → insight | Running a workflow nobody certified | Designed, standalone first |

Read the table as the design discipline: a mechanism with no named
failure is ceremony, and a named failure with no mechanism is a
hole. Both get said out loud.

## Why the same record aligns humans and AI

Cheddar's purpose, in David's words on 2026-12-04: "Its for
human/ai alignment." Five properties do the work:

1. The human's vision stays verbatim and hash-recorded, never
   paraphrased by the AI.
2. The AI's judgment and disagreements are recorded in the track
   rather than silently applied.
3. Signatures run both ways: AI attestation up, human signature as
   the gate.
4. KPIs are the shared measurable ground truth both sides answer to.
5. Blockers and bumps are misalignment signals surfaced early,
   instead of smoothed over.

An agent entering a Cheddar org does not need a briefing meeting or
a hand-written mega-prompt. The org's vision, values, KPIs, chain,
and open work already exist as signed material; compilation scopes
it to the agent's level and the knowledge that level needs. A CEO
setting vision and KPIs is therefore also generating alignment
material for both people and models — as a by-product of doing the
normal work, not as a separate AI-governance project. Dual
readability is the same point at the artifact level: structured,
machine-readable source with a human rendering, kept consistent,
so the pair literally shares a state instead of maintaining two.

## Impact at every level

"This is all about enabling everyone in the stack to make an
impact regardless of you are setting goals and outcomes or you are
giving feedback on plans" (David, 2026-12-04).

- **Top, by direction:** mission, vision, outcomes, values, KPIs,
  cadence. No features prescribed at CEO level; a feature named
  there is a category error the record should make visible.
- **Middle, by translation and carving:** outcomes become features,
  features become loops. The converting level owns the choice and
  its delivery of the outcome. Features are replaceable; outcomes
  are stable at their level.
- **Leaves, by evidence:** work, blockers no level may drop,
  questions that leave holes, annotations, null reports with
  reasons, problem reports that correct sources, values at their
  own level.

The test is enumerable per position: acts it can originate that
alter what happens above, below, and in its own scope. A
receive-only position is a design defect.

## The overriding goal, and its guardrail

Make a company more efficient by optimizing every load-bearing
part — communications, expectations, employees, resources,
support — harmonizing delivery of the most capable product a
customer can get, humans and AI hand in hand, aligned and mutually
supportive.

"Optimizing employees" has a fixed meaning here: optimizing
everything around and for them. Clarity of intent, capability,
resources, AI access, support level made visible as a resourcing
fact, friction removed. Never ranking, grading, scoring, or a
per-person utilisation number. This is load-bearing, not kindness:
graded people optimise for the grade — feedback gets defensive,
annotations strategic, prototypes safe — and the honesty of every
input the system runs on degrades. Support, suggest, develop;
never rank. Capability bought by breaking mutual support is the
goal traded away.

## Against what? A fair contrast

Structural comparison only; no competitor claims. The longer
analysis is the 2026-12-04 Cheddar-vs-Agile/Scrum note (PROPOSED
analysis, in the project record), and its governing fact stands:
Scrum has been run by thousands of organisations, Cheddar by none.
Every "replaces" below is a mechanism argument, not an outcome claim.

- **Agile/Scrum ceremonies** compensate, at their best, for the
  absence of a trustworthy current record: planning decomposes,
  stand-ups surface blockers, reviews present evidence, retros
  find patterns, velocity proxies output. Cheddar maintains that
  record continuously, so the reconstruction function loses its
  job. What it does not replace is the social machinery —
  negotiation, cohesion, discovery in a room. Meetings for people
  stay; meetings as state machinery go. Cadence is a real trade:
  an org that needs external rhythm imposes it on top.
- **Ticket trackers** record tasks and columns well. A ticket
  usually does not carry verbatim signed intent, coverage against
  a whole, telemetry owed by period, or a closing authority — so
  "done" is a drag, not a signed state.
- **Goal/OKR frameworks** state targets and cascade them. The
  layer they typically miss is the work itself: signed conversion
  from outcome to feature to loop, and evidence returning with
  provenance to the exact KPI it measures.
- **Product-model critiques (e.g. the SVPG discussion in the
  record)** name the AI productivity paradox: AI accelerating the
  old project model while outcomes stay flat. Cheddar's answer in
  the record is pairing plus the gradient — the accelerator and
  the judge in the same unit, on the same loop, with a
  feature-outcome miss as a named state. One truckle flow typed by
  the gradient, not separate problem- and task-truckles.
- **Copilots and unsupervised automation** sit at the two ends
  Cheddar refuses: AI bolted onto a person with no position,
  delegation, or record; or AI running alone with no witness.
  Cheddar seats agents in the chart, paired and accountable.

## What would prove this wrong

Named unknowns, not rhetorical ones: whether signing friction can
be made a button push in production; whether three-day telemetry
stays honest at scale or becomes its own theater; whether
translation certification is real checking or rubber-stamping;
whether a real org's chart is clean enough for chain distribution
without dotted-line machinery (designed, not built); and whether
the record's weight pays for itself outside AI-heavy orgs. The
harness and org-shapes runs test logic, not adoption. A pilot on a
real org is the missing evidence.
