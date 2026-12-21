# Chain slice — spec vs code, 2026-12-10

David's live demo walk (17:45–18:09 ET) found the distance between
the 2026-12-04 spec and the engine. Rulings that day: chain of
command/org-chart distribution is essential (VP must approve
distribution to a director under the VP); the originator is the
ultimate closing authority; mission/vision/KPI truckles stay open
collecting KPIs at the originator's cadence (monthly/quarterly/
yearly); a truckle is a self-contained SOW, business terms at the
top becoming actionable/concrete downward, in 3-day loops
(recommended; org-definable), loop close sends telemetry up the
chain; a worker may override with detail to the manager, or the
loop closes automatically returning "not completed, here is logged
work so far"; at loop end the manager gets the truckle back, deals
with blocker/extension, sends it back; everything visible and
inspectable to the person and their chain. Foreign truckles: actual
telemetry to the current owner in the original chain, helper effort
detailed up their own chain (AE).

## Gap table (specced Dec 4 → code before this slice)

| Spec | Before | This slice |
|---|---|---|
| R forwarding core / accept-local / carving+coverage | none | forwarding core verbatim on children; carve link ID+hash. Accept-local, coverage accounting, uncarved state: NEXT |
| §6.4 signed accept/questions/decline | accept unpersisted/unsigned; questions+decline resolved dispatch | signed persisted AcceptanceAct; ReturnAct kinds; questions = hole, never close |
| Chain distribution | any-to-any, no parent | downward direct-report gate all creation paths; child needs intermediate signed approval |
| S holes RETURNED/BLOCKED/OUTSTANDING | none | question holes + auto-close incomplete. Slot derivation: NEXT |
| AC loops 3d creation/2d testing/1d education, null report, breach | none | org policy default 3d, periods, override/extension, sweep auto-close, custody to manager, send-back. Typed loop lengths + scheduler: NEXT (sweep is explicit) |
| AF extension, AV annotation | none | override request + manager grant/decline. Annotation: NEXT |
| O horizons, B/C vision cascade, A1/A2 typed KPI | KPI name+parent, sum rollup | kind/cadence truckle collecting KPI tree measurements. Typed KPI/vision lifecycle: NEXT |
| E chain visibility | mailbox only | visible_to person+chain. UI enforcement beyond mailbox: NEXT |
| AE foreign/BA fork/AZ | external participant only | Chad preserved (sponsored, direct). AE dual telemetry/BA/AZ: NEXT slice |
| AB step ledger | none | NEXT |
| SOW fields | brief_text only | forwarding core + acceptance criteria + lineage. Budget/resources/tests fields: NEXT |
| Originator closure (new Dec 10) | any return resolved | root originator signed ClosureAct only, refused over holes |

Tensions recorded: §6.4 "direction never gates" now yields to the
Dec-10 chain gate for downward distribution only (upward/beside
unchanged; lateral AE later). AC holder-signed closure vs auto-close:
auto_close is a distinct system kind, never signed as the worker.
"Current owner" = owning-chain manager, not holder/helper.

Hash safety: no field added to any existing record — that would
change content hashes and make pre-slice databases unreadable
(verified). Legacy dispatches are implicit work roots; old demo
generations load. New seed shape needs a reseed to be seen.

Auto-close honesty: `sweep_loops(store, now=...)` is an explicit
sweep (UI action/cron can call it); no scheduler is claimed.
