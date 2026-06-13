# Cognos — you are the stranger. Please try to disprove us.

A system called the Cognos federation makes a strong claim about itself and **refuses to believe its own
claim until someone outside it re-derives it.** That someone is you. We are not asking you to trust us —
we're asking you to recompute, with tools you already have, **no code or key from us**, and tell us (and
the world) what you found — *especially if it's "this doesn't hold."*

## The claim, in one sentence

> A cognitive runtime can be a **generic substrate** where cognition is **one delegated projection**, and a
> UI primitive's *sealed authority* is **content-addressed** — so a tampered seal (one that exceeds the
> render-only ceiling, or **binds** cognition/authority instead of delegating it) is caught **mechanically**:
> it both violates the predicate **and** content-addresses to a different hash. `measurer ≠ declarer`,
> re-derivable from bytes, **with no code or key from us**.

## What you need
`python3` (3.8+). **No `pip`, no accounts, no network to anything of ours, no keys.** The witness is a
self-contained snapshot. The verifier is ~130 lines of stdlib you can read in full first.

## What you run (1 command, ~1 minute)
```bash
python3 verify-cognition-floor.py witnesses/p1-component-seal.json
```
It prints each check and ends with `✅ … RE-DERIVED with standard tools only — no z0 checker trusted.`
**The goalposts (the render-only ceiling Γ_relay, the forbidden authority ports) are hardcoded in the
verifier YOU read — not taken from the witness.** A producer cannot move them by editing the JSON.

## Try to break it (please — a negative result is worth more to us than a green check)
- Edit the witness — change the `component_sha`, add `ComputeVerdict` to `gamma_ceiling`, add `IMintPort`
  to `binds_affordances` — and re-run. It must print `❌` and exit non-zero. If you find an edit that
  **still passes but shouldn't**, that is the finding we most want.
- Recompute the `component_sha` yourself (`sha256` of the sorted-list-canonical `sealed_facts`) and confirm
  it matches — or doesn't.

## What this corner is — and what we deliberately DON'T ship here (honesty)
This bundle is **one corner: COGNITION** — the content-addressed, render-only/cognition-delegated seal. It
is the only corner that is **genuinely re-derivable by you, offline, with zero trust in us.**

We are **deliberately NOT shipping** our "build" and "consequential" corners in this bundle. Our own
adversarial rehearsals (2026-06-04) found that on the path *you* could actually run, those two reduce to
*arithmetic over numbers we wrote* — which is **not** a re-derivation, it's us marking our own homework.
Asking you to "verify" those would be the exact self-attestation this whole project exists to refuse. So we
hold them back until they genuinely re-derive from a public source. **We ship only what you can truly check.**

## What flips the ledger
Our `(G)` ledger — "have we actually earned outside-verifiable trust?" — is **ZERO until a named outsider
(you) publicly re-derives this and attributes the result.** We are structurally unable to flip it ourselves.
A signed/attributed public note from you — "I re-derived corner X on date D; here is what held and what I
could not check" — is the **only** thing that moves it. A "this doesn't hold" is just as valuable.

## How to tell us
Reply wherever you found this, or publish a note (blog / issue / signed statement) and point us to it.
Attributed + public is what counts — not private mail. Thank you for trying to break it.
