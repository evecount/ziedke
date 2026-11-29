# ZIEDKE — Business Plan (Angel Round)

**ZIEDKE — Zero-Infrastructure Entropy & Dynamic Key Engine**
An original project by Gwendalynn Lim · gwen@evecount.com · ziedke.com
Version: November 2026 · Status: pre-seed / angel · Location: Singapore

*This plan states plainly what is proven, what is measured, and
what is hypothesis. That discipline is deliberate: it is the same
claims discipline our certified advisors are examined on, and it
is what makes the opportunity legible to a technical investor.*

---

## 1. Executive summary

Every cryptographic key in the world begins as randomness, and
almost all of that randomness is bought from one of three crowded
sources: hardware noise devices, quantum random number generators,
or cloud key services. ZIEDKE opens the fourth source — the
entropy that local machines and AI agents already generate as a
byproduct of working: execution timing jitter, scheduling
variance, ephemeral state, and trajectory deviance of agentic
systems — and turns it into continuously ratcheting key material
bound to post-quantum standards (ML-KEM, FIPS 203).

A structured search of the peer-reviewed literature (ScienceDirect,
November 2026, four research angles) found **no one else working
this source**: no papers, no products, no competing salesforce.
That gap is the opportunity. ZIEDKE is sold the way insurance is
sold — by certified advisors offering fixed closing packages,
monthly care retainers, and hands-on workshops — to clients whose
own engineers are trained to maintain it. Nobody gets replaced;
estates get measured, then protected.

Positioning note: ZIEDKE sits at the key-formation layer,
below the PQC-versus-QKD contest — both families form keys
and consume entropy at formation, so the market does not
shrink whichever way the quantum standards argument settles.

What exists today: a working open prototype with reproducible
measurements, a published research synthesis documenting the gap,
a live advisory storefront (ziedke.com), a defined certification
ladder, and a workshop product priced and packaged for public
sale. What this round buys: the first paid cohorts, the first
estate audits, and the evidence base that turns a literature gap
into a market position.

## 2. The problem

1. **Keys are only as good as their randomness, and almost nobody
   measures theirs.** Estates inherit entropy from hypervisors,
   cloud images and vendor defaults. Cloned images and snapshot
   restores can silently reuse randomness across machines.
2. **Harvest-now-decrypt-later is a present-tense risk.** Traffic
   recorded today is decrypted when quantum capability matures;
   post-quantum migration deadlines are arriving via regulators
   and procurement, not preference.
3. **PQC migration is on every roadmap and in nobody's sprint.**
   Engineering teams lack hands-on post-quantum experience, and
   employers are not providing it — a talent gap that is also a
   sales channel (Section 6).
4. **Incumbent answers rent trust.** Cloud KMS and hardware RNG
   concentrate the most sensitive material in computing into
   third parties whose roadmaps the client does not control.

## 3. The product

**Technology (working prototype, v0.1, open repository).**
Harvesters collect timing, scheduling and ephemeral-state
artifacts; entropy is estimated with SP 800-90B method (min-entropy
budgeting, Repetition Count and Adaptive Proportion health tests);
conditioning is SHA3-256 + HKDF (RFC 5869, test-vector verified);
a ratchet evolves key state K(t) → K(t+1) continuously; output
seeds ML-KEM key formation. First measured window on commodity
hardware: conservative min-entropy ≈ 5.8 bits/byte at a 99%
confidence bound. Timing-jitter entropy itself is validated prior
art (jitterentropy, SP 800-90B-assessed); the agentic-artifact
extension is our research hypothesis, being measured in the open.

**Commercial products (the packages advisors sell).**

| Product | Shape | Role |
|---|---|---|
| Workshop | 2 days, S$450/participant, teams of 2–3, food included | Entry product; engineers ask their bosses for it |
| Shadow Entropy Audit | 30 days, read-only, written SP 800-90B-style report | The measurement every later sale stands on |
| Sidecar Pilot | 60 days, parallel to incumbent, head-to-head | Proof inside one estate |
| Production Rollout | Estate-wide deployment | The platform sale |
| Care retainers | Monthly: Essential / Plus / Estate | Recurring revenue; client's own engineers maintain, ZIEDKE governs |
| Certification | ZCP → ZCA → ZSA exams and cohort training | The advisor salesforce and client-side operators |

## 4. The USP: unclaimed territory

Every competitor sells one of three sources with decades of
papers, patents and marketing behind it. Our November 2026
literature search found the fourth source unworked. The certified
claim, used verbatim across the site and sales materials: *"In
our November 2026 search of the peer-reviewed literature, we
found no one else working this source."* The search is re-run
every certification cycle; the position is maintained like a
trademark, with evidence. First-mover advantage here is not a
slogan — it is a dated, documented, reproducible search result,
plus the only working prototype and the only certification
ecosystem pointed at this source.

## 5. Market

We size bottom-up rather than borrowing a TAM headline:

- **Workshops:** Singapore engineering teams number in the
  thousands; a single 18-seat cohort grosses ~S$8,100 at list
  price, requires no client procurement cycle, and is repeatable
  monthly. The wedge product.
- **Audits and pilots:** every enterprise running AI workloads or
  facing PQC procurement questions is a candidate estate; audits
  are priced per estate in writing and convert to pilots on
  measured evidence.
- **Retainers:** Care plans convert one-off projects into monthly
  recurring revenue with step-up paths (Essential → Plus → Estate)
  as estates grow.
- **Certification:** exam and training fees from advisors and
  client engineers; every certified client engineer deepens the
  installed base.
- **Expansion:** the client classes are defined (CTO, CISO,
  platform lead, founder, regulated firm, local AI builder) and
  none of them is Singapore-specific. The literature position is
  global from day one.

## 6. Go-to-market

1. **Engineers are the channel.** Post-quantum experience is
   career currency employers are not providing. The workshop is
   priced so a manager can approve it without a committee, and
   our outreach pack leads with a ready-to-send letter an
   engineer uses to ask their own boss. Champions inside estates
   pull audits and pilots behind them.
2. **Certified advisors are the salesforce.** Recruited and
   trained like financial planners, examined before they may
   sell (ZCP sells audits; ZCA sells pilots; ZSA sells rollouts),
   paid on closed packages. Claims discipline is examined and
   revocable — the salesforce cannot overclaim the science.
3. **Insurance framing throughout.** Protection language, care
   retainers, no-one-gets-fired positioning: client engineers are
   trained and certified by ZIEDKE and credited in its reports.
   We sell alongside engineering teams, never against them.
4. **Evidence before pitch.** Every engagement begins read-only
   and measured. The audit report is the sales asset; procurement
   teams and founders reuse it as security-review evidence.

## 6b. Strategic partnerships for distribution

ZIEDKE does not need to build every channel itself. The model is
designed to be distributed — packages a partner can carry the way
brokers carry insurance lines. All entries below are **targets,
not signed partners**; the status column says so, and the site
describes partner classes only, naming nobody until a signature
exists.

| Partner class | Named targets (status: target) | Distribution role | They get | ZIEDKE gets | First move |
|---|---|---|---|---|---|
| Cloud marketplaces | AWS Marketplace, Google Cloud Marketplace, Microsoft Azure Marketplace | Listing and procurement channel for audits and pilots | A differentiated PQC listing in a crowded catalogue | Enterprise procurement without enterprise sales cycles | List the Audit once the first two paid audits complete |
| Continuing-education & training providers | University continuing-ed units (NTU PaCE class), polytechnic and private training providers | Workshop delivery at their venues, to their alumni and corporate clients | A flagship PQC workshop nobody else offers | Filled cohorts without venue or marketing cost | Offer the 2-day workshop as a guest flagship course |
| Cyber insurers & brokers | Regional cyber insurance brokers and underwriters | Audits distributed as risk-reduction for insured estates | Measurable client risk reduction; a PQC story for renewals | Warm entry into regulated, insured estates | Pilot: audit offered alongside one broker's renewal cycle |
| MSSPs & security consultancies | Singapore and regional managed security providers and boutique consultancies | Resell audits and pilots inside existing client contracts | A product line their competitors cannot source | Delivery reach and recurring estate access | White-label measurement workshop for their senior engineers |
| Accelerators & venture programmes | MVP/VC programmes and founder accelerators in Singapore | Portfolio-wide workshop and audit offers | A security-review edge for their founders' enterprise deals | Cohorts of startups at exactly the questionnaire pain point | Founder-class workshop (E5) run inside one programme |
| Professional bodies | Singapore Computer Society, ISACA / ISC2 chapter class | Certification credibility, CPE-bearing workshops, member distribution | Member value in the PQC transition | Trust transfer and a certified-community funnel | Propose ZCP as a recognised CPE activity |
| Founder & engineer communities | AI DEVs Builders & Startups community, university developer clubs | Top-of-funnel: talks, demo days, workshop seats | Genuinely new technical content, not vendor theatre | The engineer champions who carry the Ask letter | Community-first free taster session, seats to public cohort |
| Platform & OEM vendors (later stage) | Hypervisor, endpoint and agent-platform vendors | Embedding: ZIEDKE measurement inside their consoles | An entropy story for their platform | Distribution at platform scale | Approach only after the measurement corpus v1 exists |

Partnership principle, mirroring the advisor rules: a partner
carries only what it can describe honestly. Every distribution
agreement ships with the certified claims wording, and the
unclaimed-territory claim travels with its search date attached.

## 7. Competition and moat

| | Source | Position |
|---|---|---|
| Hardware RNG vendors | Silicon noise | Mature, crowded, capital-heavy |
| QRNG vendors | Quantum devices | Mature narrative, hardware dependency |
| Cloud KMS | Provider infrastructure | Default choice; rents trust, roadmap external |
| **ZIEDKE** | **Agentic execution artifacts** | **Only entrant found in the literature; zero-infrastructure, software-only** |

Moat, in order of durability: (1) the documented first-mover
literature position and the brand attached to it; (2) the
measurement corpus — every audit adds per-workload entropy data
nobody else is collecting; (3) the certification ecosystem —
advisors who may only sell ZIEDKE packages, and client engineers
certified to run ZIEDKE inside their estates; (4) the open
prototype and published method, which set the terms of debate
for any later entrant.

## 8. Traction to date (November 2026)

- Working prototype, 10/10 tests passing, HKDF verified against
  RFC 5869 test vectors; measurements reproducible from the repo.
- Research synthesis published, including the four-angle
  literature search documenting the gap (the USP evidence base).
- Live storefront at ziedke.com: packages, client classes,
  workshops, papers library, advisor programme, booking.
- Outreach pack drafted: key-people email table (E1–E7 by client
  class) and the Engineer's Ask letter.
- Eventbrite listing drafted for the flagship 2-day workshop.
- Founder is a quantum systems engineer with competition record
  (Quantinuum Grand Challenge Nexus offer, multiple hackathon
  wins), an NTU mentorship platform, and a Singapore engineering
  network built over years of community work.

Honest gaps, stated before diligence finds them: no revenue yet,
no paid cohort yet, the core hypothesis (agentic artifacts add
entropy beyond timing jitter alone) is not yet independently
validated, and the team is a founder plus an advisor pipeline.
This round exists to close exactly those gaps.

## 9. Roadmap — 12 months

- **Months 1–3:** first two public workshop cohorts (Eventbrite);
  ZCP exam bank and first advisor cohort trained; first two paid
  Shadow Entropy Audits.
- **Months 4–6:** first Sidecar Pilot inside a client estate;
  per-workload entropy corpus v1; literature search re-run #1;
  Care retainer contracts open.
- **Months 7–9:** independent academic review of the measurement
  method (target: a university lab partner); second advisor
  cohort; first Production Rollout.
- **Months 10–12:** certification renewals cycle begins; regional
  workshop delivery (one market beyond Singapore); seed-round
  evidence pack assembled from paid traction.

## 10. The ask

**Seeking angel investment. Amount and instrument to be set with
the founder's advisors; this plan is the basis for that
conversation.** Indicative use of funds:

- 40% — delivery capacity: workshop and audit delivery,
  advisor training operations
- 25% — research: independent validation of the entropy claims,
  estimator and corpus work
- 20% — certification programme: exam bank, proctoring, materials
- 15% — market: events, community, the engineer-channel programme

What the round buys, measurably: paid cohorts run, paid audits
delivered, one pilot in production-adjacent use, and a re-run
literature position — the four facts that price the next round.

## 11. The pitch (as delivered)

**Sixty seconds.** "Every key your company will ever use starts
as randomness, and you buy all of it from someone else — a chip,
a quantum box, a cloud. We checked the scientific literature in
November, four different ways, and found something odd: nobody —
no paper, no product — is working on the entropy your own
machines generate just by doing their work. Your AI agents jitter,
stall, branch and remember, and that history is unpredictable in
a way no outsider can replay. ZIEDKE harvests it, measures it to
the NIST standard, and turns it into post-quantum keys that
evolve continuously. We sell it the way insurance is sold:
certified advisors, fixed packages, monthly care, and workshops
your engineers will literally ask you to book — because
post-quantum experience is the rarest line on a CV right now.
The territory is unclaimed. We're planting the first flag, and
we're inviting you in before there's a crowd."

**The deck (10 slides).** 1) The randomness supply chain nobody
audits. 2) HNDL + PQC deadlines. 3) The literature search — the
empty map. 4) The method, one diagram. 5) Measured results from
the prototype. 6) The products: workshop → audit → pilot →
rollout → care. 7) The advisor model and certification ladder.
8) Why engineers carry this into estates (the Ask letter). 9)
Roadmap and what the round buys. 10) The ask.

**Hard questions, answered straight.**
- *"Isn't timing jitter already known?"* Yes — validated prior
  art, and we say so on our own site. The claim is the agentic
  artifact classes above it, and the honest position is: measured
  hypothesis, being tested in the open, sold first as measurement.
- *"What if the extra entropy isn't there?"* Then audits keep
  reporting that, workshops keep teaching the standard method,
  and the business is a training and measurement company standing
  on the only map of the territory. The downside is a services
  business; the upside is a new entropy category.
- *"Why won't a cloud giant just add this?"* They sell the third
  source; this one cannibalises the rental. And when they arrive,
  they arrive to a market where the certification, the corpus
  and the word itself are already ours.
- *"Solo founder?"* Yes, with an advisor salesforce model that
  scales without a payroll army, and a hiring plan funded by
  this round.

## 12. Risks

Scientific (hypothesis fails independent validation — mitigated
by the measurement-first model, Section 11), market (PQC urgency
slips — mitigated by the workshop wedge, which sells on career
value today), execution (founder bandwidth — mitigated by the
advisor model), and claim risk (the territory gets claimed —
mitigated by re-running the search each cycle and leading with
measurements, not slogans).

---

*ZIEDKE is an original, sole-authored project of Gwendalynn Lim.
This document contains forward-looking statements that are plans,
not promises; measured claims are referenced to the repository
and the papers directory at ziedke.com/papers.*

---

*ZIEDKE is an original, sole-authored project of Gwendalynn Lim and a property of Eve Count.*
