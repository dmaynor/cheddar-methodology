# CONTINUO doctrine: what Cheddar already had, and what it was missing

Status: doctrine **RULED by David, 2026-12-21** (recorded in
[DECISIONS.md](DECISIONS.md), D-2026-12-21-DOCTRINE and
D-2026-12-21-CONTINUO). App implementation of the two new rules in
§3–§4: **NOT BUILT** — follow-ups with acceptance criteria live in
[NEXT_STEPS.md](NEXT_STEPS.md) §3.5. Nothing in this document is a
claim that the app does these things today.

Source: CONTINUO, Hyperconstruct 087, generated 2026-12-21
independently of Cheddar (from figured bass, mission-type orders,
creole genesis, phenotypic plasticity, performance building codes,
and the mother sauces). David's observation on seeing it: it
supports Cheddar. His ruling: the doctrine informs the app, so what
CONTINUO identified as missing is incorporated here. This document
is the one place that mapping and those incorporations live; other
docs carry at most a pointer here.

## 1. Doctrine and app: the relationship, stated

Cheddar is two things: a **doctrine** — a way of working, stated as
principles, vocabulary, and mechanisms — and an **app**: the tool
that implements the doctrine on a signed record.

- The doctrine is spread **for free**. It is the public teaching:
  anyone may learn it, practise it, and teach it.
- The **tool is what is sold**. What a buyer pays for is everything
  doctrine alone cannot enforce: signatures and hash lineage,
  loop cadence and auto-close, undroppable blockers, derived
  telemetry, originator-gated closure.
- **The doctrine informs the app.** The app's mechanisms are the
  doctrine made enforceable; where the doctrine runs ahead of the
  app, the framework says so in those words (designed, not built),
  and where the app cannot yet enforce a doctrine rule, the rule
  is not claimed as app behaviour. The meta-rule binds both
  directions: Cheddar must never claim reality it cannot enforce,
  and the doctrine must never be trimmed to what the app happens
  to do today.

## 2. What Cheddar already had: the CONTINUO mapping

CONTINUO specifies five parts for an instruction that transmits
intent across conditions its author cannot foresee. Cheddar had
all five before CONTINUO was written:

| CONTINUO element | Cheddar mechanism | Where |
|---|---|---|
| Intent kernel — outcome + reason, mandatory, unparaphrasable | Human vision verbatim and hash-recorded (INV-063); operating principles cited verbatim from the top layer inside every truckle | domain-model, dispatch protocol, Addendum P/Q |
| Invariants — short, negative, absolute | The invariant set itself; no ranking or grading of people (Addendum AW/BG); a `prototype_learn` return never fills a `product_ship` slot; the human signature gate (INV-021); stock GPG only | invariants.md, NEXT_STEPS §3.5 |
| Realization produced locally by the performer | Carving: a truckle is business terms at the top, actionable and concrete as it flows down; each level re-realizes the level above in its own 3-day loops; nobody at the top writes the leaf's steps | concepts.md, Addendum R/M |
| Cadenza zone — named, lawful improvisation | Recorded judgment and disagreement in the track; loop override with detailed justification sent up; blockers filed as returns; loops claimed by choice; a receive-only position is a design defect (Addendum AT) | dispatch protocol, Addenda M/AT |
| Dissonance register — where the instruction failed, as the revision input | Upward telemetry; blockers as returns with a never-omitted Blockers section; auto-close returning "not completed, work so far"; bumps surfaced, never smoothed over | loop machinery, Addenda F/S |
| Gauging at the top | The originator is the ultimate closing authority on a truckle they started; returns report and never self-close; closure is refused over open holes | D-1210-CLOSE, concepts.md |

**Status note:** this table maps doctrine, not build status.
Per-element built/designed status lives in
[current-state.md](current-state.md) and
[features.md](features.md); several mapped mechanisms are
partial or designed there (e.g. loop claiming, values records),
and this table must not be read as claiming them built.

CONTINUO's contribution was never these. It was the two mechanisms
below, which Cheddar did not have, and one check (§5).

## 3. The Two-Realizations Rule (new doctrine, ruled 2026-12-21)

**Rule.** A dispatch or carve that carries a *method* — a pattern,
procedure, or worked example the receiver is expected to learn
from and reuse — must carry **two contrasting worked realizations
of the same intent**, never a single canonical example.

- **In Cheddar's vocabulary:** the two realizations are signed
  attachments on the truckle (or cited by ID + hash to returns that
  embody them), both citing the *same* forwarding core. They must
  genuinely contrast — different resources, conditions, or method —
  not two copies of one performance with the names changed.
- **Why:** one example becomes a template and gets copied; the
  copy rots when conditions change, silently. Two contrasting
  examples cannot both be copied, so the receiver is forced to
  extract the pattern the two share — and the shared pattern is
  the method, in the only form that survives changed conditions.
- **Scope:** teaching-bearing dispatches and carves — first-of-kind
  tracks, template and starter truckles, translation exemplars,
  any carve whose stated purpose includes reuse. Routine repeat
  dispatches under an already-certified template are out of scope:
  the template carries the pair, and the dispatch cites it.
- **Exemptions, named — never silent:** (a) *template-cited* —
  the pair lives on the cited template; (b) *incident lane*
  (Addendum BB) — dispatch proceeds on one realization, and the
  second is **owed**: it lands as a follow-up return, and the
  truckle does not close clean while it is owed (an owed second
  realization is a hole); (c) *named unknown* — the dispatcher
  records that no second realization exists yet and why. A
  teaching-bearing dispatch with one realization and no recorded
  exemption is incomplete.
- **App status: NOT BUILT.** No carriage field, completeness
  check, or owed-realization hole exists in the code today
  (verified by code reading, 2026-12-21). Build follow-ups:
  NEXT_STEPS §3.5.

## 4. The Variance Diagnostic (new doctrine, ruled 2026-12-21)

**Definition.** Across comparable loop returns under the same
truckle (or the same carve), read the pattern of variation:

| Reading | Pattern | Diagnosis | Fix addressed to |
|---|---|---|---|
| Transmitting | Methods vary, outcomes converge | Intent is transmitting; realization is adapting. Healthy. | None — this is the goal state |
| Template-copying | Methods identical, outcomes failing | The carve was over-specified, or a single example was copied as a template | The carve / dispatcher — re-carve, or supply the second realization (§3) |
| Ambiguous intent | Outcomes vary | The intent kernel or the principles are ambiguous *at that level* | The **originator** — sharpen the kernel or the principles; never worker discipline |

**The unit of analysis is the truckle, the carve, and the
document — never the person.** The diagnostic gauges whether a
*dispatch* transmitted its intent. It produces no per-person
score, ranking, ordering, grade, tier, or comparison, and no
output of it names a holder as its subject. This is a hard
boundary, not a presentation choice: it is Addendum AW (no
ranking, no grading — the system measures work, not people) and
Addendum BG (aggregate only) applied to this diagnostic by name.
A variance reading that implicates a level is addressed to that
level's *carve and kernel*, and the remedy runs through the
standing machinery (question return, problem report, re-carve) —
the same machinery, never a deficiency record against a person.
Signatures and attribution stand untouched: the record still
names who acted; what is refused is converting variance into a
judgment of persons.

**App status: NOT BUILT.** Telemetry and returns exist in the
app; no derivation computes these readings today (verified by
code reading, 2026-12-21). Build follow-ups: NEXT_STEPS §3.5.

## 5. The Revision Rule: checked — already covered, no new mechanism

CONTINUO's revision rule — revise only by sharpening intent,
adjusting an invariant, or replacing a realization, never by
merely adding detail — was checked against the framework before
adding anything. It is already covered, in Cheddar's own terms:

- **Explicitness gradient (Addendum M):** a level may not pass
  down an ambiguity it can resolve itself; unresolvable ambiguity
  goes up as a question return or is carried as a named unknown —
  added detail that buries ambiguity is exactly what this refuses.
- **INV-063:** a restatement of intent is a *new version of the
  upstream artifact* requiring the upstream owner's signature —
  intent is sharpened at its home, by its author, as a signed act,
  never by downstream elaboration.
- **Append-only lineage (PROHIBIT-001, Addenda B/Q):** values and
  intent change as new signed versions with the prior version
  retained — revision is replacement under signature, not editing
  in place, and not accretion.

No new mechanism is added for this rule. This section is the
cross-reference: a future proposal to "add a revision rule"
should be checked against Addendum M, INV-063, and this section
before it duplicates an existing mechanism under a new name.
