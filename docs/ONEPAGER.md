# ZIEDKE — One-Pager

**Zero-Infrastructure Entropy & Dynamic Key Engine**
An original idea by **Gwendalynn Lim** · ziedke.com

---

**The problem.** Every key a system uses begins as randomness the
system imported — from an OS pool seeded who-knows-how, an HSM
appliance, a cloud KMS reached over a network, or a QRNG dongle.
Imported entropy is a dependency, a cost line, a supply chain, and
an interception surface. Virtualised estates make it worse: cloned
VMs and container snapshots can restart from near-identical states.

**The idea.** A local system doing agentic work already creates
something no one else has: the artifacts of its own execution —
timing jitter, scheduler variance, ephemeral state mutations, and
the deviance between planned and actual agent trajectories. ZIEDKE
harvests those byproducts, measures them honestly (Shannon entropy;
conservatively, min-entropy H∞), conditions them through standard
extractors, and ratchets keys continuously: K(t) → K(t+1). The
entropy never crosses a wire, because it never leaves the machine
that made it.

**The pipeline.** Harvest → Condition → Ratchet.
Local artifact windows → SP 800-90B-style health tests (Repetition
Count, Adaptive Proportion) → SHA3-256 + HKDF extraction into seed
S(t) → HKDF ratchet into K(t+1), seeding ML-KEM (FIPS 203) key
formation at the application layer.

**What is proven vs proposed.** Timing-jitter entropy is validated
prior art (CPU Jitter RNG, SP 800-90B-assessed at 1 bit/delta).
The extractor is RFC 5869-verified. What ZIEDKE proposes — and is
running as an open research programme — is the extension to agentic
artifacts and the conditional-min-entropy case H∞(X|Z) against a
remote adversary. The prototype in this repository measures; it
does not certify.

**Why it matters.** Sovereign key formation on hardware you already
own: no dongles, no KMS calls, no entropy supply chain — and a key
state that heals itself with every fresh, unobserved local harvest.

**Status.** Working prototype v0.1 (Python, stdlib only, 10 passing
tests, live measurements in the README). Research programme:
4 angles, ScienceDirect-mapped, in `docs/RESEARCH.md`.

**Contact.** Gwendalynn Lim — gwen@evecount.com — ziedke.com

**The offer (what a salesperson actually sells).** A 90-day proof of
value: Days 1–30, a read-only Shadow Entropy Audit on the client's
own machines, producing a measured SP 800-90B-style entropy report
(production keys untouched); Days 31–60, a sidecar pilot ratcheting
non-critical keys bound to ML-KEM; Days 61–90, a production decision
with a scoped rollout plan — or a clean walk-away, report kept.
Scope and pricing set per estate, in writing, before work begins.
First step: gwen@evecount.com, subject "ZIEDKE — Shadow Entropy Audit".

**The USP — unclaimed territory.** Every entropy vendor competes
over the same three sources: hardware noise, quantum devices,
cloud services. A structured search of the peer-reviewed
literature (ScienceDirect, November 2026, four research angles)
found **no other work on agentic execution artifacts as an entropy
source** — no papers, no products, no competing salesforce. ZIEDKE
is the first flag in that territory: the only entropy source
generated continuously, on the client's own machines, by work
already being done. Permitted claim wording for advisors: "In our
November 2026 search of the peer-reviewed literature, we found no
one else working this source." Not permitted: unqualified
"world-first" claims without the search behind them.
