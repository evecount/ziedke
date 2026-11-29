# ZIEDKE

**Zero-Infrastructure Entropy & Dynamic Key Engine**

*ziedke.com — an original idea and research project by Gwendalynn Lim*

## The idea in one paragraph

Cryptography normally imports its randomness: from an operating-system
pool, a hardware RNG, an HSM, a cloud KMS, or a quantum RNG service.
ZIEDKE inverts that. A local system running autonomous agents is
already producing a continuous stream of unpredictable byproducts —
execution timing jitter, scheduler variance, ephemeral state
mutations, and the deviance between what an agent planned to do and
what it actually did. Those artifacts exist only inside one local
execution history. Nobody else was there. ZIEDKE asks: **can the
artifacts of local agentic execution be harvested, measured honestly
(Shannon entropy, and conservatively min-entropy), conditioned with
standard extractors, and ratcheted into continuously evolving keys
K(t) → K(t+1) — with no entropy infrastructure at all?**

## Status

Research prototype, v0.1.0. It runs, it measures, it derives keys —
and it is **not production cryptography**. The open question is not
whether the pipeline works (it does, and the extractor is verified
against the RFC 5869 test vectors) but whether the *entropy claim*
survives rigorous non-IID estimation and adversarial modelling. That
is the research programme documented in `docs/RESEARCH.md`.

## What is in this repo

| Path | What it is |
|---|---|
| `src/ziedke/harvest.py` | Harvesting: timing deltas, scheduling deltas, ephemeral state digests |
| `src/ziedke/entropy.py` | Shannon entropy + min-entropy (MCV, SP 800-90B style, 99% bound) |
| `src/ziedke/health.py` | SP 800-90B §4.4 health tests: Repetition Count + Adaptive Proportion |
| `src/ziedke/extractor.py` | Conditioning: SHA3-256 + HKDF (RFC 5869) |
| `src/ziedke/ratchet.py` | Key evolution K(t) → K(t+1) with forward secrecy / post-compromise recovery shape |
| `src/ziedke/cli.py` | `ziedke harvest \| keygen \| ratchet \| selftest` |
| `docs/PREMISE.md` | The beginning premise and counter-thesis |
| `docs/RESEARCH.md` | Four research angles, exact ScienceDirect queries, prior art |
| `docs/ONEPAGER.md` | The one-pager |
| `docs/index.html` | The ziedke.com site (static, GitHub Pages from `docs/`) |
| `tests/` | Unit tests, including the RFC 5869 vector and stuck-source detection |

## Quick start

```sh
pip install -e .
ziedke selftest     # extractor vs RFC 5869 test case 1
ziedke harvest      # one window: entropy estimate + health tests (JSON)
ziedke keygen       # harvest -> condition -> derive a key (demo)
ziedke ratchet --steps 3   # watch K(t) evolve (fingerprints only)
python -m unittest discover -s tests
```

No dependencies beyond the Python 3.10+ standard library.

## First measured window (this machine, a shared cloud VM)

- 512 timing deltas + 512 scheduling deltas, digitised to low bytes
- Shannon entropy ≈ **7.76 bits/byte**; empirical min-entropy ≈ 6.68 bits/byte;
  conservative MCV (99% bound) ≈ 5.82 bits/byte
- SP 800-90B health tests (assessed claim H = 1 bit/sample): **pass**

Read those numbers the honest way: byte-level MCV on digitised deltas
is an *optimistic* estimator for correlated, non-IID data. The
validated CPU-jitter literature assesses the same family of source at
**1 bit per time delta** — which is why the health tests here are run
at H = 1, and why the full SP 800-90B non-IID estimator suite is
research angle 4, not a claim already made.

## Prior art this builds on (and differs from)

- **CPU Jitter RNG / jitterentropy** (Stephan Mueller): execution-time
  jitter as an entropy source, assessed under SP 800-90B at 1 bit per
  delta, SHA3-256 conditioning, RCT/APT health tests, shipped in the
  Linux kernel. ZIEDKE's timing channel is this family. The difference
  ZIEDKE proposes is everything *above* it: agentic trajectory
  deviance and ephemeral state artifacts as additional sources, and
  a continuous key ratchet driven by them.
- **HAVEGE, OS entropy pools**: system-state uncertainty harvesting —
  same instinct, pre-agentic era, no per-agent trajectory signal.
- **NIST SP 800-90B / 90A / 90C**: the measurement and construction
  framework ZIEDKE is evaluated against, not a competitor.
- **ML-KEM (FIPS 203)**: the post-quantum KEM that ZIEDKE-derived
  seeds are intended to feed at the application layer.

## The honest caveats

1. Timing jitter in a VM you do not control may be observable or
   influenceable by a hypervisor-level adversary. Threat model first.
2. Health tests detect a stuck source; they do not prove entropy.
3. An extractor concentrates entropy; it cannot create it.
4. "Unobservable to a remote adversary" is a hypothesis about a
   specific adversary model (see RESEARCH.md, angle 2: conditional
   min-entropy H∞(X|Z)), not a blanket guarantee.

## Origin

ZIEDKE is the sole-authored idea of **Gwendalynn Lim**
(gwen@evecount.com). Domain: ziedke.com. This repository is the
canonical home of the project.

> ZIEDKE is an original, sole-authored project of Gwendalynn Lim and a property of Eve Count.
