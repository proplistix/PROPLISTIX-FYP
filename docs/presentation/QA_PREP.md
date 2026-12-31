# PROPLISTIX Phase 2 — Jury Q&A Preparation

**Group F26DS013 · UCP BSDS FYP · Phase 2 (SDS) presentation**

How to use this: each answer is written to be spoken in 30–60 seconds.
Lead with the honest fact, then the design/plan. Never invent feedback,
results or data. If you don't know, say so and name the sprint where it
will be answered — juries respect that more than bluffing.

Suggested answer owners: **Zain** = data/ML/agents/testing ·
**Usman** = full-stack/UI/API/database · **Abdullah** = Scrum/plan/scope.

---

### 1. "Why are only 3 of 8 agents working?"
*(Abdullah/Zain)* Phase 2 is the design phase — the SDS is the main
deliverable. We deliberately built a vertical slice proving the riskiest
idea end to end: marketplace → orchestrator → agent contract → partial
Trust Score. The three live agents (LDA verification, neighbourhood,
taxation) were chosen because they are deterministic and testable without
external data dependencies. The other five need data pipelines first —
embeddings for duplicates, a trained model for price, LLM integration for
developer/Shariah, elevation data for flood — and are scheduled in
Sprints 2–3. Crucially, the report already handles their absence
correctly: they show "Unavailable" and the score is labelled partial,
which is requirement NFR-R1 working as designed, not a gap we hid.

### 2. "Is this real LDA data?"
*(Zain)* No — and we label it everywhere. The prototype uses a seeded
**sample** LDA scheme list so the matching logic, badges and warnings can
be demonstrated and tested. The report itself states the data source and
list date and says official import is pending. Sprint 1 replaces the
sample with a parser for the official LDA approved / under-process /
illegal lists, refreshed weekly with an admin change summary (US-20,
NFR-R3). The agent code doesn't change — only the data source behind the
same table.

### 3. "How does the fuzzy matching work? What if it matches wrongly?"
*(Zain)* Three steps. First, normalisation: lower-casing, punctuation
removal, and expanding common abbreviations — "HS" to "Housing Scheme",
for example. Second, string-similarity scoring against every scheme in
the LDA table. Third, thresholds: similarity at or above 0.85 returns
that status with the matched entry shown; below that, the agent returns
**"Needs manual review"** with the closest matches instead of guessing;
no plausible match returns "Not Found". Sub-scores are Approved 100,
Under Process 55, Not Found 35, Needs Manual Review 30, Illegal 0. The
0.85 threshold comes from our Phase 1 unit-test oracle and is
configuration, not hard-coded. In Sprint 1 we will measure precision and
recall on a labelled sample of scheme names (NFR-A2) and tune the
threshold with evidence.

### 4. "Justify your Trust Score weights. Why is LDA 25?"
*(Abdullah)* Weights follow financial risk. Legality is 25 — the largest
— because buying in an illegal scheme can mean total loss, and it also
has a hard cap: Illegal caps the score at 39 regardless of everything
else. Price prediction is 20 because overpaying is the second-largest
financial risk and is the "Valuation" half of the score. Developer
reputation, flood, Shariah, neighbourhood and taxation carry 10 each;
duplicates 5, as a transparency signal rather than a direct financial
risk. Two safeguards matter more than the exact numbers: weights are
stored as configuration so the Product Owner can recalibrate after beta
feedback without code changes, and partial scores renormalise over
responding agents with completeness labelled — 45% in today's prototype,
so it correctly says "partial". Below 40% completeness we show no score
at all rather than mislead.

### 5. "Will your price model really achieve R² > 0.80?"
*(Zain)* It is a target, not a result — we claim nothing yet. The plan:
collect Lahore listings in Sprints 1–2, clean units (marla/kanal to
square feet, lakh/crore to PKR), remove outliers and duplicates, engineer
features — area, property type, bedrooms, locality, amenity distances —
then train XGBoost with tuning and a held-out test set, reporting R²,
MAE and MAPE together. Two honest caveats are already in our SRS: the
model learns **asking** prices because transaction prices aren't public in
Pakistan, and if data is too noisy we will train per-area models and
report the metrics we actually achieve. The agent also flags low
confidence for localities with little data instead of pretending
precision.

### 6. "Is scraping Zameen/Graana legal? What about PECA?"
*(Abdullah)* Our design is built around that constraint. Collection
respects robots.txt and site terms, uses rate limits, and collects only
publicly available, non-personal data — no broker CNICs or identity
numbers, which is exactly why we removed the Broker Authenticity Agent
after the proposal. Listing photos are credited to the source with a link
to the original and removed on request; our prototype uses generated
placeholder covers, not portal photos. Scrapers are modular, so if a
portal blocks collection we fall back to previously collected/public data
and agency-submitted listings. This is documented as requirements
NFR-L1/L2 and risk R1/R13 in the SRS.

### 7. "Why no PLRA / ownership verification?"
*(Abdullah)* Because it isn't honestly possible with public data.
Ownership records sit in restricted government systems; verifying them
would need authorised access we don't have, and attempting it would
raise exactly the PECA and privacy problems we designed around. What we
verify is scheme-level legality against LDA's published lists — which is
public, official and the check buyers most often skip. Our report is
decision support that tells the buyer what still needs a lawyer and a
registry-office visit; the disclaimer on every report says so. If PLRA
ever offers a public verification API, our agent contract makes it a
ninth agent, not a redesign.

### 8. "Can your Shariah agent give a fatwa / final ruling?"
*(Zain)* No, deliberately. It flags instalment-plan clauses that **may**
involve Riba or Gharar — compounding late-payment penalties, for example
— using AAOIFI-based rules plus LLM clause detection, and explains each
flag for the buyer's review. A definitive ruling requires a qualified
Shariah scholar; the system supports that judgement, it doesn't replace
it. That scope decision was made in Phase 1 and the disclaimer is shown
in the UI. The agent is scheduled for Sprint 3 with a rule-based fallback
if the LLM provider is unavailable.

### 9. "Your design says PostgreSQL/PostGIS but the prototype uses SQLite. Why?"
*(Usman)* Zero-setup prototyping. SQLite let us build and test the
vertical slice — auth, marketplace, three agents, orchestrator — without
infrastructure friction in the design phase, while the schema mirrors
the SRS logical data model. The migration path is designed, not
hand-waved: Sprint 1 swaps the persistence layer for PostgreSQL/PostGIS
with SQLAlchemy and Alembic migrations, amenity distances become PostGIS
geometry with an Overpass cache, embeddings go to Qdrant, and scheduled
ingestion to Celery/Redis. The Docker Compose file already contains the
target services behind a profile. Agent and API code sit behind the
persistence seam, so they don't change.

### 10. "Phase 1 said 18 sprints, now you say 6. What changed?"
*(Abdullah)* The templates. Phase 1 planned 18 two-week sprints, but the
Phase 3 template reports "Sprints 1 & 2 completed, 3 & 4 active" and
Phase 4 reports "Sprints 3 & 4 completed, 5 & 6 active" — the
university's model is six development sprints. Phase 2's Revised Project
Plan re-baselines to match: Sprint 0 was requirements and design, then
six sprints at roughly 22 story points each. **Scope is unchanged** —
all 24 user stories, 134 points. Re-planning when constraints become
clear is what Agile is for, and our retrospective records the lesson:
don't plan sprints that don't match the phase templates. If velocity
falls short, low-priority stories (compare, PDF) defer first — that's
our agreed scope-flex rule.

### 11. "Where is your user research?"
*(Abdullah)* Honest status: the proposal-stage observation of the LDA One
Window Cell and digital land-record workflow is documented. The
structured buyer survey and interviews are **planned, not done** — the
SRS says so explicitly and claims no participant counts or findings. They
are scheduled in Sprint 2 so Phase 3 can report real results and
feed them into the UI and score explanations. We would rather show the
jury an honest gap with a dated plan than invented survey statistics.

### 12. "What did each member contribute?"
*(Each member answers for themselves — keep it factual and specific.)*
- **Zain (Data Engineer & AI/ML Developer):** data model and ingestion
  design, LDA matching/taxation/neighbourhood agent logic, Trust Score
  weighting design, test design for agent functions, price-model plan.
- **Usman (Full-Stack Developer):** React marketplace UI, FastAPI
  endpoints, authentication and favourites, API contract design,
  prototype integration.
- **Abdullah (Scrum Master, Agentic & AI/ML Developer):** Scrum process
  and revised 6-sprint plan, orchestrator/agent-contract design,
  architecture and UML diagrams, backlog and documentation structure.
  *(Adjust these lines to match what each of you can actually explain —
  the jury may ask follow-ups to the person who claimed the work.)*

### 13. "How is this different from Zameen/Graana?"
*(Abdullah)* They are advertising platforms; we are a verification
layer with a marketplace attached. Portals publish seller claims.
PROPLISTIX checks each listing against official and open data — LDA
legality, fair price, taxes, neighbourhood, flood, duplicates, Shariah
flags — and explains every finding with its source, in one click, at the
point of browsing. The Trust Score with safety caps (an illegal scheme
can never score well) has no equivalent on existing portals.

### 14. "What happens if an agent or external API fails?"
*(Usman/Zain)* The report still completes. Each agent runs concurrently
with a 20-second timeout; failures retry twice, then fall back to cached
data or the alternate LLM provider (Groq ↔ Gemini); a still-failing agent
is marked "Unavailable", weights renormalise, and completeness is
labelled. If **all** agents fail, no score is produced and an error is
returned rather than a crash — that's unit-tested today. One honest
partial: the dedicated slow-agent timing test is scheduled for Sprint 1;
the timeout mechanism itself is implemented.

### 15. "How will you deploy this? What will it cost?"
*(Usman)* Everything runs as Docker containers — web, API, agents,
ingestion, PostgreSQL/PostGIS, Qdrant, Redis — deployable to any cloud
host, with GitHub Actions running tests on every pull request and daily
database backups. Cost control is designed in: OpenStreetMap Overpass is
the primary map source instead of paid Google Maps, amenity results are
cached in PostGIS, LLM calls are short, cached and provider-fallback
protected. Beta target is 95% availability with 50 concurrent users
(NFR-R5/P4), verified in Sprint 5 hardening.

### 16. "What feedback did you get in Phase 1?"
*(Abdullah)* No formal Phase 1 feedback was provided to the team, so the
SDS feedback section records that honestly rather than inventing
comments. The idea-defence discussion did raise three themes — similar
products exist, legal issues around data, and integration with LDA/PLRA —
and the design responds to each: differentiation through verification,
PECA-conscious data collection, LDA integration in scope and PLRA
explicitly out of scope with reasons. We welcome the jury's feedback
today; it becomes backlog items for Sprint 1.

### 17. "Can I trust a score based on sample data?"
*(Zain)* You shouldn't trust it for a real purchase, and the UI tells you
so — sample data is labelled, the score says "partial", and the
disclaimer is on the report. What today's demo proves is the
**mechanism**: matching, scoring, caps, explanations and partial-result
handling all work and are tested. Trust in the **numbers** comes in
Sprint 1 (official LDA lists, verified tax rates) and Sprint 2 (live
amenities) when real data replaces the samples, and we report matching precision/recall and
model metrics with evidence.

### 18. "What is the hardest part remaining?"
*(Zain)* Data, not code. The price model depends on collecting enough
clean Lahore listings; duplicate detection and developer reputation
depend on text quality and public news; flood risk depends on elevation
and historical layers that are indicative at best. That's why the plan
front-loads ingestion in Sprints 1–2, keeps every agent behind the same
contract so a weak agent degrades to "Unavailable" instead of breaking
the report, and reserves Sprint 5 for beta feedback/deployment and Sprint 6 for final
fixes before examinations.

---

## Quick-fire facts (memorise these numbers)

- 13 epics · 33 backlog items · 24 user stories · 134 story points
- 8 worker agents + Master Orchestrator · 20 s per-agent timeout
- Trust weights: LDA 25, price 20, developer/flood/Shariah/neighbourhood/
  taxation 10 each, duplicates 5 · Illegal cap 39 · unverified cap 69
- Prototype completeness 45% (25+10+10) → labelled partial score
- Fuzzy-match threshold 0.85 · badges: Approved / Under Process /
  Illegal / Not Found / Needs Manual Review
- 50 tests passing, 0 failures · 90% backend coverage, agents 88–100%
- SDS design: 18 tables · 38 API endpoints
- Demo contrast: DHA Phase 6 Trust **89** (Approved) vs Sajid Garden
  plot Trust **24** (Illegal, capped) — sample data
- Plan: Sprint 0 design done · S1 22 Feb–14 Mar 2027 · S2 15 Mar–4 Apr → Phase 3 submission 27–29 Apr · S3 30 Apr–16 May · S4 17–31 May → Phase 4 document 1–3 Jun · S5 4–12 Jun, final presentation 12 Jun · S6 13–20 Jun fixes before exams (8th-semester dates projected; holidays may shift)
- Dates: Phase 2 document 5–7 Jan 2027 · presentation 16 Jan 2027 · 7th-semester exams 25 Jan–3 Feb 2027 · 8th semester starts 22 Feb 2027
- GitHub: project repo github.com/proplistix/PROPLISTIX-FYP (created 31 Dec 2026; code and Phase 2 documents pushed 31 Dec 2026, 9 commits on main, verified live; collaborator invites sent to all three, pending acceptance) · Zain github.com/ranazain26 · Usman github.com/Usman-0006 · Abdullah github.com/M-Abdullah-Shahzad
- Official LDA lists (accessed 31 Dec 2026): lda.gop.pk/approved-schemes · lda.gop.pk/illegal-schemes · lda.gop.pk/regular-schemes — prototype seed schemes are sample data; official import is Sprint 1
- Real tax rates, Finance Act 2026 (prototype seed rates are SAMPLE — say so if asked): 236K buyer filer 1.25%, non-filer 10.5% (≤PKR 5 crore) / 14.5% (5–10 crore) / 18.5% (>10 crore); 236C seller filer 2.75%, non-filer 11.5%; Punjab stamp duty DISPUTED 1% (Stamp Amendment Act 2026 reports) vs 2% urban (printed Stamp Act) — e-Stamp challan is final, do not state either as settled; PLRA e-registration 0.1% (min PKR 3,600). Verified rates load into config in Sprint 1, no code change.
