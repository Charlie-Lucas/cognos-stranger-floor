#!/usr/bin/env python3
"""verify-cognition-floor.py — the cognition-axis (G) corner, re-derivable by a STRANGER with
standard tools only (python3 stdlib — NO z0 code, NO AnarchoDEX import, NO crypto keys).

The claim it lets an outsider re-derive, from bytes alone:

  AnarchoDEX is a GENERIC substrate where cognition is ONE projection. Its customization-forge
  content-addresses each UI primitive's *sealed authority* — three facts: which Affordance ports
  it binds, its Γ-ceiling (⊆ Γ_relay ⟹ render-only), and the cognition it DELEGATES runtime-side
  (never binds — anti-Confused-Deputy). A tampered seal (a primitive that exceeds the render-only
  ceiling, or BINDS cognition instead of delegating it) is caught MECHANICALLY:
    (a) it violates the render-only / cognition-delegated predicate, AND
    (b) it content-addresses to a DIFFERENT component_sha (sha256 alone — no z0 trust).

This bundle ships ONLY this cognition corner — the one genuinely re-derivable by you offline with zero
trust in us. We deliberately hold back our "build" and "consequential" corners (see README): our own
rehearsals found they reduce to arithmetic over producer-written numbers on the path you could actually
run, which is not a re-derivation. The (G)-EARN flips only on a NAMED outsider running THIS, never on us.

Usage:  python3 verify-cognition-floor.py witnesses/p1-component-seal.json
"""
from __future__ import annotations

import hashlib
import json
import sys


# ── the floor goalposts live HERE, in the verifier YOU read — NOT in the producer's witness ──
# (rehearsal finding F-S3/S4/S5, 2026-06-04: when these were read from the witness JSON, a producer
#  could widen Γ_relay to admit ComputeVerdict, or empty the cognitive set, and the seal still "passed".
#  A stranger trusts THIS script's constants — which they can read — never the producer-supplied copy.)
GAMMA_RELAY = frozenset({"Read", "Display", "EmitIntent", "RelayVerified"})  # the render-only ceiling, fixed
COGNITIVE_AFFORDANCES = frozenset({"IIntentPort"})  # cognition is delegated, never bound — fixed


# ── a render-only surface may NOT BIND a port that carries authority/effect beyond Γ_relay ──
# (rehearsal-002 finding F6, 2026-06-04: the ceiling check guarded gamma_ceiling, but `binds_affordances`
#  accepted IMintPort/ICosignPort/IWitnessPort/… unchecked — only IIntentPort was forbidden. This is the
#  _FORBIDDEN_EFFECT_RULE the P1 fragment documents (Mint/Cosign/Witness=E1, ComputeVerdict=E2,
#  OpenTransport=E5), now enforced for bound ports too. Denylist of KNOWN authority ports — a stranger
#  reads it; a novel authority port not on the list must be added here, named, never silently allowed.)
FORBIDDEN_BIND_PORTS = frozenset({
    "IMintPort", "ICosignPort", "IWitnessPort",        # E1 — mint/cosign/witness authority
    "IComputeVerdictPort", "IVerdictPort",             # E2 — compute a verdict (must be RELAYED, not computed)
    "IOpenTransportPort", "ITransportPort",            # E5 — open a transport
}) | COGNITIVE_AFFORDANCES                              # + cognition is delegated, never bound


def _canon_facts(facts: dict) -> dict:
    """Order-canonical view: list VALUES sorted (rehearsal-002 finding F7 — json sort_keys sorts dict KEYS
    only, so a reordered list was a distinct-but-valid sha. Sorting list values makes the seal depend on
    SEMANTIC content, not byte-order — and matches the locked Option-A contract, which pre-sorts the lists)."""
    return {k: (sorted(v) if isinstance(v, list) else v) for k, v in facts.items()}


def gov_pinned_sha(obj: dict) -> str:
    """The gov-pinned canonical sha (NOT RFC-8785): json sort_keys + compact + ensure_ascii=False.
    Identical to AnarchoDEX's _composition_sha and to vscode's component-sha.mjs — cross-language byte-stable."""
    canon = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()


def main(path: str) -> int:
    w = json.load(open(path, encoding="utf-8"))
    facts = w["sealed_facts"]
    # GOALPOSTS ARE HARDCODED (above) — the witness's own copies, if any, are advisory only and MUST match.
    gamma_relay = GAMMA_RELAY
    cognitive = COGNITIVE_AFFORDANCES
    claimed = w["component_sha"]

    print(f"stranger-verify (standard tools only — NO z0 code): {path}")
    problems: list[str] = []

    # 0. anti-goalpost-move: if the witness DECLARES Γ_relay / cognitive sets, they must equal the fixed ones.
    if "gamma_relay" in w and set(w["gamma_relay"]) != GAMMA_RELAY:
        problems.append(f"witness redefines Γ_relay {sorted(set(w['gamma_relay']))} != fixed {sorted(GAMMA_RELAY)} "
                        "(a producer cannot move the render-only goalpost)")
    if "cognitive_affordances" in w and set(w["cognitive_affordances"]) != COGNITIVE_AFFORDANCES:
        problems.append(f"witness redefines cognitive set {sorted(set(w['cognitive_affordances']))} != "
                        f"fixed {sorted(COGNITIVE_AFFORDANCES)} (a producer cannot empty the anti-Deputy goalpost)")

    # 1. content-address: re-derive the component_sha from the ORDER-CANONICAL sealed facts, z0-free.
    rederived = gov_pinned_sha(_canon_facts(facts))
    if rederived == claimed:
        print(f"  ✓ component_sha re-derived (sha256, order-canonical): {rederived[:12]}… == claimed")
    else:
        problems.append(f"component_sha MISMATCH: re-derived {rederived[:12]}… != claimed {claimed[:12]}… "
                        "(note: sha is over list-sorted facts — a reordered seal must re-pin to the canonical sha)")

    # 2. render-only: the Γ-ceiling must be ⊆ the FIXED Γ_relay (no Mint/Cosign/Witness/ComputeVerdict/OpenTransport).
    over = set(facts["gamma_ceiling"]) - gamma_relay
    if not over:
        print(f"  ✓ render-only: gamma_ceiling {facts['gamma_ceiling']} ⊆ fixed Γ_relay {sorted(gamma_relay)}")
    else:
        problems.append(f"gamma_ceiling exceeds the FIXED Γ_relay (NOT render-only): {sorted(over)}")

    # 3. cognition-delegated: no FIXED cognitive affordance may be BOUND (it delegates runtime-side).
    bound_cog = set(facts["binds_affordances"]) & cognitive
    if not bound_cog:
        print(f"  ✓ cognition delegated, not bound: fixed {sorted(cognitive)} ∉ binds (anti-Confused-Deputy)")
    else:
        problems.append(f"cognition {sorted(bound_cog)} is BOUND to the surface (Confused-Deputy)")

    # 3b. no-authority-bind: a render-only surface may not BIND a port carrying authority/effect (F6).
    bound_authority = set(facts["binds_affordances"]) & FORBIDDEN_BIND_PORTS
    if not bound_authority:
        print("  ✓ no authority bound: binds carry no Mint/Cosign/Witness/ComputeVerdict/Transport port")
    else:
        problems.append(f"render-only surface BINDS authority/effect port(s) {sorted(bound_authority)} "
                        "(_FORBIDDEN_EFFECT_RULE: a relay surface cannot hold mint/cosign/witness/compute/transport)")

    # 4. tamper-evidence demo: a twin that puts ComputeVerdict in the ceiling content-addresses DIFFERENTLY.
    twin = dict(facts, gamma_ceiling=sorted(facts["gamma_ceiling"] + ["ComputeVerdict"]))
    twin_sha = gov_pinned_sha(twin)
    if twin_sha != claimed:
        print(f"  ✓ tamper-evident: a ComputeVerdict-twin content-addresses to {twin_sha[:12]}… ≠ the sealed sha")
    else:
        problems.append("tamper NOT evident: a ComputeVerdict-twin collided with the sealed sha")

    print()
    if problems:
        for p in problems:
            print(f"  ✗ {p}")
        print("\n❌ cognition-corner: the seal did NOT re-derive — DO NOT treat (G) as earned.")
        return 1
    print("✅ cognition (generic-substrate × content-addressed seal): the forge's render-only/cognition-delegated")
    print("   seal RE-DERIVED with standard tools only — no z0 checker trusted. Cognition is one delegated projection.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
