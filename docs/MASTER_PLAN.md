# PROPLISTIX — Master Plan (Phases 2–4)

Prepared 2026-12-31 from: Phase 1 SRS (PDF + DOCX), Phase 1/2/3/4 templates.
Status: Phase 1 SRS submitted 1–3 Dec 2026; Phase 2 SDS + prototype slice complete 31 Dec 2026.
Phase 2 document submission 5–7 Jan 2027; presentation 16 Jan 2027.
7th-semester exams 25 Jan–3 Feb 2027 (result 9 Feb); 8th semester starts 22 Feb 2027.
Phase 3 expected 27–29 Apr 2027; Phase 4 document expected 1–3 Jun 2027;
final presentation expected 12 Jun 2027; 8th-semester exams expected 21–30 Jun 2027
(result 6 Jul). 8th-semester dates projected by day-offset; Eid/holidays may shift.

## Key planning decision: sprint renumbering

Phase 1 planned 18 two-week sprints. The Phase 3 template expects
"Completed Work: Sprints 1 & 2" and "Active Execution: Sprint 3 & 4";
Phase 4 expects completed Sprints 3 & 4 and active Sprints 5 & 6.
Therefore the Phase 2 Revised Project Plan should re-baseline to
**6 development sprints** (134 story points, ~22 points/sprint for a
3-person team, matching template sample velocities of 24–26).
Phase 2 itself is design + a Sprint 0 prototype slice.

## Phase 2 — Agile Software Design Specification (now, 3 days)

Template sections: front matter, revision history, previous-phase
feedback, abstract; 1 System Architecture; 2 Mapping Design to User
Stories; 3 Detailed System Design; 4 UML Diagrams; 5 Database Design
(ERD + schema tables); 6 API Design; 7 UI/UX Prototypes; 8 Sprint-wise
Design Evolution; 9 Unit & Integration Testing + Version Control;
10 Design Quality Attributes; 11 Deployment Considerations;
12 Future Enhancements; 13 Revised Project Plan (Gantt);
14 References; Appendix A Glossary; Appendix B Retrospective;
SDP Meeting Report.

Reusable from Phase 1 DOCX (11 embedded diagram images): architecture,
use case, sequence, ERD, deployment, Gantt, burndown, branching.
New artefacts needed: class diagram, package diagram, activity/state
diagram (report lifecycle), expanded schema tables, full API table,
navigation flow, high-fidelity UI screens, revised 6-sprint Gantt.

Prototype slice to build in parallel (truthful testing evidence +
presentation demo): GitHub repo, Docker, FastAPI + PostgreSQL/PostGIS
with seeded Lahore listings + LDA schemes, React listings browse/
filter/details, register/login (JWT), one-click report with LDA fuzzy
matching + tax + livability agents real, remaining agents
"Unavailable" per NFR-R1, PyTest unit tests + integration tests.

3-day schedule:
- Day 1: SDS content + diagrams + schema/API design; repo + scaffold.
- Day 2: UI screens; prototype slice end-to-end; tests run.
- Day 3: assemble document in template format, consistency check vs
  Phase 1, PDF export; presentation deck + speaker notes.

## Development sprints (confirmed calendar)

- Sprint 0 — 31 Dec 2026–16 Jan 2027: Phase 2 design + prototype;
  document submission 5–7 Jan, presentation 16 Jan. Exam break 25 Jan–3 Feb.
- Sprint 1 — 22 Feb–14 Mar 2027: foundation completion: PostgreSQL/PostGIS,
  official LDA list import, map view, ingestion pipeline v1, marketplace
  completion, password reset, verified tax rates.
- Sprint 2 — 15 Mar–4 Apr 2027: price predictor (US-15), duplicate detector
  (US-11), Overpass livability, user survey/interviews.
  Phase 3 document preparation 5–26 Apr; submission 27–29 Apr 2027.
- Sprint 3 — 30 Apr–16 May 2027: developer reputation, flood risk,
  Shariah validator.
- Sprint 4 — 17–31 May 2027: orchestrator completion, report/PDF, compare,
  admin panel. Phase 4 document submission 1–3 Jun 2027.
- Sprint 5 — 4–12 Jun 2027: beta feedback, deployment hardening,
  final presentation 12 Jun 2027.
- Sprint 6 — 13–20 Jun 2027: final fixes/documentation buffer before
  examinations from 21 Jun 2027.

Note: Phase 4 template still lists "Active Execution: Sprint 5 & 6"
alongside completion status, deployment guide and user manual, so
Sprints 5–6 are framed as finalisation sprints. Eid/public holidays may
shift sprint boundaries slightly; university milestone windows prevail.

## Phase 3 — Agile Design and Test Specification

Introduction (copy/update from Phase 1, incl. user-research results),
completed Sprints 1 & 2 with velocities, retrospective takeaways,
sprint-wise design evolution, updated UML, active Sprints 3 & 4 plan,
backlog table, Kanban board, unit & integration testing results,
version control evidence, revised plan/Gantt, references, glossary,
retrospective appendix. Needs Phase 2 feedback screenshot.

## Phase 4 — Complete System (final)

Introduction, completed Sprints 3 & 4, screenshots/prototype with
workflow (swim-lane), active Sprints 5 & 6, unit/integration testing,
other design details (ML/agent results and analysis), full test case
specification + summary of results/defects, project completion status
vs objectives, deployment/installation guide, user manual, references,
project summary form (incl. SDGs, screenshots), glossary,
retrospectives for Sprints 3 & 4, SDP meeting report.

## Evidence to collect continuously (all phases)

- Feedback screenshots: idea defence, Phase 2, Phase 3.
- GitHub: one repo, branch per story, PRs + reviews, visible commits
  from all three members, GitHub Actions test runs.
- Kanban/Jira board screenshots per sprint; burndown/velocity numbers.
- Test logs and coverage reports (target >=70% agent logic).
- SDP meeting report entries + advisor signatures each phase.
- User research: survey (5–10+ responses) and interviews — still
  outstanding from Phase 1; do during Sprints 1–2.
- Demo screenshots each sprint for Phase 3/4 documents.
- Data provenance: LDA list dates, listing sources, tax-rate source
  and Finance Act year, price-model metrics (R2/MAE/MAPE).

## Confirmed dates, GitHub and remaining inputs (updated 2026-12-31)

- Phase 2 document submission: 5–7 Jan 2027. Presentation: 16 Jan 2027.
  Submission format still to confirm with the FYP office.
- Idea-defence feedback screenshot exists in the Phase 1 DOCX (Project
  Office email 03/09/2026, ACT-10) and is used in the SDS; no written
  Phase 1 SRS feedback was provided.
- No presentation instructions/slides template; own 12-slide deck built.
- GitHub: project account https://github.com/proplistix, NEW public repo
  https://github.com/proplistix/PROPLISTIX-FYP (created 31 Dec 2026 at
  Zain's request; collaborator invites sent to all three, pending
  acceptance; code push in progress via gh device-flow HTTPS auth —
  VM network blocks SSH; generate a fresh device code only when Zain
  says he is ready. Old proplistix/proplistix repo untouched).
  Zain https://github.com/ranazain26,
  Usman https://github.com/Usman-0006,
  Abdullah https://github.com/M-Abdullah-Shahzad.
- Resolved 31 Dec 2026: official LDA list URLs
  (lda.gop.pk/approved-schemes, /illegal-schemes, /regular-schemes,
  accessed 31 Dec 2026) and Finance Act 2026 rates (236K filer 1.25%,
  non-filer 10.5/14.5/18.5%; 236C filer 2.75%, non-filer 11.5%; Punjab
  stamp duty disputed 1% vs 2% urban — e-Stamp challan final; PLRA
  e-registration 0.1% min PKR 3,600) — now in SDS references [1]/[8]
  and Section 3.1.4; prototype seed data/rates remain labelled sample
  until Sprint 1 import/config load. No Phase 2 feedback exists
  (confirmed by Zain 31 Dec 2026) — nothing to insert.
- Still open: submission format; SDP meeting entries + advisor
  signatures; retrospective supervisor-presence confirmation;
  later Groq/Gemini API keys, email sender, hosting budget.
