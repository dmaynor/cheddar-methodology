# Principle vs Posture — The Classification of Every §1.3 and §10 D-Series Refusal

**Status:** `[EXISTS]` — the classification pass ruled as follow-up by
site spec Addendum BF (O-03), completed 2026-12-04. This file is the
published classification table BF required: every refusal in §1.3 of
the Cheddar site spec and every entry in its §10 D-series, classified
entry by entry. Source spec:
`~/workspace/cheddar-revisit/cheddar-site-spec-draft-2026-12-04.md`
(§1.3 at line 132, §10 at line 1136, read verbatim for this pass).

## Why this file lives here

Addendum BF's mechanism record lives in this repo (`docs/NEXT_STEPS.md`
§3.5, and the five shipped examples in `docs/posture-examples/`), and
the posture-profile record type and classification-citation check BF
requires will be enforced here. The table therefore publishes here,
where the machinery that consumes it will live, rather than alongside
the spec draft in `cheddar-revisit`.

## The two kinds, and the third state

- **PRINCIPLE** — binds every adopting org; no profile setting moves
  it. A principle stated as a refusal is the framework's law, not the
  vendor's taste.
- **POSTURE** — a default the framework ships one way and an adopting
  org may set the other way in its signed org-level profile (Addendum
  BF). Changing a posture is a signed amendment to the profile, never
  a silent default flip.
- **OPEN — AWAITING DAVID** — the entry is a live decision, not a
  default; classifying it either way would invent a ruling David has
  not made. An OPEN entry is a named, owned state with the question
  stated — it is not an unclassified default. The defect BF names is
  a refusal with **no entry at all**; every refusal in scope has an
  entry in the tables below.
- **RULED** — the state an OPEN entry moves to when David settles it;
  the row then cites the ruling addendum. As of the 2026-12-04
  rulings (Addenda BH–BL), no entry stands in the OPEN state.

**Result of the pass:** 13 entries in scope (§1.3 × 5, §10 × 8), all
13 accounted for. 8 classified outright (5 PRINCIPLE, 3 POSTURE, with
two split entries whose sub-items classify separately), 4 OPEN —
AWAITING DAVID (D1, D2, D4, D7), and 1 split with an OPEN sub-question
(D6). The pass was therefore **complete as a pass** — no refusal
unclassified — and **partial as a settlement** at completion.
**Update, 2026-12-04 (voice call):** David ruled all five open
states — D1 (Addendum BH), D2 (Addendum BI), D4 (Addendum BJ), D7
(Addendum BK), and D6's sub-question (Addendum BL). No entry stands
OPEN; the pass is now complete as a settlement as well. The affected
rows below record the rulings.

## Table 1 — §1.3 "What the site is NOT"

| # | Refusal (as written, §1.3) | Classification | Reasoning | Profile setting / examples |
|---|---|---|---|---|
| 1.3-1 | "Not a generic project-management tool. No boards, sprints, story points, or ticket queues as primary objects. Work enters the site as Cheddar artifacts (tracks, briefs) with lineage, or it is not in the site." | **PRINCIPLE** (core), with a POSTURE sub-item (row 1.3-1a) | The core is the artifact model itself: work exists in the site as signed artifacts with lineage, or it does not exist there. Boards/queues as *primary objects* would re-import the method layer Cheddar replaces (Addendum X: kanban boards are replaced by truckles). No profile setting can make a non-artifact the primary object without dissolving lineage. | — |
| 1.3-1a | Ticket-queue-shaped *intake* (the "ticket queues" clause of 1.3-1, cited by Addendum BF as "queue-shaped intake (§1.3)") | **POSTURE** | Addendum BF names this item verbatim as posture: a queue-shaped surface may feed the record so long as what lands in the record is an artifact. Verified for this pass: §1.3 has no separate queue bullet — this is the ticket-queue clause of 1.3-1, classified here where it lives, not duplicated as a sixth entry. | Setting: `queue_shaped_intake`. Shipped default: off (work arrives by dispatch). Examples: dev-team **on**; service-manager **on** (service requests are river work); engineering-manager **on for the support rotation only**; vice-president **off**; individual-contributor not applicable at that scope. |
| 1.3-2 | "Not a chat app. Dispatch is artifact-shaped (a signed brief, a signed return), not message-shaped. Conversation may surround a dispatch; it is never the record of one." | **PRINCIPLE** | The signed artifact is the record the whole lineage, gate, and audit structure hangs from (dispatch protocol; no unsigned acts). An org that made conversation the record would have no chain to verify — the refusal protects the record's existence, not a surface preference. | — |
| 1.3-3 | "Not an IdP. Identity proofing, credential storage, and authentication flows belong to Authentik (§2). The site never holds a password or a passkey private credential." | **PRINCIPLE** | David ruled Authentik is THE identity provider for the site (2026-12-04). A site holding passwords or passkey private credentials would break the credential boundary the signing model rests on (if the site's database were dumped, it would contain no authentication secrets). No tenancy or profile choice moves this — see D1. | — |
| 1.3-4 | "Not a secrets vault and not a signing oracle for arbitrary data. It presents defined artifacts for signature and verifies signatures against registered keys; it does not sign arbitrary user-supplied blobs." | **PRINCIPLE** | A Cheddar signature means something only because it covers a defined artifact against a registered key on a person record. An arbitrary-blob signing oracle would void that semantics and the INV-021 human gate with it. This is a property of what a signature *is* in the framework, not a default. | — |
| 1.3-5 | "Not a public directory. Orgs are private by default (§10, D3)." | **POSTURE** | Addendum BF names this refusal verbatim as a vendor default wearing principle's clothing (DevTools G2). What is principle is the visibility law underneath it (Addendum E as amended: upward total along the chain, downward chosen); the *default* — private, no public surface — is the org's to set the other way. This row is the §1.3 face of D3; the two rows classify together. | Setting: `public_org_surface`. Shipped default: off (fully private). Examples: dev-team **on** for public derivations (the signed record itself stays internal; a public rendering traces to a signed publication act); engineering-manager, vice-president, service-manager, individual-contributor **off**. |

## Table 2 — §10 "Open Decisions for David" (the D-series)

| # | Entry (as written, §10) | Classification | Reasoning | Profile setting / examples |
|---|---|---|---|---|
| D1 | "Authentik tenancy: hosted shared (T-A), org-run (T-B), or both?" | **RULED** (Addendum BH) | David ruled 2026-12-04: **hosted shared (T-A)** — we host the Authentik, federated to the org's own SSO/IdP upstream; the site stores no credentials. The spec's build-for-both recommendation (T-B as fast-follow) is superseded: org-run tenancy (T-B) is not the path. Tenancy is a vendor deployment decision, not an org posture item; row 1.3-3 stands untouched — the site never holds a password or passkey private credential. | — |
| D2 | "AI agent positions in v1 or v2?" | **RULED** (Addendum BI) | David ruled 2026-12-04: agent positions ship in the site's **v1** — the transitions from CEO all the way down to dev require AI to turn the generic into the actionable, and without agent positions v1 would demo a human-only PM tool with unusual signatures. A roadmap scope decision, not an org posture item; the v1 cost (the MCP server and the delegation machinery) is accepted in the ruling. | — |
| D3 | "Public org pages, or fully private by default?" | **POSTURE** | Addendum BF classifies the public org surface as posture verbatim (DevTools G2 via D3; Global G6: the outward surface as an org choice rather than a framework refusal). The shipped default stays fully private; an adopting org may open a public surface in its signed profile. Same refusal as row 1.3-5, in decision form. | Setting: `public_org_surface`. Shipped default: off. Examples: dev-team **on** (public derivations); the other four **off**. |
| D4 | "Authenticator fleet policy for signing keys" (residual of the §2.4 seam, post-adoption) | **POSTURE** (ruled — Addendum BJ) | Addendum A narrowed this entry: signing keys are GPG keys generated in account settings, so the residual question is the *login* authenticator fleet. David ruled 2026-12-04: there is no framework-mandated fleet floor — strictness is each org's posture. The spec's recommendation (Ed25519-capable hardware where procurable, ECDSA allowance as a recorded exception) becomes the shipped demo posture, an example and not a rule; the demo renders a mixture of YubiKey and password. | Setting: `authenticator_fleet_strictness`. Shipped demo posture: mixed fleet — YubiKey and password side by side, with the Ed25519-hardware recommendation as the demo's strict end. Examples: the five shipped posture examples do not yet set this setting; an adopting org sets it in its signed profile. |
| D5 | "Matrix reporting: stay rejected?" | **PRINCIPLE** (core), entry **superseded as stated** | The question as posed was answered by Addendum BE (2026-12-04): the v1 rejection was *not* kept — the dotted line exists on the chart and its one authority form is the signed capacity-allocation act. What classifies as principle is the core BE preserved: the artifact chain stays single-parent (§4.2; INV-003 upstream traceability), the solid line keeps full authority, and a dotted-line claim with no signed act behind it has no standing. Matrix standing is not a posture item: no profile setting grants or removes it — a dotted line exists only as a recorded relationship exercised through signed acts. This row classifies the entry in BE's light and does not re-open the matrix ruling. | — |
| D6 | "Chart templates at founding?" — with its stated refusal: templates only *after* the founder has created the root themselves; "never auto-populate (§3.5)" | **PRINCIPLE** (the never-auto-populate refusal) + **RULED** (starter templates ship — Addendum BL) | The root of the chart is the founder's signed act; an auto-populated root would put structure nobody chose at the head of every chain (the carve rule's shape: a draft is never an act). That refusal binds every org. The offering question was settled by David 2026-12-04 (Addendum BL): optional, clearly-labelled starter templates **ship**, offered only after the founder has created the root — friction is the stated reason ("there's nothing more friction than a blank screen"). | — |
| D7 | "MCP transport/hosting per org" (§7.4) | **RULED** (Addendum BK) | David ruled 2026-12-04: hosting is the adopter's choice, and the **recommended path is org-run** — we ship a Docker image that runs the MCP server; the site's API endpoint is the **fallback** agents reach out to when something goes wrong internally. This flips the spec's hosted-primary recommendation (§7.4), and the flip is recorded in the addendum. What is principle regardless, unchanged: agents authenticate by the coordinator-signed delegation credential; acts are artifacts, not streams; expiry is checked at act time. **Still open, flagged in Addendum BK:** the fallback's exact scope — what the site endpoint serves vs holds during an outage, audit-log ownership during the outage, and queued-act replay/reconciliation. | — |
| D8 | "External notifications (email/push) for mailbox items?" — the draft's recommendation was "none in v1" | **POSTURE** | The refusal as stated was superseded by Addendum BD (2026-12-04): push exists, as a wrapper around the signed message. What remains to classify is the org's notification posture, which Addendum BF names verbatim as posture ("the notification posture, D8 as transported by Addendum BD"). Principle boundary inside the item, which no profile moves (BD): the wrapper carries a pointer, a severity class, and a window — never content. Per-class paging/window behaviour is separately open (BD amendment) and is not classified here. | Setting: `notification_posture` (which of the five BD severity classes push, and which arrive as digest). Shipped default: none enabled (mailbox pull-only) until an org sets otherwise. Examples: dev-team all five classes push; service-manager all five within the serving chain; engineering-manager medium/high/critical push, rest digest; vice-president and individual-contributor high/critical push, rest digest. |

## Supplementary row — named in Addendum BF, not a §1.3/§10 refusal

| # | Item | Classification | Reasoning | Profile setting / examples |
|---|---|---|---|---|
| S1 | The breadth of downward visibility an org chooses by default | **POSTURE** | Addendum BF lists this among its posture examples. The law it sits under is principle (Addendum E as amended: upward visibility is total along the chain and only along the chain; downward visibility is chosen) — what is posture is the *default breadth* an org starts from. | Setting: `downward_visibility_breadth`. Examples: dev-team wide within the team; engineering-manager team-visible within own chain; vice-president subtree-wide within own scope; service-manager scoped to the serving chain; individual-contributor own record only. |

## Completeness

The pass accounts for all 13 in-scope entries: §1.3 bullets 1–5
(with 1.3-1's ticket-queue clause classified separately as row
1.3-1a, where it lives), and §10 entries D1–D8. No §1.3 or D-series
refusal was found renumbered, moved, or silently dropped; the two
entries whose original form no longer stands (D5, D8) carry their
disposition on their rows rather than disappearing. A refusal with
no row in these tables is an **unclassified default** — a defect in
the record, not a silent law (Addendum BF). That check is executable:
`tests/test_classification_completeness.py` parses these tables and
fails on any in-scope entry with no row, or any row whose
classification is not PRINCIPLE, POSTURE, OPEN — AWAITING DAVID, or
RULED; since the 2026-12-04 rulings (Addenda BH–BL) it also fails on
any row that has fallen back to OPEN, and on any D1/D2/D4/D6/D7 row
that does not cite its ruling addendum — with a planted-fixture test
proving the check fires.

## What this pass does not do

It classifies; it does not re-rule. The entries that stood OPEN at
the pass (D1, D2, D4, D7, and D6's template-offering sub-question)
were David's decisions; he ruled all five on 2026-12-04 (Addenda
BH–BL), and their rows now record the rulings with citations. One
question those rulings opened stays open on its row: the D7
fallback's exact scope (Addendum BK). The posture-profile record
type, the classification-citation check on profile settings, and the
example-posture labelling check remain framework build work under
NEXT_STEPS §3.5 — this pass supplies the table those checks cite.
