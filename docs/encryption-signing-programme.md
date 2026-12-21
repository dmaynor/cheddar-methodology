# Cheddar — Encryption Programme, Key Requirements, and Signing Process

**Status: ADOPTED (David's ruling, 2026-12-04), signing standard
AMENDED (David's ruling, 2026-12-04 10:27 ET).** David adopted the
programme draft (`cheddar-revisit/encryption-signing-programme-draft-2026-12-04.md`)
**with all nine section 5 recommendations**, recorded as the adopted
defaults in section 6 of this document. This document is the
canonical in-repo form of the programme. Tooling status is stated
per section, honestly: the verifier and schemas landed with this
document; the in-settings key generation flow and born-signed
adoption are phased follow-ups (section 7), not claimed here.

**Superseding ruling (David, 2026-12-04 10:27 ET):** *"Use
standard accounts now that require the generation of a signing key
in that users settings. We can use gpg to do the signing."* The
signing standard is therefore **OpenPGP/GPG**: standard accounts
(Authentik-backed on the site) generate a signing key as a
required step in the user's settings, and GPG does the signing.
This supersedes the draft's rejection of OpenPGP as the standard
(section 2.3 of the draft) and the bespoke Ed25519 verify-path's
primacy (former section 2.1/2.5 of this document), and it replaces
the separate hardware key ceremonies with the in-settings
generation flow (section 3.2). The record shows its own history:
the superseded text is amended in place below, with the ruling
cited at each change, not silently rewritten.

**Lineage:** dispatch protocol (`docs/dispatch-protocol.md`) →
audit finding (`signed_by` an unverifiable claim; INV-023
`[PLANNED]`) → David's ruling (2026-12-04 10:15 ET) → programme
draft → David's adoption with all nine recommendations
(2026-12-04 10:20 ET) → implementation → David's superseding
ruling on the signing standard (2026-12-04 10:27 ET) → this
amendment and its tooling.

**Reconciliation with the A1–A8 amendments** (landed before this
programme's implementation; every difference was resolved as
recorded here):

- **R1 — A6 delegation vs section 3.4 delegation are two distinct,
  complementary mechanisms.** A6's `change_management.delegation`
  in the brief schema is the *human approval chain* (approver role,
  delegated-from, delegation depth against a catalog cap). Section
  3.4's delegation is a *cryptographic* record: the coordinator's
  signature over an ephemeral agent key, a track id, and a validity
  window. Neither replaces the other; the crypto delegation record
  is cross-referenced by track id and lives in the key registry
  (`schemas/key_registry.schema.json`).
- **R2 — `signed_by` stays; verification keys off `signer_key_id`.**
  The draft was written when `signed_by` was free text; A4 has
  since typed it as a principal reference. The human-readable claim
  remains. The machine-checkable identity is the new
  `lineage.signer_key_id` plus the `lineage.signature` object
  (section 2.4) — the draft's intent, extended onto A4 rather than
  forking it.
- **R3 — `compute_hash` excludes `lineage.signature`.** Section
  2.4 step 3 requires the signature to be outside the hashed
  content (a signature is computed *over* the hash). Implemented in
  `lint/compute_hash.py`; artifacts carrying no signature —
  including every existing example — hash exactly as before.
- **R4 — A6 governs sequencing.** INV-023 remains a prerequisite
  for any whole-org rollout claim (A6's sequencing rule, retained
  verbatim in `docs/invariants.md`). This programme supplies the
  tooling that sequencing waits on; it does not discharge the
  registration-flow and adoption steps in section 7.

---

## 1. Purpose and threat model

### 1.1 What a Cheddar signature proves

A valid signature over an artifact proves exactly three things:

1. **Signer identity** — the signature was produced by the holder
   of the private key whose public half is registered (section
   3.5) under the identity named by `signer_key_id`. Identity
   means *key custody attributed to a registered identity*.
2. **Artifact integrity** — the exact bytes whose hash is in
   `lineage.hash` are the bytes the signer signed. Any change
   after signing — one byte — invalidates the signature.
3. **Lineage binding** — the signature covers the artifact's
   `upstream_hash` as well as its own hash, so it attests "this
   artifact, *as the answer to that parent*," and cannot be lifted
   into a different chain (replay, T4).

### 1.2 What a signature does NOT prove

- **Not truth.** A signature proves who attested and that the
  bytes are unchanged. A faithfully signed false return is a
  false return with excellent provenance. (Coordinator validation,
  dispatch protocol section 1.5 hop 4, therefore checks claims
  against live state, not merely signatures.)
- **Not intent beyond the record.** It does not prove the signer
  read or agreed with anything not in the signed bytes.
- **Not timeliness.** A timestamp is a claim by the signer's clock
  (section 4.5); ordering is proven by the hash lineage.
- **Not continued trust.** A signature validly made before a
  key's revocation remains evidence about the past (section 3.6).

### 1.3 Threat model

| # | Attack | Defeated by |
|---|--------|-------------|
| T1 | **Forged attestation** — an artifact presented as signed by someone who never signed it | Real signatures (section 2.1) verified against the registry (section 3.5); INV-023 enforcement (section 4.6) |
| T2 | **Artifact substitution after signing** | Signature covers the content hash; verification recomputes the hash from the bytes, never trusts the stored hash (sections 2.4, 4.6) |
| T3 | **Key theft** | User-held GPG keys generated in settings, never transmitted to the server in the clear; hardware-token storage supported and encouraged for gate holders (3.2); vault-only coordinator key (3.3); ephemeral agent keys (3.4); revocation (3.6) |
| T4 | **Replay across tracks** — a genuinely signed artifact re-presented inside a different track | Signature covers `upstream_hash` (2.4); delegation scope is bound to one track (3.4); verification checks lineage position (4.6) |
| T5 | **Silent key substitution** in the registry | Registry changes are themselves signed artifacts (3.5); registry history is append-only in git |
| T6 | **Coordinator overreach** — the coordinator signs in a human's place, or over unvalidated returns | Distinct keys and purposes per act (4.4); key *class* is checked at verification, so a coordinator key can never satisfy a gate check |

Out of scope: endpoint compromise *while* a legitimate signing
operation is in progress, denial of service against the registry,
and coercion of a human signer.

### 1.4 What encryption is for — and what it is not for

- **Encryption is for confidentiality of Cheddar material that
  travels or rests outside the git record**: briefs or artifacts
  containing commercially sensitive, personal, or
  security-sensitive content, encrypted to **named recipients**
  (section 2.3) — never to a shared group password.
- **Encryption is explicitly NOT for artifacts in the repo
  record.** For those, the needed properties are integrity and
  provenance, which signatures and the git hash lineage provide.
  Encrypting the public record would destroy its value as a
  witness. **Rule: if an artifact is committed to the record, it
  is signed and unencrypted; if content cannot be committed in the
  clear, the artifact carries the content's hash and the encrypted
  content lives outside the record under its own retention rule.**
- Encryption is not a substitute for access control on systems
  holding unencrypted working copies.

---

## 2. Algorithm suite

One suite, deliberately small. **No bespoke cryptography anywhere
in this programme**: every primitive and format is an existing,
independently implemented standard.

### 2.1 Signing: OpenPGP (GPG)

**OpenPGP, via stock GPG**, for all Cheddar signatures — human,
coordinator, and agent keys alike (David's ruling, 2026-12-04
10:27 ET). Keys are generated with the modern GPG defaults —
**Ed25519 OpenPGP keys** (`gpg --quick-generate-key <uid> ed25519
sign`, or the settings flow's equivalent) — so the algorithm
strength of the original programme is unchanged; what changed is
the format and the tooling: signatures are ordinary GPG detached
signatures that any stock `gpg --verify` can check (section 2.5).

**Supersession, stated plainly:** the programme draft *rejected*
OpenPGP as the standard and specified a bespoke Ed25519 signature
object verified by the framework's own pure-Python path. David's
2026-12-04 10:27 ET ruling reverses that: OpenPGP/GPG is the
standard, and the bespoke path is superseded (the pure-Python
module is retained in the repo for the record; nothing verifies
through it). Still rejected, unchanged: HMAC/shared secrets
(disqualified outright — a shared secret cannot attribute an
attestation to one party) and bespoke signature schemes as a
class (section 2.5). RSA/ECDSA OpenPGP keys an org already holds
remain acceptable where its GPG deployment dictates; new keys are
Ed25519.

### 2.2 Hashing: SHA-256

**SHA-256**, unchanged — already the framework's lineage hash.
The signature scheme signs the SHA-256 hash (section 2.4); a
second hash for signatures would create two integrity languages
in one artifact.

### 2.3 Encryption: age (X25519) for files, TLS for transport

- **Artifact/file encryption: age** (the C2SP age format) with
  **X25519 recipients**. Recipients are ordinary strings that live
  in the same registry as signing keys. **Adopted (decision 6):
  age is the standard for file encryption; OpenPGP substitution
  is permitted for orgs with a mature, enforced PGP deployment.**
  (Decision 6 concerns encryption. *Signing* is OpenPGP by
  David's 2026-12-04 10:27 ET ruling, section 2.1 — the two are
  separate choices and are not to be conflated.)
- **Transport: TLS 1.3** (or the transport's equivalent, e.g.
  SSH). No custom transport encryption.
- **Encryption keys are a separate key class from signing keys**
  (section 3.1). An X25519 age keypair never signs; an OpenPGP
  signing key is never the age recipient key.
- Password-based encryption of briefs is rejected (cannot name
  recipients, cannot be revoked per person).

### 2.4 Canonicalization — what exact bytes get signed

1. **The signed message is a defined structure, not the artifact
   file.** The signer signs the UTF-8 bytes of a canonical JSON
   object — the **signature input** — with exactly these fields,
   serialized by the same canonical JSON rule `compute_hash.py`
   uses (sorted keys, no whitespace):
   - `artifact_hash` — `lineage.hash`, **recomputed from the
     artifact's bytes at signing time**, never copied from the
     stored field on trust;
   - `upstream_hash` — the artifact's `lineage.upstream_hash`
     (lineage binding, T4 defence);
   - `signer_key_id` — the registry identifier of the signing key;
   - `timestamp` — the signing timestamp (section 4.5), ISO-8601;
   - `purpose` — one of a closed enum: `attestation` (agent
     return, coordinator dispatch), `validation` (coordinator
     countersignature), `gate` (human INV-021 signature),
     `delegation` (section 3.4), `registry` (section 3.5). Purpose
     separation means a signature made for one act can never be
     re-presented as another.
2. **The signature lives in the artifact's lineage** as a
   `signature` object `{algorithm: openpgp, key_id, fingerprint,
   value, purpose, timestamp}` beside `signer_key_id` (schema:
   `schemas/common.schema.json` definition `signature`, with
   identical local copies in the artifact schemas per the repo's
   no-cross-file-`$ref` rule; drift is caught by
   `tests/test_signature_schema.py`). `value` is the
   ASCII-armored detached GPG signature over the signature input;
   `fingerprint` is the signing key's OpenPGP fingerprint, which
   verification requires to equal both the registered fingerprint
   for `key_id` and gpg's VALIDSIG fingerprint (section 4.6).
3. **The signature input excludes the signature itself and
   `lineage.hash`** (the hash is an input to it). `compute_hash`
   excludes both from hash material (reconciliation R3). There is
   exactly one canonical form; two independent tools computing
   the input for the same artifact must produce byte-identical
   bytes.
4. **Verification always recomputes from bytes.** A verifier
   never verifies against the *stored* hash; it recomputes,
   rebuilds the input, and only then checks the signature. A
   stored hash that disagrees with the recomputed hash is itself
   a verification failure (T2's control).

**Delegation records** use the parallel canonical form: the
coordinator signs canonical JSON over `delegation_hash` (the
SHA-256 of the delegation record's canonical form, signature
excluded), `signer_key_id`, `timestamp` (the issued-at time),
`purpose: delegation`, and `track_id`.

### 2.5 Interop — use the keys and tools an org already has

Human signing keys are ordinary OpenPGP keys: generated in the
account's settings (section 3.2), or imported from the GPG keyring
the person already keeps. **The test: a competent engineer with
the repo, the registry, and stock tools must be able to verify
any Cheddar signature without the framework's own software
running.** If verification required our code, the record's trust
root would have moved into our code — the failure the APEX
overhaul's F-02 amendment exists to prevent in that system.

Under the GPG standard (David's ruling, 2026-12-04 10:27 ET) the
test passes by construction: import the registry's armored public
key into any GPG keyring and run `gpg --verify` on the detached
signature over the section 2.4 canonical input. The lint verifier
(`lint/verify_signature.py`) does exactly that — stock `gpg`,
throwaway GNUPGHOME, VALIDSIG fingerprint compared against the
registered fingerprint — and adds the programme's class, window,
delegation, and lineage checks around it. The earlier bespoke
path (pure-Python RFC 8032 in `lint/ed25519_pure.py`) is
superseded by this ruling and retained only as a record of the
first implementation; no verification runs through it.

---

## 3. Key requirements

### 3.1 Key classes at a glance

| Class | Holder | Algorithm | Custody | Lifetime |
|-------|--------|-----------|---------|----------|
| Human signing key | A named person | OpenPGP (Ed25519) | Generated in the user's account settings; private key held by the user, never transmitted to the server in the clear; hardware-token storage supported/encouraged | Years; rotated on schedule & on suspicion (3.6) |
| Human encryption key | A named person | X25519 (age recipient) | Hardware where supported, else encrypted file in the person's own vault | As above |
| Coordinator signing key | The Muse coordinator installation | OpenPGP (Ed25519) | Secure vault storage only | Per installation; rotated on host/install change |
| Agent (lane) signing key | One dispatched agent, one track | OpenPGP (Ed25519) | Ephemeral, in the agent's runtime only | One delegation window (3.4); destroyed at return |
| Registry signing key | The key registrar role | OpenPGP (Ed25519) | Held by a human in the registrar role; hardware-token storage encouraged | Long; the registry's root of trust |

Signing and encryption keys are always distinct keypairs. No key
of any class is ever shared between two holders; a shared key is,
for attribution purposes, no key.

### 3.2 Human signing keys — standard accounts, generated in settings

*(This section is as amended by David's ruling, 2026-12-04
10:27 ET. The draft's hardware-ceremony model — FIDO2-generated,
non-exportable gate keys, mandatory for gate holders under
adopted decision 1 — is superseded; the ruling's model below
governs.)*

- **Standard accounts.** Accounts are standard accounts
  (Authentik-backed on the site). There is no separate signing
  account and no separate key ceremony: **generating a signing
  key is a required step in the user's settings**, and an account
  completes it like any other required settings step.
- **No key, no signature — fail closed.** An account with no
  registered signing key **cannot sign**: gate and verification
  checks fail closed with the named reason **`no-signing-key`**
  (section 4.6 step 3), distinct from `unknown-key` (the signer
  has registered keys, but not the one that signed).
- **Generation is an in-settings flow.** The key — an OpenPGP
  keypair, Ed25519 per section 2.1 — is generated client-side /
  in the user's own GPG custody from the settings flow (or an
  existing GPG key is imported). The **private key is never
  transmitted to the server in the clear**; the server and the
  registry receive only the **armored public key and its OpenPGP
  fingerprint** (section 3.5). An encrypted private-key backup,
  per ordinary GPG practice, is the user's own affair and never
  transits the registry.
- **First registration keeps out-of-band confirmation for gate
  holders.** The fingerprint of a gate holder's first registered
  key is confirmed over a channel other than the one that carried
  the public key (section 3.5) — the one manual step that stays,
  because it is load-bearing against silent substitution (T5) at
  enrolment time.
- **Hardware-token storage: supported and encouraged, not a
  prerequisite.** A user may keep the GPG private key on an
  OpenPGP hardware token (smartcard / YubiKey-style); the
  registry records the storage class (`storage` in the key-entry
  schema). It is encouraged for gate holders. It is not a
  separate ceremony and never a precondition for an account to
  sign.
- **One key per person.** A backup key may be registered as its
  own key under the same identity — never a copy of the first.
- **Use restriction.** A human gate key signs `purpose: gate` and
  `purpose: registry` (for the registrar) inputs.

### 3.3 Coordinator (Muse) signing key

- **One persistent OpenPGP keypair per coordinator
  installation** (Ed25519, section 2.1). Persistent, because the
  coordinator's attestation history must be attributable to a
  continuing identity whose public key can be pinned.
- **Private key in secure vault storage only** — the
  installation's credential vault / OS keychain class of storage.
  **Adopted (decision 2): the vault is the installation's existing
  secure credential vault, named explicitly in the installation's
  adoption record** (naming this fleet's vault is a setup
  follow-up, section 7). Never in git, a repo working tree, chat,
  logs, prompts, artifacts, or environment dumps. Any appearance
  of the private key outside the vault is treated as compromise:
  rotate and revoke first, investigate second.
- **Public key registered and hash-pinned** in the registry
  (3.5), with its fingerprint additionally recorded in the
  installation's adoption record, so a registry-only substitution
  (T5) would also have to rewrite the adoption record.
- **Generation** at installation/first-dispatch setup, inside the
  vault boundary; signing is performed by stock gpg against the
  vault-held key rather than by holding raw key bytes in working
  memory — where a runtime cannot honour that, the gap is
  recorded as a known limitation in the adoption record, not
  smoothed over.
- **Rotation** on installation change, host change, suspected
  exposure, or 12 months, whichever comes first. Rotation is a
  registry event: the new key is signed in by a human gate key
  (the coordinator never self-authorizes a key change); the old
  key is marked superseded with a not-after for new signatures;
  historical signatures under it remain verifiable.

### 3.4 Agent (lane) keys — delegated, ephemeral, scoped

- **Ephemeral.** A fresh OpenPGP keypair per dispatch (one track,
  one lane), generated in the agent's runtime. The private key
  exists only there and is destroyed when the lane returns.
- **Delegated, never standalone.** An agent key is trusted only
  through a **delegation record**: the coordinator signs
  (`purpose: delegation`, canonical form in section 2.4) a record
  containing the agent's armored public key and fingerprint, the
  **track id**, the coordinator's key id, and a **validity
  window**. A verifier
  trusts an agent signature only if (a) the signature verifies
  under the agent key, (b) a valid delegation for that key covers
  that track and that signing time, and (c) the delegation itself
  verifies under the registered coordinator key. Trust flows
  David → coordinator → agent, and every link is a signature.
  (This is the cryptographic delegation; the brief schema's
  `change_management.delegation` from A6 is the separate human
  approval chain — reconciliation R1.)
- **Scope is bound into the delegation.** An agent signature on
  an artifact whose lineage does not descend from that track
  fails verification — scope violation is a *cryptographic*
  failure, not a policy finding.
- **Expiry is short. Adopted (decision 3): the default window is
  24 hours**, renewable only by a new signed delegation. An
  expired delegation can never be extended retroactively —
  retroactive delegation would let a coordinator launder an
  unsigned return into a signed one after seeing it (T6).

### 3.5 The public-key registry

- **Home. Adopted (decision 5): the framework defines the format
  (`schemas/key_registry.schema.json`); each adopting org keeps
  its registry in its own repo.** An empty format example lives
  at `registry/example-registry.yaml`. Public keys are not
  secrets; committing them to git gives the registry an
  append-only, independently checkable history.
- **Registry entries are artifacts.** Each entry carries: key id,
  the **armored OpenPGP public key**, its **OpenPGP fingerprint**
  (as reported by `gpg --fingerprint`), holder identity, key
  class, the key's storage class (section 3.2), validity, status
  (`active`, `superseded`, `revoked`), and the authorizing
  signature.
- **Changes to the registry are themselves signed** — the
  ontology's verified-signed-change pattern applied to keys: a
  new human key is authorized by the person's own first signature
  plus a gate signature from an existing authorized human; a
  coordinator key change is authorized by a human gate signature
  (3.3); a revocation may be signed by the key's holder *or* by a
  human gate key (a possibly-stolen key's holder cannot be
  required to cooperate in revoking it). An unsigned registry
  change is not a change; verifiers reject registry states whose
  latest entries lack valid authorizing signatures. (Verifier
  enforcement of entry signatures is a phase-in step, section 7;
  the format carries the field from the start.)
- **Bootstrap. Adopted (decision 8): the first human entry for an
  adopting org is the adopter's own new key — generated in their
  settings under section 3.2 — plus their out-of-band fingerprint
  confirmation, recorded as a bootstrap entry** — a single,
  visible, recorded trust assumption instead of one distributed
  invisibly across tooling defaults.
- **Fingerprint confirmation out of band.** First registration of
  any human or coordinator key requires the fingerprint to be
  confirmed over a channel other than the one that carried the
  public key. This one manual step is load-bearing against T5 at
  enrolment time.

### 3.6 Rotation, revocation, expiry, recovery — all classes

- **Scheduled rotation.** Human keys: on key replacement or
  24 months. Coordinator: section 3.3. Agent keys: never rotated
  — they expire with their delegation. Registry key: on holder
  change.
- **Event-driven rotation (immediate).** Suspected exposure, lost
  key or token, holder departure, any private-key appearance
  outside its custody boundary.
- **Revocation publication.** A signed registry entry naming the
  key id, the effective time, and a reason class (`superseded`,
  `lost`, `compromised`, `departed`).
- **Effect on prior signatures.** Revocation is **not
  retroactive erasure**. Signatures made while the key was active
  and before the revocation's effective time (or, for
  `compromised`, before the declared compromise time) remain
  verifiable and stand as historical attestations. Signatures
  after the effective time fail. For `compromised` revocations,
  signatures inside the window between declared compromise and
  revocation are flagged `signed-under-later-revoked-key` —
  visible, dispositioned by a human, never silently passed or
  silently failed.
- **Expiry.** Every key and every delegation carries a validity
  window. Expired keys fail verification for new signatures
  exactly as revoked ones do.
- **Recovery.** Human: the user restores their own encrypted
  GPG backup, or the pre-registered backup key becomes primary by
  a registry entry; if the key is unrecoverable, re-enrolment is
  a fresh section 3.5 registration — a new key generated in
  settings, with out-of-band fingerprint confirmation — and the
  loss is recorded. There is no key-reset flow that bypasses
  re-enrolment, because that flow would *be* the forgery path;
  while unregistered, the account fails signing checks closed as
  `no-signing-key`. Coordinator: a human gate key signs in a new
  coordinator key. Agent: none — a dead lane's key is gone; its
  signed returns remain verifiable from the registry's retained
  record of its (now historical) delegation and public key.

---

## 4. Signing process

### 4.0 The general act

Every signature is the same five steps; the hops differ only in
who signs, with which class of key, and with what `purpose`:

1. Finalize the artifact's content (everything except the
   signature object itself).
2. Set `signer_key_id` and `timestamp`, recompute `lineage.hash`
   from the content bytes (compute_hash canonicalization).
3. Build the section 2.4 signature input and sign it with the
   signer's GPG key (`gpg --armor --detach-sign`; the key's own
   unlock — passphrase or token touch — is the signer's act of
   presence).
4. Place the signature object in the artifact's lineage.
5. Any consumer verifies before trusting (section 4.6). A
   signature that is present but not verified is decoration.

### 4.1 Hop 1 — The founder signs the vision (David, in the founding adoption)

The mission/initiative artifacts, `purpose: gate`, with David's
registered human gate key (generated in his settings, section
3.2). The signed vision hash becomes the root every downstream
`upstream_hash` chain traces to; an unsigned vision is a draft.
Where David rules in chat mid-flight, the coordinator drafts the
gate artifact and David's signature is collected on it; the chat
citation practice remains as the human-readable trail, now backed
by a verifiable signature.

### 4.2 Hop 2 — the coordinator signs the brief (dispatch)

The `automation_brief`, `purpose: attestation`, with the
coordinator key; its `upstream_hash` binds it to the signed
vision chain. Also at this hop the coordinator issues the lane's
**delegation** (section 3.4) — signed *before* the agent begins
work; a delegation created after the agent's first signature is
invalid on its face.

### 4.3 Hop 3 — the agent signs its return

The return artifact, `purpose: attestation`, with the agent's
ephemeral key; the input's `upstream_hash` is the brief's hash.
**Interim (blocker) returns are signed identically**, at the
moment the blocker is established (dispatch protocol section
3.5). The work log and hash manifest are *inside* the signed
artifact — a manifest outside the signed bytes would be exactly
the kind of unsigned sidecar this programme exists to replace.

### 4.4 Hop 4/5 — the coordinator validates and countersigns

Validation first (section 4.6), signature second: only returns
that pass are countersigned. The countersignature is
`purpose: validation` over the consolidated return artifact,
which *contains* the agent returns it covers with their
signatures and the validation result — so the coordinator's
signature transitively covers agent signature + artifact hash +
validation outcome for every return beneath it. There is no
ambient coverage. **Separation is cryptographic:** gate
verification requires a registered *human gate* key (class is
checked, section 4.6 step 3), so a coordinator signature can
never satisfy an INV-021 gate check (T6's control, PROHIBIT-005
made mechanical).

### 4.5 Timestamping

The signer's own system clock, recorded in the signature input.
A timestamp proves only that the signer *claimed* that time; it
is the value delegation-window and revocation checks compare
against, and an anomaly signal (a child signed "before" its
parent is flagged). Relative order is fixed cryptographically by
the hash chain and, where the record is committed to git, by
commit times. **Adopted (decision 7): external timestamping
(RFC 3161) is out of the base programme** — a documented option
for orgs whose regulatory posture needs third-party time.

### 4.6 Verification — `lint/verify_signature.py` (INV-023 tooling)

**Status: EXISTS** (landed with this document). Inputs: the
artifact (or set), the registry at a stated commit (verification
is always *against a named registry state*), and optionally the
expected parent artifact for lineage-position checks.

Procedure, in order:

1. Recompute the content hash from the bytes. Differs from the
   stored `lineage.hash` → **FAIL: hash-mismatch**.
2. Rebuild the section 2.4 input. No signature object or
   `signer_key_id` → **FAIL: unsigned** (a `signed_by` string
   alone is not a signature — the pre-programme state's verdict,
   stated plainly).
3. Resolve `signer_key_id` in the registry. The signer principal
   has **no registered signing key at all** → **FAIL:
   no-signing-key** (the account cannot sign; the gate fails
   closed with this named reason — David's ruling, 2026-12-04).
   The principal has registered keys but not this one → **FAIL:
   unknown-key**. Key class does not match the purpose (e.g. a
   coordinator key on a `gate` signature) → **FAIL: wrong-class**.
4. Verify the OpenPGP signature with **stock gpg**: import the
   registered armored public key into a throwaway GNUPGHOME,
   `gpg --verify` the detached signature over the rebuilt input,
   and require gpg's VALIDSIG fingerprint to equal the registered
   fingerprint (and the signature object's `fingerprint` field to
   match it) → any failure is **FAIL: bad-signature**.
5. Validity windows: signing time within the key's validity and,
   for agent keys, the delegation verified (coordinator signature
   over the delegation record, track match, window) → **FAIL:
   expired / revoked / undelegated / scope-mismatch**, as
   applicable. Compromise-window signatures return **WARN-FLAG:
   signed-under-later-revoked-key**, a distinct verdict, neither
   pass nor fail.
6. Lineage position (when a parent is supplied): the claimed
   `upstream_hash` must equal the parent's recomputed hash →
   **FAIL: replay/lineage**.

Outputs: a structured verdict per artifact — `{artifact, verdict:
PASS | FAIL | WARN-FLAG, reason, key_id, registry_commit}` — and
an aggregate exit code (0 = all pass, 1 = any FAIL or WARN-FLAG,
2 = usage error, 3 = internal error, following `compute_hash.py`'s
convention). WARN-FLAG does not pass a gate by itself; it routes
to a human disposition recorded in the track.

**Failure behaviour — the load-bearing rule:** a failed
verification is a **blocker return** under dispatch protocol
section 3.5 — immediate, signed, naming the failed artifact, the
failure class, and what would unblock it — **never a warning that
proceeds**. A gate whose verifier is down is a closed gate, not
an open one.

**Conformance fixtures:** `tests/test_verify_signature.py`
implements the planted-variant set test-first (INV-060–062), with
throwaway GPG fixture keys generated per run into a temporary
GNUPGHOME (fixture-scoped test keys only, never registered as
real): valid gate/validation/delegated-agent signatures PASS;
one-byte tamper → hash-mismatch; missing signature → unsigned;
signer with no registered key → no-signing-key; unregistered key
for a known signer → unknown-key; coordinator key on a gate
purpose → wrong-class; corrupted signature, and a signature made
by the wrong key → bad-signature; missing or forged delegation →
undelegated; expired delegation and expired key → expired;
delegation for another track → scope-mismatch; post-revocation
signature → revoked; compromise-window signature → WARN-FLAG;
re-parented artifact → replay/lineage. A verifier that has never
been seen to fail on the planted set is not evidence (INV-062
applied to the verifier itself).

---

## 5. Encryption in briefs (adopted decision 4)

**Per-brief, decided by the brief's author and recorded in the
brief**: a `confidentiality` field naming the recipient set (by
registered encryption keys), or `record` for in-the-clear.
Default-on was rejected: it pushes material out of the readable
record and multiplies key handling; per-brief keeps the record
whole except where a human judged otherwise — and that judgment
is itself recorded. (The brief schema field is a follow-up,
section 7; the rule is adopted now.)

---

## 6. The nine adopted decisions (David, 2026-12-04)

**Amendment (David's ruling, 2026-12-04 10:27 ET):** the signing
standard is OpenPGP/GPG with keys generated in users' account
settings (sections 2.1, 3.2). Decision 1 below is superseded by
that ruling, as noted in place; decision 6 is clarified in place
(it always concerned file encryption, not signing). The other
seven decisions stand as adopted.

1. ~~Hardware keys **mandatory for gate-key holders**, recommended
   for attestation-only contributors (section 3.2).~~
   **Superseded (2026-12-04 10:27 ET):** GPG keys generated in
   the user's settings are the standard for all holders, gate
   holders included; hardware-token storage of the GPG key is
   supported and encouraged, not mandatory and not a ceremony
   (section 3.2, as amended).
2. Coordinator key's vault home: **the installation's existing
   secure credential vault**, named explicitly in the adoption
   record (section 3.3).
3. Agent delegation window default: **24 hours**, renewable only
   by a new signed delegation (section 3.4).
4. Brief encryption: **per-brief**, recorded in the brief
   (section 5).
5. Registry home: **per-org** — the framework defines the format;
   each adopting org keeps its registry in its own repo
   (section 3.5).
6. File encryption: **age standard, OpenPGP substitution
   permitted** where already enforced (section 2.3). (Encryption
   only — signing is OpenPGP by the 2026-12-04 10:27 ET ruling,
   section 2.1.)
7. RFC 3161 external timestamping: **out of the base programme**,
   documented option (section 4.5).
8. Bootstrap signer: **the adopter's own key + out-of-band
   fingerprint confirmation, recorded as a bootstrap entry**
   (section 3.5).
9. INV-023 phase-in: **born-signed dispatches first** (registry +
   coordinator/agent signing), human gate signing second,
   **no retro-verification of history** — old artifacts stay as
   they are: claims, honestly labelled, per the dispatch
   protocol's no-retroactive-signing clause (section 7).

---

## 7. What exists, what remains (honest status)

**Exists with this adoption:**

- This programme document (canonical spec), including the
  2026-12-04 10:27 ET GPG amendment.
- The lineage `signature` object (OpenPGP form: armored detached
  signature + signer fingerprint) and `signer_key_id` in
  `schemas/common.schema.json` and all five artifact schemas.
- The registry format: `schemas/key_registry.schema.json` (armored
  public keys + OpenPGP fingerprints) plus the empty example at
  `registry/example-registry.yaml`.
- `lint/verify_signature.py` implementing section 4.6 with stock
  `gpg` (throwaway GNUPGHOME, VALIDSIG fingerprint check, the
  `no-signing-key` failure class), and the planted-variant
  conformance suite (`tests/test_verify_signature.py`,
  `tests/test_signature_schema.py`) over throwaway GPG fixture
  keys. The superseded pure-Python Ed25519 module
  (`lint/ed25519_pure.py`) is retained for the record; nothing
  verifies through it.
- The package signing service (`src/cheddar/signing.py`, with
  `src/cheddar/signing_adapter.py` for the §9.1 loop) migrated to
  this standard on 2026-12-04 under David's ruling of 2026-12-04
  17:57 ET ("No building your own crypto tool, use gpg"),
  reaffirming the 10:27 ET ruling above: the service previously
  signed and verified through `lint/ed25519_pure.py`; it now
  shells out to stock `gpg` only (throwaway GNUPGHOME, armored
  keys, VALIDSIG fingerprint checked against the registered
  fingerprint), records carry `algorithm: "openpgp"` plus the
  signer's fingerprint, and pre-standard Ed25519-labelled records
  are refused at verification. The interop property is tested in
  both directions in `tests/test_signing_service.py` (service
  signatures verify with stock gpg alone; stock-gpg signatures
  verify through the service). Nothing under `src/` imports
  `lint/ed25519_pure.py`.

**Remaining — `[PLANNED]`, named as follow-ups, not claimed:**

- **In-settings key generation flow.** The account-settings flow
  (site-side) that generates a user's GPG signing key client-side
  and registers the armored public key + fingerprint, with the
  out-of-band fingerprint confirmation for gate holders'
  first registration (sections 3.2, 3.5). Until an account has
  completed it, that account cannot sign — verification already
  fails it closed as `no-signing-key`. The coordinator key
  generation into the vault (decision 2) is likewise an
  installation setup step. No real keys were generated by the
  implementation of this programme; the earlier "key ceremonies"
  follow-up is superseded by this flow (David's ruling,
  2026-12-04 10:27 ET).
- **Born-signed dispatch.** Coordinator brief-signing and agent
  delegation issuance wired into the live dispatch flow (phase-in
  order, decision 9); human gate signing second.
- **Registry entry authorizing-signature enforcement** in the
  verifier (the format carries the field; section 3.5's reject
  rule phases in with the registration flow).
- **The brief `confidentiality` field** in
  `automation_brief.schema.json` (section 5's rule is adopted;
  the field is a small schema follow-up).
- **INV-023 enforcement status** stays `[PLANNED]` in
  `docs/invariants.md` until the registration flow and born-signed
  phase-in complete — the tooling reality is recorded there, per
  the meta-invariant, without claiming the enforcement reality.
