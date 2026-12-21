# Cheddar decisions log

Living ADR-style log. Base for status claims: `e08174c`
(2026-12-10). The 2026-12-04 site spec
(`cheddar-site-spec-draft-2026-12-04.md`, 10,533 lines, held
outside this repo in the cheddar-revisit record) governs over
any summary here; line pointers are to that file. Verbatim
means the source labels it verbatim; spelling is preserved.
Coordinator/engineering decisions are labelled as such and are
never dressed as David rulings. Existing ADRs stay in
`docs/adr/` and are indexed below, not duplicated.

Status words: **built** (in code at base), **partially built**,
**specced**, **principle/purpose**, **superseded/deferred**,
**building 2026-12-10** (parallel lane that night; not in base,
coordinator folds in after merge).

## Earlier and framework decisions

### D-ADR-001 — Hierarchy is canonical
- **Date / decider:** 2026-01-06 per ADR index / framework ADR.
- **Context:** Artifact hierarchy vs intent graphs.
- **Decision:** “The artifact hierarchy is canonical. Intent graphs are derived views.”
- **Consequences:** One place to update relationships; graphs computed.
- **Status:** accepted. **Source:** `docs/adr/ADR-001-hierarchy-is-canonical.md`.

### D-2026-11-03 — Option A adoption
- **Date / decider:** 2026-11-03 / David: “Adopt Option A — Cheddar discipline inside the current tools”.
- **Context:** Revisit of Cheddar against tools already in use.
- **Decision:** Every issue has a parent, one state vocabulary (`active/resolved/stinky`), briefs state parent and upward-feedback trigger, stinky/orphans mechanical.
- **Consequences:** Discipline preceded the standalone app.
- **Status:** adopted; state vocabulary built. **Source:** cheddar-revisit `ADOPTION.md`.

### D-ADR-002 — Ontos governed as a Cheddar programme
- **Date / decider:** 2026-12-04 / David (ADR records the ruling).
- **Context:** Fold repos or fold governance?
- **Decision:** Two repos; Ontos standalone, governed as a Cheddar programme; TDD text single-homed here, incorporated by reference+hash.
- **Consequences:** No forked discipline text.
- **Status:** accepted. **Source:** `docs/adr/ADR-002-ontos-governed-as-cheddar-programme.md`.

### D-2026-12-04-TDD — Test-first invariants
- **Date / decider:** 2026-12-04 / framework owner ruling recorded in invariants.
- **Context:** Completion claims without falsifiable evidence.
- **Decision:** INV-060 red test first, INV-061 completion cites red→green, INV-062 a test that cannot fail is not evidence.
- **Consequences:** Enforcement marked `[PLANNED]` in invariants; build lanes practise it.
- **Status:** principle, practised; mechanical enforcement planned. **Source:** `docs/invariants.md`.

### D-2026-12-04-A8 — Alignment purpose and INV-063
- **Date / decider:** 2026-12-04 / audit amendments A1–A8.
- **Context:** Purpose must be enforceable-shaped.
- **Decision:** Intent is referenced by ID+hash, never paraphrased; divergence is a bump/blocker, never an edit of the human's words.
- **Consequences:** Forwarding core travels verbatim beside any AI draft.
- **Status:** partially built. **Source:** `docs/invariants.md`, `docs/domain-model.md`.

## 2026-12-04 ruled addenda

### D-2026-12-04-L1200 — Addendum A: GPG signing
- **Date / decider:** 2026-12-04 10:27 ET / David.
- **Context:** Login identity vs signing identity; bespoke key ceremony proposed.
- **Decision (verbatim):** “Use standard accounts now that require the generation of a signing key in that users settings. We can use gpg to do the signing.”
- **Consequences:** OpenPGP/GPG; one person record; Ed25519 enrolment design superseded. Closed again 17:57 (below).
- **Status at e08174c:** stock GPG built; in-settings generation flow not.
- **Source:** spec L1192/L1200; `docs/invariants.md` INV-023.

### D-2026-12-04-L1271 — Addendum B: vision workflow
- **Date / decider:** 2026-12-04 10:31 ET / David.
- **Context:** How a head's vision and KPIs become signed state.
- **Decision (verbatim):** “in the org chart the head sets a vision and KPIs, they can send drafts for comments to direct reports or ai. With comments addressed they sign and publish it.”
- **Consequences:** Draft → comment → addressed → sign → publish at every level.
- **Status at e08174c:** partially built (mission, cadence truckles, signature flow; no draft/comment lifecycle).
- **Source:** spec L1271.

### D-2026-12-04-L1341 — RULED ADDENDUM C — The cascade obligation (David's ruling, 2026-12-04 10:33 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “The direct reports get it and half to add to it with their groups vision, tasks, and they take the KPIs from their boss and distribute they in their org.”
- **Consequences:** Publication creates work for direct reports; chain carving exists at base, an explicit cascade-obligation item does not.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L1341.

### D-2026-12-04-L1431 — RULED ADDENDUM D — KPI sharing scope at each level (David's ruling, 2026-12-04 10:34 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Levels can decide to share the full KPIs or just ones they are assigning to direct reports.”
- **Consequences:** Sharing scope is a signed choice, not a display preference; no SHARE-FULL/SHARE-ASSIGNED record at base.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L1431.

### D-2026-12-04-L1533 — RULED ADDENDUM E — Partial views and level-specific KPIs (David's ruling, 2026-12-04 10:37 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “If you boss shows you partial then you start with the partial view you can break down and assign. Some KPIs are at the VP or director level specific for them they might not want to share.”
- **Consequences:** A level cascades only from what it received; level-specific KPIs may be retained. Chain visibility exists; received-set completeness does not.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L1533.

### D-2026-12-04-L1625 — RULED ADDENDUM F — The upward response (David's ruling, 2026-12-04 10:40 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “So when you get to the leaf nodes of the org. They respond with work or blockers back up. Any level can fork and create an upward response that carries work, blockers and the ability to translate that to KPI data.”
- **Consequences:** Leaves return work or blockers; levels may fork upward responses carrying KPI translation. Returns/blockers exist; automatic KPI translation does not.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L1625.

### D-2026-12-04-L1753 — RULED ADDENDUM G — Prompt compilation (David's ruling, 2026-12-04 10:43 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “As the flow goes downward the vision, tasks, requirements, kpis gets translated into prompts for ai including a system prompt for the org that describes the org, the cheddar process, etc. this means a ceo setting vision and KPIs is also generating alignment material for both people and models.”
- **Consequences:** Vision/tasks/requirements/KPIs compile into org system and work prompts; setting vision is also generating alignment material for people and models.
- **Status at e08174c:** specced — AI layer building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L1753.

### D-2026-12-04-L1871 — RULED ADDENDUM H — The problem-correction loop (David's ruling, 2026-12-04 10:45 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “If there is a problem you use a chatbot and describe the issue and it will correct the prompt and resign it.”
- **Consequences:** Plain-language problem intake becomes a signed problem report and a corrected, re-signed prompt; no side-channel prompt edits.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L1871.

### D-2026-12-04-L1986 — RULED ADDENDUM I — Dual-mode build: TableX integration or standalone (David's ruling, 2026-12-04 10:48 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “It needs to be built to integrate with tablex or as a standalone app.”
- **Consequences:** One product, two modes; amended 16:43 to standalone first.
- **Status at e08174c:** standalone built; integrated deferred.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L1986.

### D-2026-12-04-L2115 — RULED ADDENDUM J — One org, different schemas for different tasks (David's ruling, 2026-12-04 10:50 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “If an org is using cheddar and tablex I saw one org with different schemas for different tasks.”
- **Consequences:** Unity at org/chain/registry, diversity in per-task schemas; no mega-schema.
- **Status at e08174c:** specced / principle.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L2115.

### D-2026-12-04-L2236 — RULED ADDENDUM K — One datum, one home: the single-source-of-truth principle (David's ruling, 2026-12-04 10:51 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “But data shouldn't be duplicated requiring multi places to update the same data. This is what drives my one org.”
- **Consequences:** Every datum has one authoritative home; derived views instead of duplicated copies.
- **Status at e08174c:** principle; partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L2236.

### D-2026-12-04-L2368 — RULED ADDENDUM L — Packaging and entitlement: buy TableX, get Cheddar; buy Cheddar, use it by itself (David's ruling, 2026-12-04 10:53 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “If you buy tablex you get cheddar. If you buy cheddar you can use it by its self.”
- **Consequences:** TableX includes Cheddar, never the reverse; standalone Cheddar is complete. No entitlement record at base.
- **Annotation (2026-12-21, D-2026-12-21-DOCTRINE):** under the doctrine/tool split, what is sold is the tool; the doctrine is spread for free. "Buy Cheddar" in this entry means buy the tool. No pricing is recorded.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L2368.

### D-2026-12-04-L2493 — RULED ADDENDUM M — The operating model: explicitness downward, loops assigned, results rise to the tasker, cross-org help and the blocker clear (David's ruling, 2026-12-04 11:00 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “You see we have top to bottom instructions. With the tasks and needed results getting more explicit the lower they go. For management they can take a task and break it into 3 day loops and assign loops to a person, a pair, or a person and an ai including resource allocation for it. When work produces results or blockers it rises to the person that tasks it. They might need cross org work which can be linked from that level to the level in the other group that can help. The help is done and reaarives to the manager, who can send a blocker clear message back down. All signed and tracked.”
- **Consequences:** Explicitness increases downward, loops are assigned with resources, results rise to the tasker, blockers get cleared.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L2493.

### D-2026-12-04-L2702 — RULED ADDENDUM N — Long tasks loop by loop, progress reports in flight, standing visibility (David's ruling, 2026-12-04 11:03 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “As things go down the vision and KPIs become more actionable tasks and results. A team manager can split tasks into 3 day loops and assign. They may get a 2 month task but they will handle it 3 day loops at a time. Progresss reports that come back from the workers and ai go back to manager and is shareable upwards. At any point anybody in the chain of command can see where they stand.”
- **Consequences:** Long work is handled loop by loop with progress in flight and standing chain visibility.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L2702.

### D-2026-12-04-L2857 — RULED ADDENDUM O — The horizon cascade: company goal to loop scope, prompts at every layer (David's ruling, 2026-12-04 11:06 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “I envision a ceo setting an overall company goal and a yearly goal. His direct reports translates that into bi-yearly and quarterly goals. Their direct reports have monthly, weekly, loop scopes and so on. At each layer the requirements get more directly actionable and the llm prompt is generated as well.”
- **Consequences:** Company/yearly goals translate through bi-yearly/quarterly to monthly/weekly/loop scopes, prompts at every layer. Cadence kinds exist; horizon lifecycle does not.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L2857.

### D-2026-12-04-L3023 — RULED ADDENDUM P — The signed package is a truckle (David's ruling, 2026-12-04 11:13 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Call it a truckle.”
- **Consequences:** The signed package is a truckle — David, 2026-12-10: “i love the term truckle”.
- **Status at e08174c:** built (name and envelope).
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L3023.

### D-2026-12-04-L3080 — RULED ADDENDUM Q — Values travel in truckles (David's ruling, 2026-12-04 11:15 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “So values can be part of truckles. Values set by CEO are mutable. Direct reports can add more values for their groups and teams and the truckles are part of the signed content so it's easy to see who added what. The values also are used in prompt generation”
- **Consequences:** Values are signed truckle content, attributable to who added them, and feed prompt generation; no structured values record at base.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L3080.

### D-2026-12-04-L3172 — RULED ADDENDUM R — The anatomy of a truckle: forwarding core, accept-local values, carving (David's ruling, 2026-12-04 11:19 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “We need to separate the truckle into immutable values that have to go forward vs values that level can accept (it's not forwarded down) or carving the truckle (where a requirement task or kpi can be split amongst direct reports.”
- **Consequences:** Forwarding core travels verbatim (built); accept-local values and coverage accounting were NEXT at base.
- **Status at e08174c:** partially built — coverage building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L3172.

### D-2026-12-04-L3288 — RULED ADDENDUM S — The upward reversal: detail rises as metrics, and rising truckles fill the carve (David's ruling, 2026-12-04 11:21 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “But as it goes up it reverses. From technical details into KPIs metrics and truckle coverage. Once at a level where a manager can carve a truckle to assign different workers and loops, the rising truckles automatically fill in the carved statues.”
- **Consequences:** Technical detail rises as metrics/coverage; question holes exist, full slot derivation was NEXT at base.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L3288.

### D-2026-12-04-L3399 — RULED ADDENDUM T — The flow is continuous, and everyone has a dashboard (David's ruling, 2026-12-04 11:24 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “And everything flows upward constantly going trough the tech to verbiage and metrics all the way back to the ceo. This is where the dashboard comes into play. Everyone has a dashboard that shows their state and the state of what they are responsible for.”
- **Consequences:** Continuous upward flow and a dashboard per person; mailbox/org/KPI views exist, a full dashboard does not.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L3399.

### D-2026-12-04-L3519 — RULED ADDENDUM U — Every level sees its scope, and status stops being a document (David's ruling, 2026-12-04 11:27 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “This means at any point the ceo can see how his company is doing. A vp can see his org. A director can see his teams. Managers see their teams. All updating in real time reducing the need for purpose written status reports or meetings. Not truckle discussion meetings can happen at a less frequent pace.”
- **Consequences:** Status is derived state, not a purpose-written document.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L3519.

### D-2026-12-04-L3627 — RULED ADDENDUM V — The meeting taxonomy, completed: people and org meetings are not the system's business (David's ruling, 2026-12-04 11:29 ET — a refinement of Addendum U)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “There are still needs for team and org meetings to discuss non task related things, pto, questions about future direction, team building.”
- **Consequences:** Team/org meetings for non-task matters remain; the system does not claim them.
- **Status at e08174c:** principle.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L3627.

### D-2026-12-04-L3714 — RULED ADDENDUM W — Death certificate: the stand-up, the status meeting, and sprint planning (David's ruling, 2026-12-04 11:29 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “But the "stand up" and the "status meeting" and "sprint planning" are dead”
- **Consequences:** Stand-up, status meeting and sprint planning lose their state-reconstruction job.
- **Status at e08174c:** principle.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L3714.

### D-2026-12-04-L3782 — RULED ADDENDUM Y — Carved loop sequences: a requirement becomes a sequence of 3-day loops, assigned or claimed (David's ruling, 2026-12-04 11:32 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “We can have a state where a manager carves a requirement in a truckle into 3 day loops that might cover two months. He can assign them or let his employees select them from a sequence preserving format.”
- **Consequences:** A requirement may become a sequence of loops, assigned or claimed in sequence-preserving form.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L3782.

### D-2026-12-04-L3898 — RULED ADDENDUM X — Kanban boards are replaced by truckles (David's ruling, 2026-12-04 11:30 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Things like kanban boards are replaced by truckles”
- **Consequences:** Truckles (and derived cases for river work) replace board columns as stored status.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L3898.

### D-2026-12-04-L3970 — RULED ADDENDUM Z — The conversion gradient: outcomes at the top, features in the mid stack, loops at the dev (David's ruling, 2026-12-04 11:56 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “I want outcomes. In mid stack that convert to features the closer to a dev you get”
- **Consequences:** Outcomes at top convert to features in the mid stack and loops near the dev.
- **Status at e08174c:** principle / partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L3970.

### D-2026-12-04-L4087 — RULED ADDENDUM AA — AI is paired with humans: the pair is the unit of work (David's ruling, 2026-12-04 12:02 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Because in our model ai is paired with humans”
- **Consequences:** Agent positions exist; an explicit human+AI pair object does not at base.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L4087.

### D-2026-12-04-L4182 — RULED ADDENDUM AB — The truckle's ledger: work time tracked, budget vs cost (David's ruling, 2026-12-04 12:03 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “We need to track work time and have a truckle portion devoted to budget vs cost.”
- **Consequences:** Work time, budget vs cost on the truckle.
- **Status at e08174c:** specced — building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L4182.

### D-2026-12-04-L4288 — RULED AMENDMENT TO ADDENDUM AB — Loops are set for a reason: speed is not a metric (David's clarification, 2026-12-04 12:05 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Fastest isn't important as the loops are set for a reason.”
- **Consequences:** Loop length is set for a reason; fastest is not the metric.
- **Status at e08174c:** principle.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L4288.

### D-2026-12-04-L4326 — RULED ADDENDUM AC — Cadences compose: each scope keeps its own rhythm, and returns hand off between them (David's ruling, 2026-12-04 12:06 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “A 3 day cadence for some can then lead to a 2 day ci/cd and qa”
- **Consequences:** Cadences compose (e.g. creation then CI/CD/QA); base has one org loop length.
- **Status at e08174c:** partially built — typed loops building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L4326.

### D-2026-12-04-L4419 — RULED AMENDMENT TO ADDENDUM AC — It is the same truckle: CI/CD and QA are parts of the work, and cadence attaches to loop type (David's correction, 2026-12-04 12:09 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “It's the same truckle that was dispatched from the carving. Ci/cd and qa are parts of the work. Creation of feathers, fixes, handling customer bug reports are all 3 day loops. Testing them are two day loops.”
- **Consequences:** Same truckle; CI/CD/QA are parts of the work; cadence attaches to loop type (creation 3-day, testing 2-day in the ruling).
- **Status at e08174c:** specced — typed loops building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L4419.

### D-2026-12-04-L4499 — RULED ADDENDUM AD — The truckle is the base object: one identity from carving to reporting complete (David's ruling, 2026-12-04 12:10 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Things can be attached to the truckle like a customer report and logs, but the truckle is the base object and from carving to reporting complete it's the same truckle.”
- **Consequences:** Attachments ride the truckle; identity runs carving to complete. At base children are linked dispatches under one root, so literal single-record identity is a named tension.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L4499.

### D-2026-12-04-L4589 — RULED ADDENDUM AE — Support on a foreign truckle: exposure, dual telemetry, correlation at height (David's ruling, 2026-12-04 12:14 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “We can build workflows in for when a team needs another teams support. The truckle is exposed to the other team. Telemetry continues from the truckle up through its original dispatch path. But the team working on the truckle can send up telemetry on work on a forgien truckle. These gets correlated in higher views.”
- **Consequences:** Foreign-truckle exposure, telemetry up the original path plus helper-chain effort, correlation only at height.
- **Status at e08174c:** specced — building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L4589.

### D-2026-12-04-L4705 — RULED AMENDMENT TO ADDENDUM AB — Cost and resources are tracked at every step (David's ruling, 2026-12-04 12:15 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “And of course cost and resources (like ai) are tracked at every step”
- **Consequences:** Cost/resources including AI tracked at every step.
- **Status at e08174c:** specced — building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L4705.

### D-2026-12-04-L4770 — RULED AMENDMENT TO ADDENDA AC/AE — Loop-close telemetry is owed up the truckle's path, whoever holds the truckle (David's ruling, 2026-12-04 12:19 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Right, even though the truckle is going to a different person/team for qa/ci-cd when the loop period closes telemetry is reported up that it has closed.”
- **Consequences:** Loop-close telemetry is owed up the truckle path whoever holds it.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L4770.

### D-2026-12-04-L4843 — RULED ADDENDUM AF — Loop extension: a loop never extends itself (David's ruling, 2026-12-04 12:20 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “In order to extend a loop a dev needs to request an extension from their manager.”
- **Consequences:** Extension requires a manager decision; a loop never extends itself.
- **Status at e08174c:** built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L4843.

### D-2026-12-04-L4931 — RULED AMENDMENT TO THE AC/AE LOOP-CLOSE AMENDMENT — No period closes with no telemetry: nothing done is also telemetry (David's ruling, 2026-12-04 12:20 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “And no period closes with no telemetry, what has been done is sent. If nothing has been done that is also telemetry.”
- **Consequences:** Nothing done is telemetry; base auto-close reports logged work or none, via explicit sweep only.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L4931.

### D-2026-12-04-L4992 — RULED ADDENDUM AG — Availability is taken into account: loops are planned against real calendars (David's ruling, 2026-12-04 12:21 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Pto, sick days, holidays, company events can be taken into account”
- **Consequences:** Working windows/timezones exist; PTO/sick/holiday calendars do not.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L4992.

### D-2026-12-04-L5068 — RECORDED FUTURE ADDITION — Calendar reading and automated truckle adding (David's direction, 2026-12-04 12:26 ET) — NOT a ruled addendum

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision:** RECORDED FUTURE ADDITION — Calendar reading and automated truckle adding (David's direction, 2026-12-04 12:26 ET) — NOT a ruled addendum (see source for the recorded words).
- **Consequences:** Calendar reading and automated truckle adding are explicitly not the current model.
- **Status at e08174c:** future direction, not ruled.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L5068.

### D-2026-12-04-L5171 — RULED ADDENDUM AH — Loop intent: `prototype_learn` and `product_ship` (David's ruling, 2026-12-04 12:29 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “We will call them prototype_learn and product_ship.”
- **Consequences:** Loop intent names are prototype_learn and product_ship.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L5171.

### D-2026-12-04-L5272 — RULED ADDENDUM AI — Innovation is filled by prototypes; transferable counts the ones that ship (David's ruling, 2026-12-04 12:31 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Prototype is how an innovation metric is filled. We also track transferable or the amount of prototypes the end up shipping”
- **Consequences:** Innovation is filled by prototypes; transferable counts prototypes that ship.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L5272.

### D-2026-12-04-L5361 — RULED ADDENDUM AJ — Prototype to shipping is a promotion: workflow, sign-off, integration loop (David's ruling, 2026-12-04 12:32 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “From prototype to shipping is a promotion and needs a promotion workflow and sign off and in some cases integration loop”
- **Consequences:** Prototype-to-shipping is a signed promotion, sometimes with an integration loop.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L5361.

### D-2026-12-04-L5466 — RULED ADDENDUM AK — Education loops: 1-day loops at set ranges, extracted from truckles and horizons (David's ruling, 2026-12-04 12:35 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “There is also ongoing employee education in their field. 1 day loops at set ranges of time tasks the person on an education/self improvement mini class. These are extracted from truckles and things like short term (2 quarters in the future) to long term 1-3 years.”
- **Consequences:** 1-day education loops at set ranges, extracted from truckles and horizons.
- **Status at e08174c:** specced — typed loops building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L5466.

### D-2026-12-04-L5573 — RULED AMENDMENT TO ADDENDUM AK — A third source: new technology on the roadmap (David's ruling, 2026-12-04 12:37 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Or new technology on the road map.”
- **Consequences:** New technology on the roadmap is a third education source.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L5573.

### D-2026-12-04-L5633 — RULED ADDENDUM AL — Signing is a button push: the key is generated and used for them (David's ruling, 2026-12-04 12:40 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Signing needs to be abstracted to a button push with something like a yubikey or originally passwords. Their key is generated and used for them. Their public key can by published in company directory”
- **Consequences:** Signing should be a button push; base uses stock GPG with demo/CLI key custody, no production authenticator flow.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L5633.

### D-2026-12-04-L5730 — RULED ADDENDUM AM — Carving is done first pass by AI; the manager changes and signs (David's ruling, 2026-12-04 12:41 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Also carving should be done first pass by AI and give managers the ability to change things.”
- **Consequences:** AI drafts the first carve; the manager changes and signs.
- **Status at e08174c:** specced — AI layer building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L5730.

### D-2026-12-04-L5824 — RULED ADDENDUM AN — LLM translation is load-bearing: scaffold, fill, certify (David's ruling, 2026-12-04 12:42 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “A lot of this process requires llms to do some load bearing work. Translating vague platitudes into instructions a director can fill in with concrete product outcomes needed and translating that to actionable loops”
- **Consequences:** LLM translation is load-bearing: a wrong translation is faithfully executed below. Verbatim source travels alongside; uncertified material cannot travel. Scaffold/fill mechanism superseded by the 12:44 amendment.
- **Status at e08174c:** specced — AI layer building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L5824.

### D-2026-12-04-L5933 — RULED AMENDMENT TO ADDENDUM AN — The LLM creates a draft; each level verifies the draft (David's correction, 2026-12-04 12:44 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “It doesn't fill it in, it creates a draft. Each level is responsible for verifying the draft. We can even do this with different models than suggested the draft.”
- **Consequences:** The LLM creates a complete draft; each level verifies it against the verbatim source, possibly with a different model. Supersedes AN scaffold/fill.
- **Status at e08174c:** specced — AI layer building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L5933.

### D-2026-12-04-L6043 — RULED ADDENDUM AO — The human is enabled to change things: changes teach the model the person (David's ruling, 2026-12-04 12:45 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “And the human is enabled to change things. This is important as a model can learn how each person in the org does tasks.”
- **Consequences:** Humans can change drafts; changes are the fidelity signal and can teach the model how a person works.
- **Status at e08174c:** specced — AI layer building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L6043.

### D-2026-12-04-L6140 — RULED ADDENDUM AP — The missing ground: understanding of the product and codebase (David's ruling, 2026-12-04 12:46 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “What we are leaving out is an understanding of the product and codebase.”
- **Consequences:** Product/codebase understanding is named ground, not assumed context.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L6140.

### D-2026-12-04-L6255 — RULED ADDENDUM AQ — Bootstrapping the understanding: a responsible party, a repo index, CI/CD logs, and roadmap references (David's ruling, 2026-12-04 12:50 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “A responsible party kicks off an index of the repos needed to build a product and ingest ci/cd logs. It needs to understand the current product. Not looking for flaws or anything just understand it so something from a vp of engineering like "complete q3 work on outcomes while fixing customer and self discovered internal problems" can get translated to something more direct for a director. This is where the roadmap shows up. The q3 work is a roadmap reference that requires reading the roadmap to see what is planned.”
- **Consequences:** A responsible party indexes repos and ingests CI/CD logs and roadmap references to understand the current product.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L6255.

### D-2026-12-04-L6380 — RULED ADDENDUM AR — Layer language: everyone gets the chain in their language (David's ruling, 2026-12-04 12:53 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “And that is the magic of a stack where what everyone gets is in their language. Techs get specs. Managers get carvable task, directors get semi strategic direction from roadmap and higher ups, vps get clear understand outcomes, KPIs, and values. Well everyone gets values. But we do that by know what to transform at what layer”
- **Consequences:** Each layer gets the chain in its language; everyone gets values.
- **Status at e08174c:** specced — AI layer building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L6380.

### D-2026-12-04-L6483 — RULED ADDENDUM AS — Values at every step down: additions, suggested paths, chronic failure as diagnosis; weighting considered, not ruled (David's ruling, 2026-12-04 12:56 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “And people can add values at each step down. We might consider weighting them based on who added them. We can also suggest to workers paths that uphold the values where possible and what values aren't upheld. Chronic value failure can be tracked to an unrealalistic value, or some other material deficit.”
- **Consequences:** Values may be added downward, paths suggested, chronic failure diagnosed; weighting was considered, not ruled.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L6483.

### D-2026-12-04-L6611 — RULED AMENDMENT TO ADDENDUM AS — The diagnosis runs on worker feedback (David's ruling, 2026-12-04 12:58 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “The worker feedback helps define if a value is unrealistic or if there is a material deficit or shortage that causes it”
- **Consequences:** Worker feedback distinguishes an unrealistic value from a material deficit.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L6611.

### D-2026-12-04-L6685 — RULED ADDENDUM AT — The purpose: everyone in the stack can make an impact (David's ruling, 2026-12-04 13:00 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “This is all about enablixng everyone in the stack to make an impact regardless of you are setting goals and outcomes or you are giving feedback on plans.”
- **Consequences:** Everyone in the stack can make an impact, setting outcomes or giving feedback.
- **Status at e08174c:** purpose.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L6685.

### D-2026-12-04-L6813 — RULED AMENDMENT TO ADDENDUM AS — A value failure is explained in detail, or returned for detail (David's ruling, 2026-12-04 13:02 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “In a case where a value isn't upheld during the documentation phase they will be prompted to discuss what lead to the failure in detail. If a manager reviews it and the answer is "just cause" they can return it to the dev for more detailed answer”
- **Consequences:** A value failure gets a detailed explanation or is returned for detail.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L6813.

### D-2026-12-04-L6922 — RULED AMENDMENT TO THE AS EXPLANATION AMENDMENT — Guidance, not blame: room for what we didn't mention (David's clarification, 2026-12-04 13:03 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “It's not a blame, in fact we can guide them in what this to examine and evaluate and leave room for things we didn't mention. We want real feedback”
- **Consequences:** Guidance, not blame; room for what was not mentioned; real feedback is the goal.
- **Status at e08174c:** specced / principle.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L6922.

### D-2026-12-04-L7017 — RULED ADDENDUM AU — Values are guardrails now, and bad values do real damage (David's ruling, 2026-12-04 13:04 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Things like values are going from platitudes to guardrails. That has a real effect. A value like "make no mistakes" is a bad one.”
- **Consequences:** Values constrain real work, so bad values do real damage. “Make no mistakes” is the canonical bad value: it produces fewer reported mistakes, not fewer mistakes (memory synthesis, labelled paraphrase).
- **Status at e08174c:** principle.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L7017.

### D-2026-12-04-L7169 — RULED ADDENDUM AV — It runs on collected data, and employees can annotate it (David's ruling, 2026-12-04 13:06 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “It runs on collected data that employees can annotate”
- **Consequences:** Collected data is annotatable by employees.
- **Status at e08174c:** specced — building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L7169.

### D-2026-12-04-L7305 — RULED AMENDMENT TO ADDENDUM AV — Annotation at loop close: the data goes either way (David's ruling, 2026-12-04 13:08 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “For instance when a loop ends the work done and elementary is reported. The employee can annotate it with marking something a blocker or why something isn't feasabile without additional work. But the data goes either way. This is an Incentive to annotate”
- **Consequences:** Annotation at loop close; the data goes either way, which is the incentive to annotate.
- **Status at e08174c:** specced — building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L7305.

### D-2026-12-04-L7412 — RULED ADDENDUM AW — No ranking, no grading: the system measures work, not people (David's ruling, 2026-12-04 13:10 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “I'm avoiding anything at this point that ranks or grades employees”
- **Consequences:** No ranking or grading of employees anywhere in the engine at base.
- **Status at e08174c:** built by absence / principle.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L7412.

### D-2026-12-04-L7541 — RULED AMENDMENT TO ADDENDUM AW — The affirmative side: support, suggest, develop — never rank (David's ruling, 2026-12-04 13:13 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “We can suggest ttps to improve efficiency especially when moving into new areas and technology. We can show their support level as in how much ai they have access to. We can show how to make people better at their job. But we don't rank them.”
- **Consequences:** Support, suggest, develop — never rank.
- **Status at e08174c:** principle.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L7541.

### D-2026-12-04-L7680 — RECORDED EXAMPLE FOR THE AMENDMENT TO ADDENDUM AW — A laptop case (employer omitted): a support-level deficit read as a slow person (David's account, 2026-12-04 13:15 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision:** recorded example, not a ruling (verbatim account in source; employer/anecdote details omitted here).
- **Consequences:** A support-level deficit can be misread as a slow person; measure support and work, not the person. (Anecdote details stay in the source.)
- **Status at e08174c:** recorded example.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L7680.

### D-2026-12-04-L7771 — RULED AMENDMENT TO THE AMENDMENT TO ADDENDUM AW — Telemetry makes adoption inferable; no implemented Y/N for the manager (David's clarification, 2026-12-04 13:18 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Unfortunately by default we track if they followed the suggestions or not in the telemetry. How something was done and its outcome are tracked. If you looked at how they did things before the suggestion then after you could tell if the suggestion was adopted. But we can't hide that, collecting this data is vital. What we can do is not put a implemented y/n next to a suggestion for their manager”
- **Consequences:** Telemetry may make adoption inferable; do not add an implemented Y/N for the manager.
- **Status at e08174c:** principle.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L7771.

### D-2026-12-04-L7881 — RULED ADDENDUM AX — The overriding goal: optimize every load-bearing part, in harmony (David's statement, 2026-12-04 13:21 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Our overriding goal is to make a company or org more efficient by optimizing every load bearing part from communications to expectations, employees, resources, support. We strive to harmonize the delivery of the most capable product a customer can get with both humans and ai working hand in hand, aligned, and mutually supportive”
- **Consequences:** Optimize every load-bearing part in harmony, humans and AI aligned and mutually supportive.
- **Status at e08174c:** purpose.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L7881.

### D-2026-12-04-L8019 — RULED ADDENDUM AY — Augmentation from day one: built to make him better, not replace him (David's account, 2026-12-04 13:25 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim, excerpt):** “I built it to make me better not to replace me.”
- **Consequences:** Augmentation from day one.
- **Status at e08174c:** purpose.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L8019.

### D-2026-12-04-L8138 — RULED AMENDMENT TO ADDENDUM AY — Not replacing him: enabling him to do more (David's clarification, 2026-12-04 13:27 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “But you aren't replacing me you are enabling me to do more”
- **Consequences:** Not replacing the human: enabling them to do more.
- **Status at e08174c:** purpose.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L8138.

### D-2026-12-04-L8186 — RULED ADDENDUM AZ — Chain of ownership: a truckle lives in the chain of the function that owns the work (David's ruling, 2026-12-04 15:00 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “The truckle would be in the hr chain not the employee chain”
- **Consequences:** A truckle lives in the chain of the function that owns the work.
- **Status at e08174c:** specced — building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L8186.

### D-2026-12-04-L8313 — RULED AMENDMENT TO ADDENDUM AZ — Two cases: an HR investigation is never exposed to its subject, and M&A help enters by foreign-truckle exposure, visible to the helper's chain (David's correction, 2026-12-04 15:04 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “A hr investigation doesn't grant truckle access as a foreign truckle to the employee. Nothing is reported up the employee chain. In what situation would someone be working on a M&A their management chain doesn't know about — in the orgs I've worked they roll up to the coo then to ceo. Everyone in chain is involved. In this case if they get someone to do due diligence they can expose the truckle as a foreign truckle. The M&A team and the person doing due diligence know the details. The due diligence employee's chain sees they did work for M&A team. Standard practice now, they can't just hijack an employee and hide it from boss.”
- **Consequences:** An HR investigation is never exposed to its subject; M&A help enters by foreign-truckle exposure visible to the helper chain.
- **Status at e08174c:** specced — building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L8313.

### D-2026-12-04-L8433 — RULED ADDENDUM BA — Masked fork and merge-back: customer confidentiality is a truckle scoping issue (David's ruling, 2026-12-04 15:10 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Customer confidentiality is also a truckle scoping issue. A service request in an org has t&e assigned to it, the workers know who they are helping and so does their boss. The director and VP level also know in case escalation is needed or additional resources. This truckle wouldn't go to a dev. In this case is services find a bug or need code as a fix they can...fork the truckle masking the history and just expose the request and send to correct management. When work is done the forked truckle gets merged back in. The dev and as logs survive into original truckle with out sharing the prior details.”
- **Consequences:** Masked fork exposes only the request; merge-back preserves the fork work without sharing prior customer history.
- **Status at e08174c:** specced — building 2026-12-10.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L8433.

### D-2026-12-04-L8580 — RULED ADDENDUM BB — Breach and incident response: scoped to the IR chain, with a standing briefing duty to the CEO (David's ruling, 2026-12-04 15:10 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Breach and IR are in same truckle scope. It is handled by IR and their management chain all the way to ceo has to be notified and briefed regularly”
- **Consequences:** Incident object scopes to IR chain to CEO with briefing duty; truckle-level BB integration is partial.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L8580.

### D-2026-12-04-L8710 — RULED ADDENDUM BC — The CEO's down-truckle assigns lanes to direct reports explicitly (David's ruling, 2026-12-04 15:12 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “So when the ceo sends down the truckle maybe we should be more clear about assigning tasks and lanes to their direct reports”
- **Consequences:** CEO down-truckle assigns lanes to direct reports explicitly; direct-report gate built, lane object not.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L8710.

### D-2026-12-04-L8831 — RULED AMENDMENT TO ADDENDUM E — Upward visibility is lineal, not lateral: feedback goes up the management chain, not across a level (David's ruling, 2026-12-04 15:15 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “For instance the ceo sends a truckle, the vp of engingeering builds on it and sends theirs and so on. Feed back goes up the madmen chain, it's not available to all people at same level as people in management chain. The coo doesn't see the vp of engineering up-truckle”
- **Consequences:** Upward visibility is total along the chain, not lateral; chains meet at a common ancestor.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L8831.

### D-2026-12-04-L8971 — RULED AMENDMENT TO ADDENDUM O — Goals beyond the yearly window are tentative; firming is a signed act (David's ruling on practitioner evidence, 2026-12-04 16:01 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision:** RULED AMENDMENT TO ADDENDUM O — Goals beyond the yearly window are tentative; firming is a signed act (David's ruling on practitioner evidence, 2026-12-04 16:01 ET) (no David verbatim extracted; see source).
- **Consequences:** Goals beyond the yearly window are tentative; firming is a signed act. No David verbatim in the source section; it records a ruling on practitioner evidence relayed by David.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L8971.

### D-2026-12-04-L9169 — RULED ADDENDUM BD — Notification transport exists: the push is a wrapper around the signed message (David's ruling, 2026-12-04 16:07 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Let's add the push as a shape. With the wrapper. And pushing at you know. Push at the message but push it with a wrapper.”
- **Consequences:** Push is a wrapper around the signed message; incident PushWrappers exist, external delivery does not.
- **Status at e08174c:** partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L9169.

### D-2026-12-04-L9300 — RULED AMENDMENT TO ADDENDUM BD — The severity classes are the standard five: informational, low, medium, high, critical (David's ruling, 2026-12-04 16:10 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Let's go ahead and define them as a standard informational low medium, high critical.”
- **Consequences:** Severity classes: informational, low, medium, high, critical.
- **Status at e08174c:** built in incident object.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L9300.

### D-2026-12-04-L9366 — RULED ADDENDUM BE — Matrix standing: the dotted line is a recorded relationship; its authority is the capacity-allocation act (David's ruling, 2026-12-04 16:16 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Let's make it align with the principle of the org chart with the solid and dotted line.”
- **Consequences:** Solid line is full authority; dotted line authority is a signed capacity-allocation act. No matrix record at base.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L9366.

### D-2026-12-04-L9539 — RULED ADDENDUM BF — Visibility defaults are posture, not principle: the signed org profile, the shipped examples, and the kit over the demo (David's ruling, 2026-12-04 16:20 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “That's the right shape, like we want to have a demo kind of workflow that we can show people but in reality what we're doing is providing tools that are connected together that allow them to build the flow they want.”
- **Consequences:** Visibility defaults are org posture in a signed profile with shipped examples; kit over demo. Loop length is posture at base; signed org profile is not.
- **Status at e08174c:** principle / partially built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L9539.

### D-2026-12-04-L9740 — RULED ADDENDUM BG — The utilisation line for services: aggregate capacity only; per-person utilisation is forbidden (David's ruling, 2026-12-04 16:27 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Yeah, the surveillance part you mentioned last is the was the thing that made it click. Yeah, you're right. We don't want like utilization numbers like David's 82% utilized.”
- **Consequences:** Aggregate capacity only; per-person utilisation is forbidden.
- **Status at e08174c:** principle / built by absence.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L9740.

### D-2026-12-04-L10053 — RULED ADDENDUM BH — Tenancy is hosted shared: the org's SSO, and no stored credentials (David's ruling, 2026-12-04 16:36 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “We can host it and use their SSO provider and not store credentials.”
- **Consequences:** Hosted shared tenancy, org SSO, no stored credentials.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L10053.

### D-2026-12-04-L10140 — RULED ADDENDUM BI — Agent positions ship in v1 (David's ruling, 2026-12-04 16:37 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “No, that's definitely a V1 need.”
- **Consequences:** Agent positions ship in v1, with coordinator and delegation note required.
- **Status at e08174c:** built.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L10140.

### D-2026-12-04-L10213 — RULED ADDENDUM BJ — Authenticator fleet strictness is the org's posture; the demo shows the range (David's ruling, 2026-12-04 16:38 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Strictness up to each org's posture with the demo using a mixture of YubiKey and password.”
- **Consequences:** Authenticator strictness is org posture; demo should show the range.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L10213.

### D-2026-12-04-L10298 — RULED ADDENDUM BK — MCP hosting is the org's choice; the recommended path is org-run, and the site endpoint is the fallback (David's ruling, 2026-12-04 16:40 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “I was thinking that it's up to the org but they have the recommended path is they host the MCP and we have like a Docker image that does it and that if for some reason internally or something happens the agents can reach out to a API endpoint on our site.”
- **Consequences:** Org-run MCP recommended; site API endpoint is fallback. No MCP transport at base.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L10298.

### D-2026-12-04-L10401 — RULED ADDENDUM BL — Starter templates ship: offered after the root, never populated into it (David's ruling, 2026-12-04 16:41 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “Starter. We want to reduce friction as much as possible and there's nothing more friction than a blank screen.”
- **Consequences:** Starter templates offered after the root exists, never populated into it.
- **Status at e08174c:** specced.
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L10401.

### D-2026-12-04-L10468 — RULED AMENDMENT TO ADDENDUM I — The first build is standalone; integrated mode is deferred, not rejected (David's ruling, 2026-12-04 16:43 ET)

- **Date / decider:** 2026-12-04 (time in heading where given) / David, unless heading says recorded example or future direction.
- **Context:** Ruled in the 2026-12-04 site-spec sequence; full mechanism, fixtures and qualifications are in the source section, which governs over this log entry.
- **Decision (verbatim):** “We're going to do standalone for the first build.”
- **Consequences:** First build standalone; integrated mode deferred, not rejected.
- **Status at e08174c:** built (sequence).
- **Source:** `cheddar-site-spec-draft-2026-12-04.md` L10468.

## 2026-12-04 build decisions

### D-2026-12-04-1055 — The 3-day loop
- **Decider:** David, verbatim: “We shrink two week sprints to something like 3 day loops of human and ai dev. Less ceremony and more measurable progress.”
- **Context:** Cheddar-vs-Agile note named loss of cadence as a cost. The note itself stays PROPOSED analysis.
- **Consequences:** Loop boundary is a mailbox event, not a meeting; measurements land at loop close.
- **Status:** built as org posture (default 3). **Source:** `cheddar-vs-agile-scrum-note-2026-12-04.md`, ruled addendum.

### D-2026-12-04-1757 — No bespoke crypto, stock GPG only
- **Decider:** David. Signing module records: “No building your own crypto tool, use gpg”.
- **Context:** MVP signing had re-imported a pure-Python Ed25519 path.
- **Consequences:** `src/cheddar/signing.py` shells to stock `gpg`; Ed25519 file retained as superseded record, not imported under `src/`.
- **Status:** built. **Source:** `src/cheddar/signing.py`; beachhead walkthrough 2026-12-05.

### D-2026-12-04-DB — SQLite first
- **Decider:** David (paraphrase in memory): SQLite to start; Postgres when it is working well and a box is built for it.
- **Consequences:** Typed schema with no SQLite-only types; migration-shaped store.
- **Status:** SQLite built; Postgres not. **Source:** memory 2026-12-04; MVP walkthrough.

### D-2026-12-04-1801 — Web UI and deep chart
- **Decider:** David (paraphrase): multi-user web UI for mailbox/truckles/signing/responding, and a 4–5-deep chart test.
- **Consequences:** Server-rendered stdlib UI, light+dark from first build, `tests/test_deep_chart.py`.
- **Status:** built (demo seat switcher, not production auth). **Source:** beachhead walkthrough.

### D-ENG-01 — Coordinator/engineering choices at base (not David rulings)
- Sum-over-children KPI rollup because `KPI` has no declared `rollup` field — explicitly not a spec ruling (`src/cheddar/kpi.py`).
- Derived founding state, no `Org.state`; blocker condition/unblocker in structured Return body; decline as a ReturnAct kind (Dec-10) rather than a new state.
- New record types instead of fields on existing records, because adding a field changes content hashes and breaks old databases (verified 2026-12-10, `docs/chain-slice-2026-12-10.md`).
- `records.seq` causal sequence as store metadata outside payloads; updates keep first sequence (#19).
- Multi-seat harness lives in this repo, not the TableX rig; deterministic scripted seats first, instrument failure = INCONCLUSIVE (`harness/README.md`).
- **Status:** built; each is reversible by a David ruling.

## 2026-12-10 rulings

Source unless noted: memory 2026-12-10 Cheddar entries and
`docs/chain-slice-2026-12-10.md`. `[sic]` preserved.

| ID | Ruling (verbatim where recorded) | Consequences / status at base |
|---|---|---|
| D-1210-CHAIN 17:50 | “The vp should have to approve the distribution to the director if the director is under the vp in the org chart” / “Oh chain of command/org chart distribution is essential” | Downward direct-report gate; signed acceptance before carving. Built. **Tension:** spec §6.4 “direction never gates” yields for downward distribution only; upward/beside unchanged at base. |
| D-1210-DEV 17:52 | “Add verbose logging in dev, we will revisit it like the impersonate switcher page for production” | Verbose + seat switcher are dev conveniences, off/revisited for production. Built dev-only. |
| D-1210-CLOSE 17:56 | “the ceo should bee the ultimate closing authotity on a truckle he started” [sic] | Returns never self-close; root originator signed ClosureAct, refused over holes. Built. |
| D-1210-CADENCE 17:58 | “the orginator can close it. for things like mission and vision and kpis he can do that at his own cadence, motnhly, quaterly, yearly, and the truckle will be open collecting kpis for that duration” [sic] | Kind/cadence truckles collect KPI-tree measurements; root cadence truckle must name a KPI. Built partially (typed KPI/vision lifecycle NEXT). |
| D-1210-LOOPLEN 18:01 | “we should recommend 3 days but in reality the decsions are definable by each org” [sic] | Loop length is posture, default 3. Built. |
| D-1210-OVERRIDE 18:03 | “we have a plan for loop tuckles. a worker can describe and detail why they are overuiiing the loop and the manager gets it. or the loop closes automaticly and returns teementry the loop wasnt completed, here is logged work so far.” [sic] | Signed override request or system auto-close. Built; sweep is explicit, no scheduler claimed. **Tension:** AC holder-signed closure vs auto-close — `auto_close` is a distinct system kind, never signed as the worker. |
| D-1210-CUSTODY 18:05 | “at the end of a loop the manager is getting the truckle back. if there is a blocker or extension request then can deal with it, send back to worker. but everything is visibile and inspectable to the person and their chain of command” [sic] | Custody to manager, send-back opens next loop; `visible_to` person+chain. Built. |
| D-1210-SOW | Paraphrase in chain-slice doc: a truckle is a self-contained SOW, business terms at top becoming actionable/concrete downward, in 3-day loops, telemetry up the chain. | Forwarding core + acceptance criteria + lineage built; budget/resources/tests fields were NEXT. |
| D-1210-FOREIGN | No new rule stated; Dec-4 AE/BA/AZ reaffirmed as reference. Chain-slice paraphrase: actual telemetry to current owner in original chain, helper effort up their own chain. | Building 2026-12-10. “Current owner” = owning-chain manager, not holder/helper (engineering reading). |
| D-1210-HARNESS 18:27 | “use the harness to do multi seat run throughs for cheddar” | `harness/multi_seat.py`; bugs #19–#21 fixed, #22 partly open. |
| D-1210-TABLEX 19:06 | “Although technically cheddar is standalone once we get the workflow done we can intergrate it into tablex so discovered workflows and such can be taken advantage of” [sic] | Standalone first stands; integration after workflow is done. Direction, not built. |
| D-1210-FABRIC 19:07 | “Questions asked and decisions made are a real fabric we can sew in” | Questions/decisions as fabric; exact TableX feed shape not ruled in the quote. Direction. |
| D-1210-DOCS 19:09 | “We will need to write a purpose document for the framework like agile did.” | This log, workflow doc, draft PURPOSE. |
| D-1210-AI 19:11 | “And remember part of cheddar is using ai to make the translations beteeen action and business language and also genrrating system prompts and work prompts scoped to the user level and the knowledge needed at each org level” [sic] | AI translation business↔action and level/knowledge-scoped system+work prompts are core (F/G/AN/AO). Human certifies; forwarding core never paraphrased. AI layer building 2026-12-10. |
| D-1210-THREAT 19:12–19:13 | “Also like kpis we should have a running threat model for the org and the a product they build.” [sic] Refinement (paraphrase): updates in real time like KPIs, event-driven from signed acts; cadence review is re-certification, not the update mechanism. | Org+product living threat model, derived current view, history preserved, truckle citations, restricted detail. Building 2026-12-10. |

No “slicing” term was adopted 2026-12-10: David corrected that
he was referencing the Dec-4 carving takeaway.

## Open rulings named at base

From `docs/harness-bugs-19-22-2026-12-10.md` #22: KPI
create/measure authority and signed measurements; retiring the
legacy unsigned Python/CLI blocker path; production sweep
trigger and null_report UI; lateral visibility/read views beyond
the mailbox. Older: KPI rollup field, escalation past the
solid-line manager, aggregate grain, values weighting
(considered, not ruled).

## 2026-12-10 build-out (integrated that night)

Six lanes merged (engine, AI layer, threat model, org shapes,
fuzzer, docs) plus integration/fix lane. Coordinator/engineering
decisions below are NOT David rulings unless marked.

- **Engine:** AE signed exposure + dual telemetry (effort record has
  no content field; anti-hijack work record atomic with grant), BA
  masked fork/merge-back (exact-substring leak check only), AZ scope/
  transfer + HR subject denial, R/S coverage+slots, typed loops
  (creation 3d/testing 2d/education 1d, org posture wins), null
  report, AV annotation, AB ledger (cents/minutes, names no person),
  A1 typed KPI + signed measurements, B vision lifecycle, SOW terms.
  KPI measurement authority default owner-only, posture
  `owner|owner_chain|subtree`. Sweep CLI+timer units, not installed.
- **AI layer:** translation proposals are drafts until the accountable
  human signs; template fallback labelled; forwarding core verbatim;
  prompt compiler (org/position/work) scoped by `visible_to`, derived
  and freshness-checked, `extra_sections` hook. Leakage fuzz 0 leaks.
- **Threat model:** fact now, judgement signed. Org+product models,
  derived view (no snapshot), labelled judgements, restricted detail
  by posture (default owner_chain), cadence = re-certification.
  Integration wired real-time hooks: closure + KPI threshold fully
  automatic; incident/blocker/participant/AE-foreign land a
  model-level fact with no guessed subject or proposal. Prompt
  context via `integration.threat_sections`. No threat UI yet.
- **Search secured:** `discovery.search_records` is allowlist-scoped;
  threat/translation/prompt/key/signature records are never
  searchable, dispatch-linked hits require `visible_to`, no seat =
  public identity records only.
- **Identity/atomicity (fuzz FUZZ-01..18):** store refuses duplicate
  immutable ids and identity changes on mutable records; service
  operations are single `BEGIN IMMEDIATE` transactions (refusals
  store nothing, check-then-sign-then-put serializes); chart/KPI
  write-path validation, tolerant reads; resolved/closed terminal;
  extension needs a pending request; blocker lifecycle record;
  finite measurements; real timestamps only.
- **FUZZ-06 hash rot:** `content_hash` is unchanged (snapshot hash;
  live DBs/signatures stand). New signatures/lineage over mutable
  records cite `identity_hash` (type + immutable fields). Legacy
  Dispatch citations verify exactly against the 3 state snapshots
  (`legacy_hash_candidates`). No DB rewrite, no migration needed;
  David may still rule a future record-shape change (state as acts).
- **Org shapes:** unkeyed positions cannot dispatch; raw cross-org
  dispatch refused (signed AE exposure/fork/transfer only);
  auto-close telemetry reaches manager + ancestors. Custody
  escalation past an absent manager and zero-working-window loop
  remedy remain UNRULED (options in integration doc).
- Schema v9 (one index), new record types only; no field added to
  any existing record.

## Gap pass

- Spec §§1–10 base draft is PROPOSED except where addenda rule;
  this log does not promote it. D1–D8 status is not re-derived here.
- Status labels are a code reading at base, not a test run of
  every addendum fixture.
- Dec-10 SOW wording is a chain-slice paraphrase; no verbatim
  was in the sources read.
- Threat-model event list and AI-lane shape come from the
  coordinator brief that night, not David verbatim beyond quotes above.

## 2026-12-21 rulings

Source: David, 2026-12-21, in the CONTINUO conversation (side
chat "Generate an original hyperconstruct"). Full doctrine text:
`docs/continuo-doctrine.md`.

### D-2026-12-21-DOCTRINE — Cheddar is a doctrine and an app; the doctrine is free, the tool is sold
- **Decider:** David, verbatim: “Cheddar is both an app and a doctrine. We intend to spread the doctrine for free while selling a tool that implements it.” Clarified same day: “What I mean is the doctrine informs the app.”
- **Consequences:** The document framework states the doctrine→app relationship explicitly (`docs/continuo-doctrine.md` §1): doctrine is the public teaching, spread free; the sold product is the tool — the enforcement doctrine alone cannot perform (signatures, lineage, cadence, undroppable blockers, derived telemetry, originator-gated closure). Doctrine may run ahead of the app only labelled designed/not-built; the app never trims the doctrine to what it happens to do today.
- **Status:** doctrine ruled; stated in the framework 2026-12-21. No pricing is recorded (unchanged standing posture).

### D-2026-12-21-CONTINUO — CONTINUO's two missing mechanisms are incorporated as doctrine
- **Decider:** David: “we should incorporate what's missing into the cheddar document framework” and “Also make sure the framework covers the current shape of the app.”
- **Context:** CONTINUO (Hyperconstruct 087, generated 2026-12-21 independently of Cheddar) was mapped against the framework. Already present: intent kernel (verbatim hashed vision, principles cited verbatim in every truckle), invariants, local realization by carving, cadenza (recorded judgment, override-with-justification, blockers-as-returns), dissonance register (upward telemetry, auto-close returns), gauging at the top (originator-only closure). Genuinely missing: the two mechanisms below. CONTINUO's revision rule was checked and found already covered (Addendum M explicitness gradient, INV-063, append-only new-version discipline) — no new mechanism added; cross-reference at `docs/continuo-doctrine.md` §5.
- **Consequences:** (1) **Two-Realizations Rule** — a teaching-bearing dispatch/carve carries two contrasting worked realizations of the same intent, never one canonical example; exemptions are named (template-cited, incident-lane with the second realization owed as a hole, named unknown), never silent. (2) **Variance Diagnostic** — across comparable loop returns under one truckle: method variance + outcome convergence = transmitting; identical methods + failing outcomes = template-copying, fix at the carve; outcome variance = ambiguous intent, fix at the originator. The diagnostic gauges truckles and documents, **never persons** — no per-person score, ranking, or ordering; Addendum AW/BG compliance is stated in the doctrine text itself.
- **Status:** doctrine ruled 2026-12-21; **app implementation NOT BUILT** for both mechanisms (code reading, 2026-12-21). Build follow-ups with planted-fixture acceptance criteria: NEXT_STEPS §3.5. David ruled the doctrine incorporation; he did not rule building the app features.

### D-2026-12-21-TEST-HOME — The classification-completeness test lives in cheddar-methodology, where its data lives
- **Decider:** David, 2026-12-21: "Move it to cheddar-methodology, where its data lives" — ruling on the one open seam left by the methodology/app repo split (D-2026-12-21-SPLIT, recorded in cheddar_framework).
- **Context:** `tests/test_classification_completeness.py` (the Addendum BF completeness check, 9 tests) exercises no app behaviour: it parses this repo's `docs/principle-vs-posture-classification.md` — a doctrine record — and enforces that every in-scope entry is classified, with planted fixtures proving the check fires. In cheddar-app after the split it could not reach its subject file at all, so the app suite stood at 419 passed / 9 failed, all 9 this test: a standing false failure signal. Under INV-062 a test that cannot exercise its data is not evidence. The alternatives were considered and rejected on the framework's own rules: vendoring the table into the app copies doctrine into the private repo where it can drift from the public original (one-home violation); fetching it pinned makes the app suite depend on network/repo availability, so a fetch failure and a real classification defect become hard to tell apart.
- **Consequences:** The test moved to cheddar-methodology (`tests/test_classification_completeness.py`, byte-identical; stdlib only, no app test infrastructure came with it), where it passes 9/9 against the real table, planted fixtures included. A minimal CI workflow (`.github/workflows/ci.yml`) runs it on push/PR — the methodology's first mechanical checker, closing the first instalment of the docs-validation follow-up in NEXT_STEPS ("Split follow-ups (2026-12-21)"); the general docs checker remains open. cheddar-app's suite is 419/419 in its own repo. Both repos' SPLIT.md files record the seam closed; the site/PDF build-time doc reads remain open follow-ups, untouched by this ruling.
- **Status:** ruled and executed 2026-12-21.

### D-2026-12-21-TEST-SCOPE — The classification test's census lives in-repo; ADR-002's hash gets its in-repo check
- **Decider:** Coverage-repair lane under David's 2026-12-21 ruling "Do everything" (the Spark dual coverage's unverified-new items were in scope to verify and repair).
- **Context:** Two read-level findings from the Spark dual coverage (Claude + Codex, 2026-12-21), both re-verified before repair. (1) The classification-completeness test hardcoded its expected entries (five §1.3 entries, D1–D8) from a spec that lives OUTSIDE this repo — the site spec draft in ~/workspace/cheddar-revisit — so a spec change would drift the test's expectations with nothing failing: the test could not see its own data source change. (2) ADR-002's certified-terms dual-home hash — the mechanism by which the dictionary's two homes cite each other — was checked by nothing at all.
- **Choice on (1): in-repo scope data.** The census is small (13 entries), so the test now reads its expected entries from `tests/classification_scope.json`, this repo's recorded copy of the census, with the external source named in the file, the date it was re-verified against the draft (2026-12-21: five §1.3 bullets, D1–D8 — matched), and the update rule: a spec census change updates the scope file in the same change. The ruled-addenda expectations (D1→BH, D2→BI, D4→BJ, D6→BL, D7→BK) stay in the test: they are this repo's own ruling record, and the test already verifies the published table cites them. Negative control: planting a phantom D9 in the scope file makes the completeness test fail (4 failures); removing it returns 13/13 green. The alternative — naming the external source and drift risk in the docstring only — was rejected: it documents the hole instead of closing it, and the data is small enough to carry.
- **Disposition on (2): the in-repo half is now checked; the cross-repo half is a named gap.** New `tests/test_certified_terms_hash.py` (4 tests, same unittest style, picked up by the existing CI discover run): both in-repo homes of the dictionary (lessons/certified-terms-2026-12-02.md and .yaml) exist, both cite a source-draft sha256, and the cited hashes AGREE — one home re-issued without the other now fails loudly, which is ADR-002's "a changed hash is a visible event" made mechanical. **Named gap:** the cross-repo half — that the hash the Ontos repo cites for this dictionary matches these files' actual bytes, and vice versa — cannot be checked from inside this repo and remains unchecked by anything; it needs a checker with both repos in reach (e.g. in the recurring estate audit), and is recorded here rather than papered over.
- **Status:** executed 2026-12-21. Suite: 13 passed (9 classification + 4 certified-terms), planted-fixture and scope negative controls firing.
