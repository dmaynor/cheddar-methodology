# Process flow graphs

Mermaid in Markdown: renders on GitHub, stays diffable and
AI-readable — the repo's existing convention
([workflow-and-logic.md](workflow-and-logic.md) already carries
state diagrams). Every graph carries its honest status. A diagram
never implies unbuilt machinery exists; detail lives in the
caption, labels stay short.

## 1. The whole alignment loop

```mermaid
flowchart TD
    V["Vision, values, KPIs"] --> C["Cascade down the chart"]
    C --> T["Truckles carved"]
    T --> L["Short loops run"]
    L --> E["Work, blockers, questions"]
    E --> M["Telemetry and measurements up"]
    M --> O["Optimize against proof"]
    O --> V
```

What to notice: one record, both directions. Direction descends
as signed intent; evidence ascends undroppably; optimization
changes the next cascade, not the history. Status: engine built;
no real organisation has run the loop.

## 2. Vision lifecycle and cascade obligation

```mermaid
flowchart TD
    D["Draft"] --> R["In review"]
    R --> A["Comments addressed"]
    A --> S["Signed"]
    S --> P["Published"]
    P --> G["Direct reports: group vision"]
    G --> K["Tasks created, KPIs distributed"]
    K --> G
    K -.-> X["Undistributed KPI: named defect"]
```

Comments are signed against the exact hash reviewed. Publication
creates a standing obligation in each direct report's mailbox,
recursively. Status: vision lifecycle acts built 2026-12-10;
full cascade-obligation enforcement is partial — see
[current-state.md](current-state.md).

## 3. Truckle anatomy and lifecycle

```mermaid
flowchart TD
    F["Forwarding core: verbatim"] --> TR["Truckle"]
    AL["Accept-local terms"] --> TR
    CV["Carvable scope"] --> TR
    TR --> DI["Dispatch to direct report"]
    DI --> AC["Signed acceptance"]
    AC --> CA["Carve with coverage"]
    CA --> SL["Slots: returned / blocked / outstanding"]
    SL --> RE["Returns cite pieces"]
    RE --> CL["Originator closes, no holes"]
```

The forwarding core is never paraphrased; accept-local is offered
and accepted or declined beside it, never inside it; carved plus
retained must equal the whole. Status: built, including coverage
and slots. Dispatch state itself is only active / resolved /
stinky — acceptance, holes, and custody are acts and derivations.

## 4. Loop cadence

```mermaid
flowchart TD
    OP["Loop opens"] --> CH["Cascade check"]
    CH --> W["Work: creation 3d, testing 2d"]
    W --> Q{"Extension needed?"}
    Q -- "signed request" --> MG["Manager decides"]
    MG -- "granted" --> W
    MG -- "declined" --> CU["Custody to manager"]
    Q -- "no" --> TE["Telemetry or null report"]
    TE --> CU
    CU --> SB["Manager sends back"]
    SB --> OP
```

Three days is the recommendation; each org defines its own, and
org posture wins over typed defaults (creation 3, testing 2,
education 1). No silent closes: an expired loop auto-closes as
system, labelled incomplete, never signed as the worker.
Outstanding telemetry is a breach, not a blank. Status: built;
sweep is explicit, timer units not installed; zero-working-window
remedy unruled.

## 5. Blocker lifecycle

```mermaid
flowchart TD
    B["Blocker raised"] --> N["Condition + named unblocker"]
    N --> CA["Carried, dispatch stinky"]
    CA --> L["Linked to work that clears it"]
    L --> CL["Cleared citing evidence"]
    CA --> MO["Or ruled moot, signed"]
```

A complaint without an unblock condition is refused. Never cleared
by silence, age, or a later unrelated return. Status: blocker,
stinky state, named-unblocker resolution and lifecycle record
built; resolution act signing and moot ruling are gaps named in
[current-state.md](current-state.md).

## 6. Human/AI pair and bidirectional dispatch

```mermaid
flowchart LR
    H["Human seat: mailbox"] <--> R["Same signed record"]
    A["Agent seat: MCP, designed"] <--> R
    R --> AC["Accept"]
    R --> QU["Return with questions"]
    R --> DE["Decline with reason"]
    AC --> G["Human gate signs"]
```

Human to human, human to agent, agent to agent: same semantics,
same record. The agent attests; the human gate is never satisfied
by an agent. Status: positions, mailbox, accept / questions /
decline returns built; MCP transport and the explicit pairing
record are designed, not built. Decline's downstream effect is
unruled.

## 7. Prompt compilation

```mermaid
flowchart TD
    S["One signed source"] --> O["Org system prompt"]
    S --> W["Level-scoped work prompt"]
    O --> P["Pair shares state"]
    W --> P
    P --> PR["Problem report"]
    PR --> DG{"Compilation or source defect?"}
    DG --> FX["Corrected and re-signed"]
    FX --> S
```

One source, two renderings; visibility binds compilation — a
prompt may contain only what that seat may see, canary-tested.
Status: deterministic freshness-checked compiler and translation
drafts built; the full problem-report correction loop is designed.

## 8. Cross-org and foreign truckles

```mermaid
flowchart TD
    O["Owning chain"] --> EX["Exposure"]
    O --> MF["Masked fork"]
    O --> TN["Transfer"]
    EX --> H["Helper works"]
    MF --> H
    TN --> H
    H --> T1["Actuals up original chain"]
    H --> T2["Effort up helper chain"]
    T1 --> CO["Correlated at common ancestor"]
    T2 --> CO
```

Raw cross-org dispatch is refused; these signed acts are the only
paths. Masked forks expose the request, not the history; the
effort record has no content field, so nobody hijacks an employee
and hides it from their boss. Status: **built 2026-12-10**
(exposure, dual telemetry, masked fork and merge-back, scope and
transfer, HR-subject denial) — earlier that day it was reported
not built; the night build-out changed that. Exposure expiry is
still open, and the masked-fork leak check is exact-substring only.

## 9. Discovery, execution, optimization

```mermaid
flowchart TD
    D["Discover how work flows"] --> CE["Certify the finding"]
    CE --> TR["Run as signed truckles"]
    TR --> TE["Loop telemetry"]
    TE --> IN["Insight against proof"]
    IN --> IM["Improve the workflow"]
    IM --> D
    TB["TableX integration: later"] -.-> D
    TE -.-> TB
```

Cheddar is standalone first; the dashed TableX edges are designed
direction, not built machinery. Derived-workflow enrichment is a
new signed artifact citing its source, and no run outcome is scored
automatically into a KPI — a certifier signs the reading. Status:
Cheddar execution built; integration designed.

## 10. Outcome, feature, loop gradient

```mermaid
flowchart TD
    O["Outcomes at the top"] --> F["Mid stack converts to features"]
    F --> L["Explicit loops near the dev"]
    L --> E["Evidence and KPI movement"]
    E --> Q{"Outcome moved?"}
    Q -- "yes" --> O
    Q -- "feature-outcome miss" --> F
```

Completion is not achievement. A miss triggers re-conversion under
the unchanged outcome; features are replaceable, outcomes stable
at their level. Status: ruled design (2026-12-04); outcome/feature
typing, conversion records, and the miss state are not yet built
as records — truckles, KPIs, and loops underneath them are.
