# The Cheddar Purpose

> **DRAFT for David's edit — 2026-12-10.** Not adopted, not
> marketing copy. Every line is drawn from the ruled record
> (`docs/DECISIONS.md`); wording choices marked at the end are
> David's to rule on.

> **Coherence note (2026-12-21):** the adopted manifesto is
> [MANIFESTO.md](MANIFESTO.md); where the manifesto section
> below and MANIFESTO.md differ, MANIFESTO.md governs. This
> draft's remaining value is its principles and refusal list;
> its wording questions (end of file) are still David's.

## Manifesto

Cheddar exists so everyone in the stack can make an impact —
setting goals and outcomes, or giving feedback on plans — and so
humans and AI stay aligned on the same signed record instead of
reconstructing state in meetings.

We value:

**A signed record** over status theater

**The chain of command, real and inspectable** over skip-level
tasking and shadow org charts

**A self-contained truckle** over a ticket that needs a meeting
to explain it

**Translation at every level, certified by a human** over
platitudes handed down and detail nobody upstairs can read

**Three-day loops and telemetry** over two-week sprints and
ceremony

**Holes named** over silence

**Questions and blockers as work** over questions and blockers
as failure

**Measuring work** over ranking people

**Humans and agents in the same chart** over AI bolted on the side

**The originator closing what they started** over work that
declares itself done

That is: while there is value in the things on the right —
meetings, plans, boards — we value the things on the left more.
Team and org meetings still exist for people. They stop being
load-bearing for state.

## Why Cheddar exists

Scrum's ceremonies compensate for an absence: no trustworthy,
current, shared record of intent, work, blockers, and what has
actually been achieved, so the team rebuilds that state in a
room from memory. That was already expensive for humans. For a
mixed human/agent org it does not work at all: an agent has no
head between sessions, and a stand-up cannot synchronise one.
What aligns an agent is the same thing that should align the
humans — the record. (Analysis: cheddar-vs-Agile note,
2026-12-04, PROPOSED; the 3-day loop in it is ruled.)

So Cheddar maintains the record continuously, as a by-product
of doing the work: vision and KPIs cascade down the org chart,
each level carves truckles for its direct reports, leaves return
work or blockers, detail rises as metrics, and everyone can see
their scope. The stand-up, the status meeting, and sprint
planning are dead as state machinery. Kanban boards are replaced
by truckles.

Honesty first: Cheddar has never been run by a real organisation.
This is a design argument with a working engine and a harness,
not a track record. It must never claim reality it cannot
enforce.

## Principles

1. **The record is signed.** Consequential acts are signed with
   stock GPG and verified against a registered key. Unsigned,
   wrong-key, or unregistered is a refusal, not a warning. No
   bespoke crypto.

2. **Intent travels verbatim.** The forwarding core is never
   paraphrased. Downstream work cites upstream intent by ID and
   hash. Divergence is recorded as a question, bump, or blocker
   — never resolved by editing the human's words.

3. **AI translates; humans certify.** Part of Cheddar is using AI
   to make the translations between action and business language,
   and to generate system prompts and work prompts scoped to the
   user level and the knowledge needed at each org level
   (David, 2026-12-10). Outcomes at the top become features in
   the mid stack and loops at the dev; technical detail rises
   back as KPIs and coverage. The LLM creates a draft. Each level
   verifies the draft against the verbatim source and signs only
   what it has verified. Mistranslation is the load-bearing
   failure — the chain will faithfully execute it, signed and
   verifiable — so translation is named, checked, and measured,
   never treated as plumbing. A draft that cannot be verified is
   a failed translation, not a human failure.

4. **The chain is essential.** Downward distribution follows the
   org chart. A VP approves distribution to a director under the
   VP. Skip-level tasking is refused; intermediate levels accept,
   carve, and answer for their scope. Everything is visible and
   inspectable to the person and their chain of command. Upward
   visibility is total along the chain, not lateral.

5. **A truckle is a self-contained SOW.** Business terms at the
   top, actionable and concrete as it goes down, with values,
   acceptance criteria, lineage, budget and cost, and its
   telemetry. Attachments ride it; the truckle is the base object
   from carving to reporting complete.

6. **Loops, not sprints.** We shrink two-week sprints to
   something like 3-day loops of human and AI dev — less ceremony
   and more measurable progress. Three days is the recommendation;
   each org defines its own. Creation, testing, and education can
   keep different rhythms on the same truckle. A loop never
   extends itself: the worker details an override to the manager,
   or the loop closes and returns what was logged. At loop end
   the manager gets the truckle back, deals with blocker or
   extension, and sends it back.

7. **No period closes with no telemetry.** What has been done is
   sent. If nothing has been done, that is also telemetry.
   Employees can annotate the data at loop close — the data goes
   either way, which is the incentive to annotate.

8. **Questions are holes, not failures.** A question return leaves
   a named hole. Silence is not a state. A blocker names its
   unblock condition and who can unblock it, and reaches that
   person when it is established, not at tomorrow's meeting.

9. **The originator closes.** Returns report; they do not declare
   the root done. The person who started a truckle is its ultimate
   closing authority, and a truckle does not close over a hole.
   Mission, vision, and KPI truckles stay open collecting KPIs at
   the originator's cadence — monthly, quarterly, yearly.

10. **KPIs are measured, with provenance.** Levels distribute the
    KPIs they received, share full or assigned by signed choice,
    and keep level-specific KPIs where they belong. Speed is not a
    metric; loops are set for a reason.

11. **The org always knows what it is up against.** Like KPIs,
    Cheddar keeps a running threat model for the org and the
    product it builds (David, 2026-12-10) — living and signed,
    not an annual binder. It updates in real time from signed
    acts as work, incidents, and mitigations land; the current
    view is derived and history is preserved. Cadence review is
    re-certification, not the update mechanism.

12. **Values are guardrails now.** Values travel in truckles,
    signed and attributable, and constrain real work — so bad
    values do real damage. “Make no mistakes” is a bad one: it
    produces fewer reported mistakes, not fewer mistakes. Chronic
    value failure is a diagnosis — an unrealistic value or a
    material deficit — run on worker feedback, with guidance, not
    blame.

13. **No ranking, no grading, no surveillance.** Cheddar measures
    work, not people. It maps work, not people. Capacity is
    aggregate only; there is no per-person utilisation number.
    Support, suggest, develop — never rank. A support deficit must
    never be read as a slow person.

14. **Humans and agents, same chart.** Agent positions are v1,
    with a named coordinator and delegation. AI is paired with
    humans; the pair is the unit of work. Augmentation, not
    replacement: enabling people to do more. A CEO setting vision
    and KPIs is also generating alignment material for both people
    and models.

15. **Lateral work moves by signed act.** Foreign truckles carry
    dual telemetry — actuals to the owner in the original chain,
    helper effort up the helper's chain, correlated at height.
    Confidential work stays in the chain that owns it; masked forks
    expose the request, not the history. Nobody hijacks an employee
    and hides it from their boss.

16. **One datum, one home.** Data should not be duplicated into
    multiple places to update. Views are derived. One org, different
    schemas for different tasks.

17. **Evidence over assertion.** Behaviour changes are test-first;
    completion cites red → green evidence; a test that cannot fail
    is not evidence. Instrument failure is inconclusive, never a
    verdict about the subject.

18. **Standalone and honest.** Cheddar is a complete tool by itself.
    Buy TableX, get Cheddar; buy Cheddar, use it by itself. Once the
    workflow is done it can integrate so discovered workflows,
    questions asked, and decisions made become fabric we can sew in.
    Visibility and loop length are org posture, not false principle:
    tools connected together so an org can build the flow it wants.

19. **Optimize every load-bearing part, in harmony.** Communications,
    expectations, employees, resources, support — humans and AI
    working hand in hand, aligned, and mutually supportive, to
    deliver the most capable product a customer can get.
    "Optimizing employees" in this list has its fixed meaning
    (MANIFESTO.md; process-logic.md): optimizing everything
    around them — clarity, capability, resources, AI access —
    never ranking the person.

## What Cheddar refuses to be

- Surveillance software, an employee ranking, or a utilisation
  leaderboard.
- A board with columns someone drags to look done.
- A meeting schedule with software attached.
- An AI that silently narrows, widens, or softens a human's intent.
- A demo pretending to be production: seat switchers and verbose
  logging are dev conveniences, named as such.
- A claim it cannot enforce. Specced is specced, built is built.

## Wording for David to rule on

1. Ten manifesto values, or cut to six? Which lines are load-bearing?
2. “Status theater” — your phrase or too cute?
3. Threat model in the manifesto itself, or only principle 11?
4. “The stand-up… are dead” in the purpose doc, or keep the death
   certificate in the spec only?
5. TableX named in principle 18, or keep PURPOSE product-neutral?
6. “Maps work, not people” is TableX copy language reused here —
   keep, or Cheddar needs its own line?
7. Signatories / date line, like Agile, or none?
