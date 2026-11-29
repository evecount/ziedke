# ZIEDKE — Beginning Premise & Research Angles

**Agentic Artifact Entropy: the creation of artifacts as entropy for
the use of key formation by unique local systems**

Author and originator: **Gwendalynn Lim**
Project: ZIEDKE — Zero-Infrastructure Entropy & Dynamic Key Engine
Home: ziedke.com · github.com/evecount/ziedke
Status: premise and research programme, with a working prototype

---

## 1. Beginning premise

Standard cryptography treats randomness as an input to be supplied:
an OS pool, a hardware RNG, an HSM, a cloud KMS, a QRNG appliance.
Each of those is a dependency, a cost, a supply chain, and — for
anything reached over a network — an observation point.

The premise of ZIEDKE is the inversion:

> **A unique local system, in the act of doing agentic work, creates
> artifacts that no other system in the world possesses. Those
> artifacts are a candidate entropy source, and key formation can be
> built on them directly.**

When a local agent executes — planning, calling tools, waiting on
I/O, recovering from surprises — it produces byproducts that are
never transmitted and never logged in full:

- **Trajectory deviance Δβ(t):** the delta between the execution path
  a deterministic policy predicts and the path actually taken —
  branch choices, retries, tool latencies, human-in-the-loop detours.
- **Timing micro-jitter:** nanosecond variation in execution, memory
  access, interrupt handling and scheduler behaviour.
- **Ephemeral state artifacts:** transient memory layouts, intermediate
  representations, unlogged micro-decisions — created, used, gone.

An adversary who was not inside that exact local state history
cannot replay it. That is the whole bet: **locality is the entropy.**

## 2. The measurement discipline

Raw agentic artifacts are biased and correlated, so they are never
used as keys directly. Two quantities govern everything:

- Shannon entropy:  H(X) = −Σᵢ P(xᵢ) log₂ P(xᵢ)
  — the average information density of a window of artifacts.
- Min-entropy:  H∞(X) = −log₂( maxᵢ P(xᵢ) )
  — the conservative bound set by the single most likely outcome.
  Keys are budgeted against min-entropy, and against its conditional
  form H∞(X|Z) when an adversary holds side information Z.

## 3. Architecture: Harvest → Condition → Ratchet

1. **Harvest.** A lightweight local collector samples the three
   artifact families above into windows of raw samples.
2. **Condition.** Windows pass NIST SP 800-90B-style online health
   tests (Repetition Count, Adaptive Proportion). Passing windows are
   distilled by a randomness extractor (SHA3-256 conditioning, then
   HKDF; Leftover Hash Lemma bounds apply: output length
   k ≤ H∞(X) − 2 log₂(1/ε)) into a uniform seed S(t).
3. **Ratchet.** The seed folds into the key state:
   K(t+1) = HKDF-Expand( K(t), S(t) ∥ "ZIEDKE-RATCHET-v1" ),
   giving forward secrecy and post-compromise recovery shape.
   At the application layer, K(t) seeds post-quantum key formation
   (ML-KEM / FIPS 203) — ZIEDKE supplies sovereign seed material;
   it does not replace the KEM.

Zero-transmission property: the entropy source is a private local
history, so there is no entropy traffic to intercept, no external
service to compromise, and no seed ever crosses a wire.

## 4. Why this is not the academic QEC playbook

The academic quantum playbook eliminates noise, proves determinism,
and runs on shared, expensive, remote hardware whose every circuit
is published. ZIEDKE runs in the opposite direction: it treats
irreducible local variance — the thing the other paradigm spends
billions suppressing — as the resource, on hardware the user already
owns, with nothing to publish and nothing to request credits for.

## 5. Research angles

Four angles, detailed with exact search queries in `RESEARCH.md`:

1. **Non-deterministic system & behavioural entropy sources** —
   provable min-entropy bounds for execution jitter and agentic
   deviance. (Journal of Information Security and Applications;
   Computers & Security)
2. **Extractors & conditional min-entropy** — Leftover Hash Lemma
   under adversary side information Z. (Information Sciences)
3. **Adaptive, entropy-driven key evolution** — ratcheting K(t)
   bound to post-quantum KEMs. (Future Generation Computer Systems)
4. **Online non-IID estimation & health auditing** — SP 800-90B
   estimators and health tests adapted to streaming agentic
   artifact sources. (Computer Standards & Interfaces)

## 6. Applications (the originator's own ecosystem first)

- **Self-securing local agents:** a personal on-device assistant
  (e.g. UNITY OS / Jellobean, the originator's own systems) whose
  own execution exhaust continuously re-seeds the encryption of its
  local memory and workspace.
- **Blind-parity / zero-share systems:** local, uncorrelated seeds
  for blinding transformations without central seed synchronisation.
- **Sovereign workstations and edge nodes:** key formation on
  machines that must not depend on cloud KMS availability or trust.

## 7. What would prove it, what would kill it

Proves it: the full SP 800-90B non-IID estimator suite sustaining a
defensible per-sample min-entropy claim on agentic artifact streams
across machines and loads; a conditional-min-entropy analysis
showing H∞(X|Z) stays high for realistic remote side information Z.

Kills it: a demonstrated predictor — given everything a remote
adversary can actually observe, forecast the artifact stream well
enough to collapse H∞(X|Z). That experiment is invited; it is
research angle 2, and the project would rather know.

## Scope note: the key-formation layer

ZIEDKE is deliberately positioned below the PQC-versus-QKD
debate. Both families form keys, and both consume entropy at
formation time: PQC at software key generation, QKD at basis
selection, privacy amplification and channel authentication,
hybrids at both. A local, measured entropy source for key
formation is therefore compatible with any quantum system an
estate eventually standardises on, which is precisely why the
work is framed around key formation rather than around any
single algorithm or device.
