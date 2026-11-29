# ZIEDKE — Research Programme

Four angles, with the exact ScienceDirect queries to run under the
author's institutional access, the journals to filter by, and what
each angle must extract. Foundational (non-ScienceDirect) references
are listed at the end; they are open and load-bearing.

## Angle 1 — Non-deterministic system & behavioural entropy sources

**Gap:** rigorous min-entropy bounds for biased execution jitter and
agentic trajectory deviance, under varying load and thermal state.

**Journals:** Journal of Information Security and Applications;
Computers & Security

**ScienceDirect query:**
```
"min-entropy" AND ("system events" OR "execution jitter" OR "OS entropy") AND "key generation"
"behavioral biometrics" AND "Shannon entropy" AND "cryptographic key"
```

**Extract:** proven bounds converting non-uniform local jitter /
interaction traces into quantifiable H∞; failure modes (VM exits,
timer coarsening, frequency scaling) that collapse the claim.

## Angle 2 — Randomness extractors & privacy amplification

**Gap:** extractor guarantees when the adversary holds partial side
information Z about the local execution (network timings, observable
outputs). Formally: show Ext(X, S) stays ε-close to uniform whenever
H∞(X|Z) ≥ k.

**Journals:** Information Sciences; Information Processing Letters

**ScienceDirect query:**
```
"Leftover Hash Lemma" AND "min-entropy" AND "key derivation"
"randomness extractor" AND "conditional min-entropy" AND "side information"
```

**Extract:** Leftover Hash Lemma parameters, seeded vs seedless
extractors for weak sources, leakage-resilient constructions.

## Angle 3 — Adaptive / entropy-driven key evolution K(t)

**Gap:** key ratchets triggered by measured entropy events rather
than clocks or message counts, bound to ML-KEM key generation;
post-compromise recovery timelines under continuous reseeding.

**Journals:** Journal of Information Security and Applications;
Future Generation Computer Systems

**ScienceDirect query:**
```
"adaptive entropy" AND "cryptographic agility" AND "key rotation"
"entropy" AND "post-quantum" AND "key" (filter: Journal of Information Security and Applications)
```

**Extract:** ratchet constructions with PCS proofs, adaptive lattice
parameter sizing, benchmarks against static DRBG reseeding (SP 800-90A).

## Angle 4 — NIST SP 800-90B health tests & statistical auditing

**Gap:** the full non-IID estimator suite (MCV, collision, Markov,
compression, t-tuple, LRS, predictors) applied to streaming agentic
artifact data; online RCT/APT behaviour at sub-second windows.

**Journals:** Computer Standards & Interfaces; Microprocessors and
Microsystems (and the NIST ESV public-use documents, below)

**ScienceDirect query:**
```
"NIST SP 800-90B" AND "min-entropy" AND "non-IID"
"online entropy estimation" AND "compression test" AND "seed"
```

**Extract:** estimator parameters for non-IID sources, restart-test
requirements, health-test cutoff derivations.

## Prior art & foundational references (open)

1. Shannon, C. E. (1948). *A Mathematical Theory of Communication.*
   — H(X) itself. Overview: Wikipedia, "Entropy (information theory)".
2. Turan, M. S. et al. (2018). *NIST SP 800-90B: Recommendation for
   the Entropy Sources Used for Random Bit Generation.* — the
   measurement framework: noise source / health tests / conditioning.
3. Mueller, S. *CPU Jitter RNG (jitterentropy)* and its SP 800-90B
   public-use assessments (e.g. Kernel CPU Time Jitter RNG v3.4.0,
   NIST ESV E243): a non-physical jitter source assessed at
   H = 1 bit per time delta, 320 deltas → SHA3-256 conditioning →
   256 bits of full-entropy output, RCT (SP 800-90B §4.4.1) and APT
   (§4.4.2) as continuous health tests. **This is ZIEDKE's closest
   validated relative — for the timing channel only.**
4. Krawczyk, H. & Eronen, P. (2010). *RFC 5869: HKDF.* — the
   extractor/KDF used in the prototype (verified vs its test vectors).
5. NIST (2024). *FIPS 203: Module-Lattice-Based Key-Encapsulation
   Mechanism Standard (ML-KEM).* — the post-quantum binding target.
6. Dodis, Y. et al. — work on randomness extraction and the Leftover
   Hash Lemma under side information (angle 2's theoretical base).
7. Lerner, S. et al. / HAVEGE (2001) — system-state uncertainty as
   entropy: the pre-agentic ancestor of the harvesting instinct.

## Method note

ScienceDirect pulls happen under the author's own institutional
access; abstracts/equations found there are synthesised into this
programme with citation, never copied wholesale. Each angle closes
with a one-page synthesis appended to this file before it is allowed
to change the prototype's claims.

## Literature synthesis — ScienceDirect session, 30 Nov 2026

Run under the author's SIT institutional access ("Brought to you by:
Singapore Institute of Technology", full-text access confirmed).
Abstracts and article pages only; nothing purchased or downloaded.

**Headline finding — the gap is real.** Across all four angles, no
paper studies execution jitter or OS/system-event entropy for key
generation. Search 1 ("min-entropy" AND jitter/system-events AND
"key generation") returned exactly 2 papers, both quantum-RNG
hardware papers matching on other terms (Singh et al., Optik 2026,
10.1016/j.ijleo.2026.172874; Blanco-Romero et al., Computer Networks
2024, 10.1016/j.comnet.2024.110877 — a QRNG wired into OpenSSL/TLS,
useful only as an integration precedent). The absence is the
opportunity and the burden: ZIEDKE's core source is unclaimed in
the Elsevier literature, and unproven there too.

**The warning to design around — Shepherd & Hurley (2025),**
"Entropy collapse in mobile sensors", Journal of Information
Security and Applications 95:104272 (10.1016/j.jisa.2025.104272).
Across four datasets, single sensors yield only 3.4–4.5 bits of
min-entropy while Shannon entropy reads several times higher
(~75% Shannon→min-entropy collapse), and combining up to 22
modalities plateaus at 8.1–23.9 bits of min-entropy (~1–2 bits per
added modality). Direct consequence for ZIEDKE: combining timing,
scheduling and state artifacts will NOT add entropy linearly;
sources must be budgeted by measured min-entropy with redundancy
discounted, exactly as the prototype's conservative MCV reporting
already insists.

**Evaluation artefacts to reuse:**
- Ni et al. (2024), Microelectronics Journal 151:106363
  (10.1016/j.mejo.2024.106363) — a full SP 800-90B non-IID estimator
  spread (MCV 0.995552, Collision 0.933911, Markov 0.997028,
  Compression 1, t-Tuple 0.943346, LRS 0.97008, …) as the reference
  format for ZIEDKE's own evaluation runs.
- He et al. (2026), Integration 109:102720
  (10.1016/j.vlsi.2026.102720) — closed-form bias/correlation →
  min-entropy mapping plus online health-test design; the model
  shape to adapt for artifact streams.
- Melalkia et al. (2026), Optics Communications 616:133299
  (10.1016/j.optcom.2026.133299) — conditional min-entropy under
  classical-noise side information, quantified (92.48% extractable
  at 0 dB QCNR): angle 2's framing, albeit for a quantum source.

**Extractor constructions for weak, noisy sources (angle 2):**
- Lai et al. (2021), "Lossless fuzzy extractor enabled secure
  authentication using low entropy noisy sources", JISA 58:102695
  (10.1016/j.jisa.2020.102695) — the closest analogue: usable keys
  from weak behavioural/noisy sources, no helper data.
- Zhou, Liu & Cui (2023), "Computational fuzzy extractor from LWE",
  Theoretical Computer Science 945:113681
  (10.1016/j.tcs.2022.12.031) — extracts nearly all source entropy,
  linear error-correction rate; the post-quantum-flavoured option.
- Jia et al. (2024), TCS 994:114481, and Lin et al. (2024),
  TCS 999:114553 — (Module-)LWE hardness from seeds with min-entropy
  ≥ n − o(n), via a generalised leftover hash lemma over rings: a
  concrete floor to compare ZIEDKE seed budgets against.

**Adaptive key evolution precedent (angle 3):** Kaiym et al.
(2025), Procedia Computer Science 272:475–482
(10.1016/j.procs.2025.10.234) — entropy-monitored adaptive key
generation with a Kalman filter predicting entropy-state
transitions, aligned to SP 800-90A/B. Crude venue, directly
relevant mechanism: a candidate upgrade path for the ratchet's
advance policy (entropy-triggered, not clock-triggered).

**Context-dependence caution:** Švarcmajer et al. (2026), Array
31:101166 — local sensor entropy "fingerprints" separate strongly
by regime (Cohen's d = 3.0), so artifact entropy must be estimated
per workload regime, never assumed stationary. The audit package
already reports per machine, per workload; this is why.
