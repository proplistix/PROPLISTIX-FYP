# BS(CS/SE/DS/AI) FINAL PROJECT

# Agile Software Design Specification

## PROPLISTIX: Autonomous Real Estate Intelligence System

**Product Owner**

Syeda Tayyaba Bukhari

**Presented by:**

Group ID: F26DS013

| Student Reg # | Student Name |
|---|---|
| L1F23BSDS0013 | Rana Muhammad Zain Zahid |
| L1F23BSDS0006 | Muhammad Usman Butt |
| L1F23BSDS0083 | Muhammad Abdullah Shahzad |

**Faculty of Information Technology & Computer Science**

**University of Central Punjab**

---

## Agile Software Design Specification

### SDS Phase II

Version 1.0

**Product Owner:** Syeda Tayyaba Bukhari

**Scrum Master:** Muhammad Abdullah Shahzad

**Group:** F26DS013

**Team**

| Member Name | Roles |
|---|---|
| Rana Muhammad Zain Zahid (L1F23BSDS0013) | Data Engineer & AI/ML Developer |
| Muhammad Usman Butt (L1F23BSDS0006) | Full-Stack Developer |
| Muhammad Abdullah Shahzad (L1F23BSDS0083) | Scrum Master; Agentic & AI/ML Developer |

> **Document status note:** This SDS describes the complete design of PROPLISTIX as specified in the Phase 1 SRS. At Phase 2 the implemented scope is a prototype vertical slice: the user interface, authentication, listings marketplace over seeded sample data, saved properties, and three working verification agents (Property Verification/LDA, Dynamic Taxation & Closing Costs, and Neighbourhood & Accessibility) coordinated by the Master Orchestrator into a partial Trust & Valuation Score. The remaining five worker agents are designed in full in this document and return an explicit "Unavailable" status in the prototype, in accordance with NFR-R1. Screenshots in Section 7 and test results in Section 9 are taken from the actual running prototype (31 December 2026); seeded/sample data is labelled as such wherever it appears. Phase 2 document submission is scheduled for 5–7 January 2027 with the jury presentation on 16 January 2027. The project GitHub repository is https://github.com/proplistix/PROPLISTIX-FYP (new public repository created 31 December 2026; prototype code and Phase 2 documents pushed on 31 December 2026 (9 commits on `main`); collaborator invitations sent to all three team members, pending acceptance; see Section 9.1). A small number of items that only the team/FYP office can supply remain marked [PLACEHOLDER] (submission format and signature lines).

---

# Table of Contents

- Revision History & Sprint Log
- Previous Phases Feedback
- Abstract
- 1. System Architecture
  - 1.1 High-Level Architecture
  - 1.2 Architecture Diagram
  - 1.3 Component Overview
- 2. Mapping Design to User Stories
- 3. Detailed System Design
  - 3.1 Module Decomposition
  - 3.2 Data Flow Description
  - 3.3 Trust & Valuation Score Design
  - 3.4 Agent Interface Contract
- 4. UML Diagrams
- 5. Database Design (ERD)
  - 5.1 ER Diagram
  - 5.2 Schema Tables
- 6. API Design
- 7. UI/UX Design (Prototypes)
- 8. Sprint-wise Design Evolution
- 9. Unit and Integration Testing
  - 9.1 Version Control
- 10. Design Quality Attributes
- 11. Deployment Considerations
- 12. Future Enhancements
- 13. Revised Project Plan
- 14. References
- Appendix A: Glossary
- Appendix B: Sprint and Phase Retrospective Report
- Semester-wise SDP Meeting Report

---

# Revision History & Sprint Log

| Version | Sprint | Date | Changes | Owner |
|---|---|---|---|---|
| 0.1 | Sprint 0 (Phase 2 design) | 31/12/2026 | First SDS draft: architecture, module decomposition, UML diagrams, database schema, API design derived from Phase 1 SRS (FR-01 to FR-24). | Muhammad Abdullah Shahzad |
| 0.2 | Sprint 0 (Phase 2 design) | 31/12/2026 | UI/UX prototype screens, Trust & Valuation Score weighting design, agent interface contract, unit/integration test design, revised 6-sprint project plan. | Rana Muhammad Zain Zahid |
| 0.3 | Sprint 0 (Phase 2 design) | 31/12/2026 | Prototype vertical slice integrated (marketplace UI, authentication, LDA/taxation/neighbourhood agents); screenshots and measured test results inserted. | Muhammad Usman Butt |
| 1.0 | Sprint 0 (Phase 2 design) | 31/12/2026 | Phase 2 submission version: diagrams rendered, prototype screenshots and measured test results (50 passed, 90% backend coverage) inserted. Phase 2 document submission window: 5–7 January 2027; jury presentation: 16 January 2027. [PLACEHOLDER: confirm submission format with the FYP office] | Whole team |

**Sprint numbering note.** The Phase 1 SRS planned 18 two-week sprints. The Phase 3 and Phase 4 templates are structured around six development sprints (Sprints 1–2 completed by Phase 3, Sprints 3–4 by Phase 4, Sprints 5–6 as finalisation). To keep every phase document consistent, the team has re-baselined the plan to **six development sprints** preceded by a **Sprint 0** covering requirements (Phase 1) and design/prototyping (Phase 2). The full re-baselined plan is given in Section 13. Story IDs (US-01 to US-24), backlog IDs (PB-01 to PB-33), epic IDs (EP-01 to EP-13), use case IDs (UC-01 to UC-24), functional requirements (FR-01 to FR-24) and non-functional requirements are unchanged from Phase 1, so traceability is preserved.

---

# Previous Phases Feedback

**Idea Defence Feedback (Screenshot)**

![Idea defence feedback email from the Project Office, 3 September 2026](figures/fig00-idea-defence-feedback.png)

*Idea-defence feedback (Project Office e-mail, 03/09/2026, ACT-10): "Similar products are already exist. Problem is defined clearly but there will be few legal issues. Should add or integrate with LDA, PLRA." The idea was approved by the committee, with Phase 1 (RS) as the next milestone.*

| Feedback point | Action taken |
|---|---|
| Similar products already exist | Differentiation is the verification engine, not listings alone: existing portals (e.g. Zameen, Graana) publish unverified listings, whereas PROPLISTIX checks legality, price, taxes, neighbourhood and other risks and explains every score (Phase 1 SRS Sections 1.1 and 3; this SDS Sections 1 and 3.3). The marketplace (EP-03) exists so verification happens at the point of browsing. |
| Problem defined clearly, but legal issues | Scope was refined to stay legally defensible: LDA checking by scheme/developer name against published lists (not plot-boundary or ownership verdicts), Shariah output as review flags rather than a religious ruling, flood risk as an indicative score, data collection respecting robots.txt/terms and PECA 2016, source credit for listing photos, and decision-support disclaimers on every report (NFR-L1, NFR-L2, NFR-U6). |
| Add or integrate with LDA, PLRA | LDA is integrated as the Property Verification Agent (EP-04/US-09), demonstrated in the Phase 2 prototype against sample scheme lists, with official-list import scheduled in Sprint 1 (admin refresh in Sprint 4). PLRA ownership verification is recorded as a future enhancement (Section 12) because restricted government systems must not be accessed without an authorised interface (NFR-L1); the design does not claim PLRA integration that does not exist. |

**Phase 1 (SRS) Feedback**

No written feedback on the Phase 1 SRS submission was provided to the team. This section therefore records that fact honestly rather than reproducing feedback that was not received. [PLACEHOLDER: if written Phase 1 feedback is later supplied by the supervisor/FYP office, insert the screenshot here.]

In the absence of written evaluator feedback, the team has used the following self-review actions to guide Phase 2, derived from weaknesses identified while re-reading the Phase 1 SRS:

1. The Trust & Valuation Score was named in Phase 1 but its weighting was not defined; it is now fully specified in Section 3.3 of this SDS.
2. The Phase 1 logical data model omitted supporting tables (password-reset tokens, refresh tokens, ingestion runs, amenity cache, LDA refresh history); these are added in Section 5.
3. The Phase 1 sprint plan (18 sprints) did not match the six-sprint structure of the Phase 3/4 templates; the plan is re-baselined in Section 13.
4. User research (buyer survey and interviews) was planned but not completed in Phase 1; it is scheduled in Sprint 2 (Section 13) and no findings are claimed until data is collected.
5. Acceptance criteria in Phase 1 carried the UI link "Not implemented"; Phase 2 supplies UI prototypes (Section 7) and a working prototype slice so that criteria can be checked against real screens.


---

# Abstract

Buying property in Lahore is risky because existing portals publish listings without verifying them: a buyer must personally confirm whether a housing scheme is approved by the Lahore Development Authority (LDA), whether the asking price is fair, which withholding taxes apply, and whether the location is safe and convenient. The LDA has published lists of hundreds of illegal housing schemes, and overseas Pakistanis investing from abroad are especially exposed. PROPLISTIX addresses this problem with a property listings marketplace combined with an autonomous multi-agent verification engine. A Master Orchestration Agent runs eight specialised worker agents concurrently — LDA legal verification, developer reputation, duplicate listing detection, flood risk, Shariah-compliance review of instalment plans, neighbourhood accessibility using OpenStreetMap, hyper-local price prediction with an XGBoost regression model, and calculation of withholding taxes and closing costs — and combines their explainable results into a single Trust & Valuation Score. This Phase 2 Software Design Specification defines how that system will be built: a layered client–server architecture (React/Tailwind front end, FastAPI back end, PostgreSQL/PostGIS, Qdrant vector store, Redis/Celery task queue, LangGraph orchestration, Docker deployment with GitHub Actions CI), the module decomposition and agent interface contract, UML models, the complete database schema, the REST API contract, UI/UX prototypes, the test design, and a revised six-sprint project plan. A prototype vertical slice — marketplace interface, authentication, and three working agents (LDA verification, taxation, neighbourhood) with the remaining agents reporting "Unavailable" under the partial-results rule — demonstrates the design end to end. The expected final result is a cloud-deployed platform that reduces property due diligence from weeks of manual office visits to minutes, with a price model targeting R² above 0.80 on held-out Lahore listing data.

---

# 1. System Architecture

## 1.1 High-Level Architecture

PROPLISTIX uses a **layered client–server architecture** with a **modular monolith back end** and **independent agent modules** behind a single orchestration layer. It is deliberately not a microservices architecture: a three-person team cannot operate eight-plus independently deployed services reliably, and the verification report needs low-latency in-process coordination with per-agent timeouts. Instead, each worker agent is an independent Python module with a fixed JSON input/output contract (Section 3.4), so an agent can later be extracted into its own service without changing the orchestrator or the API. Long-running and scheduled work (listing ingestion, LDA refresh, embedding generation) is separated from request handling through a Redis/Celery task queue, which gives the system the main operational benefit of microservices — isolation of slow work — without distributed-systems overhead.

The layers are:

1. **Presentation layer** — React + Tailwind CSS single-page application (marketplace, verification dashboard, admin panel), using React Query for server-state caching, Leaflet for maps and Recharts for report visualisations.
2. **Application layer** — FastAPI REST API (Pydantic validation, SQLAlchemy ORM, JWT authentication with bcrypt password hashing, role-based access control, WeasyPrint PDF export).
3. **Agent orchestration layer** — Master Orchestration Agent built on LangGraph/LangChain; dispatches the eight worker agents concurrently, enforces a 20-second per-agent timeout (NFR-R1), retries failed external calls twice with provider fallback (NFR-R2), and aggregates results into the Trust & Valuation Score (Section 3.3). LangSmith provides tracing/observability.
4. **Worker agents** — eight independent modules (Section 3.1), each returning the standard agent-result JSON.
5. **Data and caching layer** — PostgreSQL with PostGIS (listings, LDA schemes, developers, users, reports, tax configuration), Qdrant (listing-text embeddings for duplicate detection), Redis (API/query cache and Celery broker).
6. **Ingestion pipeline** — scheduled Celery workers (Scrapy/Playwright/BeautifulSoup) that collect public listings and LDA scheme lists, clean and geocode them, and write to the data layer, respecting robots.txt, rate limits and site terms (NFR-L1).

**Justification.** This style directly serves the non-functional requirements: concurrency with partial results (NFR-R1, NFR-P2) is natural in the orchestration layer; geospatial queries (map view, amenity distances, flood layers) are handled by PostGIS rather than application code; the fixed agent contract gives maintainability (NFR-M2) and testability with mocked agents; and containerising every layer (NFR-PT1) keeps development, testing and deployment environments identical.

**Prototype scope at Phase 2.** The prototype implements the presentation layer, the application layer (authentication and listings APIs), the orchestration layer in its partial-results mode, three worker agents (Property Verification, Neighbourhood & Accessibility, Dynamic Taxation), and the PostgreSQL/PostGIS data layer with seeded Lahore listings and LDA schemes. Qdrant, Redis/Celery ingestion, the XGBoost model service and the remaining five agents are designed here and implemented in Sprints 1–4 (Section 13), with beta/deployment in Sprint 5; in the prototype they return the standard "Unavailable" result so the report flow, timeout handling and score renormalisation can be demonstrated honestly.

## 1.2 Architecture Diagram

Figure 1 shows the layered architecture. The diagram is reused and refined from Phase 1 SRS Figure 1; the Mermaid source below is the authoritative text version for regeneration.

```mermaid
flowchart TD
    subgraph Users["Users"]
        G[Guest Visitor]
        B[Registered Buyer / Overseas Investor]
        A[Administrator]
    end
    subgraph Presentation["Presentation layer - React, Tailwind CSS, React Query"]
        M[Listings Marketplace<br/>search, filters, photos, Leaflet map, compare]
        V[Verification Dashboard<br/>Trust and Valuation Score, Recharts, PDF download]
        AP[Admin Panel<br/>LDA refresh, tax rates, users and roles]
    end
    subgraph Application["Application layer - FastAPI"]
        API[Backend API<br/>Pydantic validation, SQLAlchemy ORM<br/>JWT auth bcrypt, role-based access, PDF export WeasyPrint]
    end
    subgraph Orchestration["Agent orchestration layer - LangGraph + LangChain"]
        MO[Master Orchestration Agent<br/>runs 8 worker agents concurrently<br/>20 s timeout per agent, merges JSON results<br/>into Trust and Valuation Score with explanations]
    end
    subgraph Workers["Worker agents - independent modules, fixed JSON output"]
        W1[1 Property Verification<br/>LDA scheme lists]
        W2[2 Developer Reputation<br/>news + LLM summary]
        W3[3 Duplicate Listing Detector<br/>Qdrant embeddings + metadata]
        W4[4 Flood Risk Evaluator<br/>GeoPandas, Shapely, DEM]
        W5[5 Shariah Compliance<br/>AAOIFI rules + LLM]
        W6[6 Neighbourhood and Accessibility<br/>OSM Overpass, PostGIS]
        W7[7 Hyper-Local Price Predictor<br/>XGBoost, SHAP]
        W8[8 Dynamic Taxation and Closing Costs<br/>Sections 236C / 236K]
    end
    subgraph Data["Data and caching layer"]
        PG[(PostgreSQL + PostGIS<br/>listings, coordinates, LDA schemes<br/>developers, reports, tax config, users)]
        QD[(Qdrant<br/>listing embeddings)]
        RD[(Redis<br/>cache + Celery broker)]
    end
    subgraph Ingestion["Ingestion pipeline"]
        SRC[Public sources<br/>listing portals, LDA notices<br/>DEM, historical flood layers]
        ING[Scheduled ingestion<br/>Scrapy, Playwright, BeautifulSoup<br/>Celery, clean, geocode]
    end
    EXT[External services<br/>LLM APIs Groq / Gemini, Map APIs OSM / Google]
    LS[LangSmith tracing]

    Users --> Presentation
    Presentation <-->|REST JSON over HTTPS, JWT| API
    API <-->|verification request / report| MO
    MO -.-> LS
    MO <-->|dispatch / JSON results| Workers
    Workers <--> EXT
    Workers <-->|read / write| Data
    API <--> Data
    SRC --> ING -->|writes cleaned data| Data
```

*Figure 1. PROPLISTIX layered system architecture, from the React front end to the agents and data layer. Agents 2 and 5 call the LLM APIs; agent 6 calls the map APIs. Failed external calls are retried twice, then fall back to cache or the alternative provider (NFR-R2).*

![Figure 1. Layered system architecture](figures/fig01-architecture.png)

## 1.3 Component Overview

| # | Component | Responsibility (one sentence) | Key technology | Related epics |
|---|---|---|---|---|
| C1 | Listings Marketplace (UI) | Lets visitors browse, search, filter, map, compare and open Lahore listings with photos, prices and sizes. | React, Tailwind, Leaflet | EP-03 |
| C2 | Verification Dashboard (UI) | Shows the Trust & Valuation Score with one explainable section per agent and PDF download. | React, Recharts | EP-12 |
| C3 | Admin Panel (UI) | Lets administrators refresh LDA data, update tax rates, view agent logs and manage users/roles. | React | EP-13 |
| C4 | Backend API | Exposes the REST contract, validates input, enforces authentication/authorisation and serves all business operations. | FastAPI, Pydantic, SQLAlchemy | EP-01, EP-03, EP-13 |
| C5 | Authentication Module | Registration, JWT login/logout, password reset and role-based access (Buyer/Admin). | JWT, bcrypt | EP-01 |
| C6 | Master Orchestration Agent | Runs the eight worker agents concurrently with timeouts/retries and aggregates the Trust & Valuation Score. | LangGraph, LangChain, LangSmith | EP-12 |
| C7 | Property Verification Agent | Fuzzy-matches scheme/developer names against LDA approved/under-process/illegal lists and returns a legal-status badge. | RapidFuzz-style matching, PostgreSQL | EP-04 |
| C8 | Developer Reputation Analyzer | Builds a developer reliability score from public news/project history, summarised with an LLM. | Groq/Gemini LLM APIs | EP-05 |
| C9 | Duplicate Listing Detector | Groups ads for the same property using text embeddings plus location/metadata similarity. | Qdrant, sentence embeddings | EP-06 |
| C10 | Flood Risk Evaluator | Produces an indicative flood-vulnerability score from elevation and historical flood data. | GeoPandas, Shapely, DEM | EP-07 |
| C11 | Shariah-Compliance Validator | Flags instalment-plan clauses that may involve Riba/Gharar using AAOIFI-based rules plus LLM review. | Rule engine, Groq/Gemini | EP-08 |
| C12 | Neighbourhood & Accessibility Analyst | Computes distances to schools, hospitals, mosques, markets and transport and a Livability Index. | OSM Overpass, PostGIS | EP-09 |
| C13 | Hyper-Local Price Predictor | Estimates fair market value with an XGBoost regression model and flags over/under-pricing. | XGBoost, SHAP, Optuna | EP-10 |
| C14 | Dynamic Taxation & Closing Costs | Calculates withholding taxes (Sections 236C/236K) and closing costs from configurable rates. | Deterministic rules, config table | EP-11 |
| C15 | Ingestion Pipeline | Collects, cleans, geocodes and stores public listings and LDA lists on a schedule. | Scrapy, Playwright, BeautifulSoup, Celery | EP-02 |
| C16 | Data Layer | Persists all domain data, geospatial data, embeddings and caches. | PostgreSQL/PostGIS, Qdrant, Redis | EP-02 |
| C17 | PDF Report Service | Renders a verification report as a downloadable PDF. | WeasyPrint | EP-12 |
| C18 | CI/CD Pipeline | Runs lint and tests on every pull request and builds/deploys Docker images. | GitHub Actions, Docker | EP-13 |


---

# 2. Mapping Design to User Stories

Every Phase 1 user story is mapped to the design components that realise it, the API endpoints involved (Section 6), and the sprint in the revised plan (Section 13) in which it is implemented. "Prototype" marks stories demonstrated, wholly or partly, in the Phase 2 prototype slice.

| Story ID | User story (short) | Component(s) | Main API endpoints | Sprint | Prototype |
|---|---|---|---|---|---|
| US-01 | Create an account | C5 Authentication, C4 API | `POST /api/v1/auth/register` | 1 | Yes |
| US-02 | Log in securely | C5 Authentication, C4 API | `POST /api/v1/auth/login`, `POST /api/v1/auth/refresh`, `POST /api/v1/auth/logout` | 1 | Yes |
| US-03 | Reset password | C5 Authentication, email service | `POST /api/v1/auth/password-reset/request`, `POST /api/v1/auth/password-reset/confirm` | 1 | No |
| US-04 | Save properties | C1 Marketplace, C4 API, `saved_properties` | `GET/POST /api/v1/users/me/saved-properties`, `DELETE /api/v1/users/me/saved-properties/{listing_id}` | 1 (prototype in Sprint 0) | Yes |
| US-05 | Browse listings | C1 Marketplace, C4 API | `GET /api/v1/listings` | 1 | Yes |
| US-06 | Search and filter listings | C1 Marketplace, C4 API | `GET /api/v1/listings` (query filters) | 1 | Yes |
| US-07 | Property details page | C1 Marketplace, C4 API | `GET /api/v1/listings/{listing_id}` | 1 | Yes |
| US-08 | Listings on a map | C1 Marketplace (Leaflet), C4 API | `GET /api/v1/listings/map` | 1 | Partial (OpenStreetMap link on details) |
| US-09 | LDA legal status | C7 Property Verification Agent | `POST /api/v1/listings/{listing_id}/legal-status` (also inside report) | 1 (official lists; prototype in Sprint 0) | Yes |
| US-10 | Developer reliability | C8 Developer Reputation Analyzer | Inside report; `GET /api/v1/developers/{developer_id}` | 3 | No — Unavailable |
| US-11 | Duplicate grouping | C9 Duplicate Detector, Qdrant | Inside report; `GET /api/v1/listings/{listing_id}/duplicates` | 2 | No — Unavailable |
| US-12 | Flood risk level | C10 Flood Risk Evaluator | Inside report | 3 | No — Unavailable |
| US-13 | Shariah review of instalment plan | C11 Shariah Validator | `POST /api/v1/shariah/review` (also inside report) | 3 | No — Unavailable |
| US-14 | Neighbourhood distances / Livability | C12 Neighbourhood Analyst | Inside report; `GET /api/v1/listings/{listing_id}/neighbourhood` | 2 (live Overpass; prototype in Sprint 0) | Yes |
| US-15 | Estimated fair price | C13 Price Predictor | Inside report; `POST /api/v1/listings/{listing_id}/price-estimate` | 2 | No — Unavailable |
| US-16 | Taxes and closing costs | C14 Taxation Agent | `POST /api/v1/tax/calculate` (also inside report) | 1 (verified rates; prototype in Sprint 0) | Yes |
| US-17 | One-click verification report + Trust Score | C6 Orchestrator, C2 Dashboard | `POST /api/v1/listings/{listing_id}/verification-reports`, `GET /api/v1/verification-reports/{report_id}` | 4 (partial in Sprint 0) | Partial (3 of 8 agents) |
| US-18 | Score explanations with sources | C2 Dashboard, agent contract (Section 3.4) | Report payload fields `explanation`, `data_source` | 4 (partial in Sprint 0) | Partial |
| US-19 | Download report as PDF | C17 PDF Service | `GET /api/v1/verification-reports/{report_id}/pdf` | 4 | No |
| US-20 | Admin refresh of LDA data | C3 Admin Panel, C15 Ingestion | `POST /api/v1/admin/lda/refresh`, `GET /api/v1/admin/lda/refresh-runs` | 4 | No |
| US-21 | Admin update of tax rates | C3 Admin Panel, `tax_rates` + audit | `GET/PUT /api/v1/admin/tax-rates` | 4 | No |
| US-22 | Admin manage users and roles | C3 Admin Panel, C5 Authentication | `GET /api/v1/admin/users`, `PATCH /api/v1/admin/users/{user_id}/role` | 4 | No |
| US-23 | Compare up to three properties | C1 Marketplace, C2 Dashboard | `POST /api/v1/listings/compare` | 4 | No |
| US-24 | Automatic listing import | C15 Ingestion Pipeline, Celery | `POST /api/v1/admin/ingestion/run`, `GET /api/v1/admin/ingestion/runs` | 1–2 (seeded in Sprint 0) | Partial (seed data) |

Traceability: US-01 to US-24 map to UC-01 to UC-24 and FR-01 to FR-24 respectively as defined in the Phase 1 SRS; the mapping table in Phase 1 Section 3 remains authoritative and is not repeated here.

---

# 3. Detailed System Design

## 3.1 Module Decomposition

The back end is organised as a modular monolith. Each module owns its routes, service logic and data access; modules communicate through service interfaces and the agent contract, never by reaching into another module's tables directly (except through shared read models for listings).

### 3.1.1 Authentication and User Module (EP-01)

- **Responsibilities:** registration with full name/email/password (FR-01), login issuing a JWT access token expiring after 60 minutes (FR-02, NFR-S1), refresh-token rotation, logout, single-use password-reset links expiring after 30 minutes (FR-03), saved properties (FR-04), role-based access control for Buyer/Admin (FR-23, NFR-S3).
- **Design details:** passwords hashed with bcrypt; login rate limiting with lockout after 5 failed attempts in 15 minutes (Phase 1 acceptance criteria for US-02); refresh tokens stored hashed in `refresh_tokens` and revoked on logout/password change; password-reset tokens stored hashed in `password_reset_tokens`, single-use, with expiry; all inputs validated server-side with Pydantic (NFR-S2).
- **Prototype status:** registration, login, JWT-protected routes implemented; password reset designed, implemented in Sprint 1.

### 3.1.2 Listings Marketplace Module (EP-03)

- **Responsibilities:** listings grid with photo, price (PKR, lakh/crore formatting), size (marla/kanal with square-foot equivalent), location, type and posting date (FR-05, NFR-U5); combined filters for area/society, price range, size, property type and bedrooms (FR-06); details page with gallery, specifications, description, source link and mini-map (FR-07, NFR-L2 attribution); map view of filtered listings (FR-08); sorting and pagination (20 per page); comparison of up to three properties (FR-20).
- **Design details:** filter state is kept in the URL query string so searches are shareable; list queries use indexed columns and PostGIS spatial indexes and are cached in Redis for repeated identical queries (NFR-P1, NFR-P5); missing photos fall back to a placeholder; every listing carries `source_url` and source credit.
- **Prototype status:** browse, filter, sort, details implemented over seeded listings; full map view in Sprint 1 and comparison in Sprint 4.

### 3.1.3 Data Ingestion and Storage Module (EP-02)

- **Responsibilities:** scheduled collection of public listings respecting robots.txt and rate limits (PB-06, NFR-L1); parsing LDA scheme-list PDFs into structured rows (PB-07); cleaning — marla/kanal to square feet, lakh/crore to PKR, invalid-record removal (PB-08); PostgreSQL/PostGIS schema and geocoding (PB-09); scheduled refresh jobs (PB-10, FR-24).
- **Design details:** each run is recorded in `ingestion_runs` with counts of fetched/inserted/updated/rejected records and per-record errors in `ingestion_errors`; scrapers are modular per source so one broken source can be fixed or disabled without stopping others (Phase 1 risk R1); a previously collected/seeded dataset is the fallback if portals block collection; only publicly available, non-personal data is collected (PECA 2016, NFR-L1).
- **Prototype status:** seeded dataset loaded through the same cleaning/normalisation functions the pipeline will use; automated ingestion pipeline v1 in Sprint 1, completed in Sprint 2.

### 3.1.4 Worker Agent Modules (EP-04 to EP-11)

Each agent is an independent module implementing the contract in Section 3.4. Common rules: deterministic core logic separated from external calls so it is unit-testable with mocks; every result carries a 0–100 sub-score (where applicable), a plain-language explanation and a named data source (FR-18, NFR-U3); configuration (thresholds, weights, rates) is read from configuration, not hard-coded (NFR-M1).

1. **Property Verification Agent (EP-04, US-09, FR-10) — prototype: implemented.** Normalises scheme/developer names (case, punctuation, common abbreviations such as "HS" for Housing Scheme), then fuzzy-matches against `lda_schemes` (approved / under process / illegal). Similarity at or above the configured threshold (default 0.85, per Phase 1 unit-test oracle) returns that status with the matched entry and list date; below threshold returns "Needs manual review" with the closest matches; no plausible match returns "Not Found". Sub-score mapping: Approved 100, Under Process 55, Not Found 35, Needs manual review 30, Illegal 0 (with critical warning and score cap, Section 3.3). The official LDA lists are published at lda.gop.pk/approved-schemes, lda.gop.pk/illegal-schemes and lda.gop.pk/regular-schemes (accessed 31 December 2026; reference [1]); the prototype seed schemes are sample data, and import of the official lists is Sprint 1 work (US-09/US-24).
2. **Developer Reputation Analyzer (EP-05, US-10, FR-11) — Sprint 3.** Collects public news/project-history items for the developer, summarises them with an LLM (Groq primary, Gemini fallback), and applies transparent scoring rules (delivered projects, delays, legal/news signals) to produce a 0–100 reliability score with reasons and source links. Results are cached per developer to respect free-tier LLM limits (risk R5).
3. **Duplicate Listing Detector (EP-06, US-11, FR-12) — Sprint 2.** Embeds listing text into Qdrant; candidate duplicates must pass both a text-similarity threshold and metadata agreement (area, location distance via PostGIS, price band, property type) before being grouped in `duplicate_groups`. Same text with different size is explicitly not grouped (Phase 1 test oracle). Sub-score reflects listing uniqueness/transparency: no duplicates 100, decreasing with group size and price spread across duplicates.
4. **Flood Risk Evaluator (EP-07, US-12, FR-13) — Sprint 3.** Samples elevation (DEM) and historical flood layers at the listing coordinates with GeoPandas/Shapely and returns an indicative Low/Medium/High level with a 0–100 sub-score (Low 90, Medium 55, High 20, adjusted by elevation percentile). Output is always labelled indicative (Phase 1 scope refinement; risk R7).
5. **Shariah-Compliance Validator (EP-08, US-13, FR-14) — Sprint 3.** A rule engine encoding AAOIFI-based patterns (compounding late-payment penalties, guaranteed returns, excessive uncertainty/Gharar, ownership-transfer conditions) runs first; an LLM pass then reviews clauses in context and explains each flag. Output is review flags, never a religious verdict (risk R8). Sub-score decreases with number/severity of flags; clean plan 100.
6. **Neighbourhood & Accessibility Analyst (EP-09, US-14, FR-15) — prototype: implemented.** Queries OpenStreetMap Overpass for the nearest school, hospital, mosque, market and public-transport stop, computes PostGIS distances, converts each distance to a 0–100 sub-score with a decaying function, and combines them into a weighted Livability Index (0–100). Amenity results are cached in `amenity_cache` keyed by rounded coordinates (NFR-P5). A missing amenity within the search radius receives the lowest category sub-score without failing the agent.
7. **Hyper-Local Price Predictor (EP-10, US-15, FR-16) — Sprint 2.** XGBoost regression trained on cleaned Lahore listings (features: area, property type, bedrooms/bathrooms, locality encoding, amenity distances, scheme status), tuned with Optuna, evaluated on a held-out test set with R², MAE and MAPE reported (NFR-A1, target R² > 0.80). Serving returns the estimate, a range, an over/fair/under-priced label at the ±15% band (Phase 1 acceptance criteria), SHAP-based main factors, and a low-confidence note for data-sparse localities. Sub-score is highest when asking price is near the estimate and decays with percentage deviation.
8. **Dynamic Taxation & Closing Costs (EP-11, US-16, FR-17) — prototype: implemented.** Deterministic calculation of advance tax on purchase (Section 236K), advance tax on sale (Section 236C) and other configured duties/fees, using buyer/seller filer status and the rates currently stored in `tax_rates`, displaying the Finance Act year and the "estimates only" disclaimer. Sub-score reflects cost transparency/certainty: full configured rates available 100, reduced when any rate is missing/stale. (The sub-score does not reward low tax; it rewards a complete, current, explainable cost breakdown — see Section 3.3.)

**Verified current rates (Finance Act 2026, effective 1 July 2026; reference [8]).** The prototype seed rates are sample values (labelled as such in the UI and Figure 15); the verified rates below are loaded into `tax_rates` as a Sprint 1 configuration update, which requires no code change because rates are configuration, not constants.

| Component | Filer | Non-filer |
|---|---|---|
| Section 236K advance tax on purchase (buyer) | 1.25% flat | 10.5% (value up to PKR 5 crore); 14.5% (PKR 5–10 crore); 18.5% (above PKR 10 crore) |
| Section 236C advance tax on sale (seller) | 2.75% flat | 11.5% flat |
| Punjab stamp duty | Disputed in current sources: the Punjab Stamp (Amendment) Act 2026 is reported as 1% for urban and rural property, while the printed Stamp Act still shows 2% urban / 1% elsewhere. The system must not state either figure as settled; the e-Stamp challan amount is final. | Same |
| PLRA e-registration | 0.1% (minimum PKR 3,600); ordinary mutation PKR 1,200; local transfer tax usually 1% | Same |

### 3.1.5 Master Orchestration Module (EP-12)

- **Responsibilities:** accept a verification request for a listing, dispatch all eight agents concurrently, stream/persist each section as it completes, enforce the 20-second per-agent timeout with "Unavailable" marking (NFR-R1), retry failed external calls twice with cache/alternative-provider fallback (NFR-R2), aggregate the Trust & Valuation Score (Section 3.3), and persist the report with one `agent_results` row per agent (FR-09, FR-18).
- **Design details:** implemented as a LangGraph state graph (dispatch → parallel agent nodes → aggregation → persistence) with a checkpointer so a report can be inspected/resumed; LangSmith tracing records per-agent latency and failures; if all agents fail, the API returns an error rather than a fabricated score (Phase 1 test oracle for `aggregate_trust_score()`).
- **Prototype status:** orchestration with three real agents and five "Unavailable" results, including partial-score renormalisation and labelling.

### 3.1.6 Administration Module (EP-13)

- **Responsibilities:** LDA data refresh with change summary (FR-21), tax-rate updates with audit log of who/when (FR-22), user/role management (FR-23), ingestion run triggering and agent-log viewing. All routes require the Admin role (NFR-S3).
- **Prototype status:** designed; implemented in Sprint 4 (seeded data is loaded by script in the prototype).

### 3.1.7 Reporting Module (EP-12)

- **Responsibilities:** verification report dashboard data (FR-09, FR-18), PDF export (FR-19), side-by-side comparison data (FR-20). PDF rendering uses WeasyPrint from the same report payload the dashboard consumes, so screen and PDF cannot diverge.
- **Prototype status:** dashboard payload implemented for available agents; PDF export in Sprint 4.

## 3.2 Data Flow Description

**Flow A — Registration and login (UC-01, UC-02).** Visitor submits name/email/password → API validates fields and password policy → password is bcrypt-hashed and stored with the Buyer role → user logs in → credentials verified against the hash → JWT access token (60 minutes) and rotating refresh token are returned → the React app stores the access token in memory and attaches it as a Bearer header; protected routes reject missing/expired tokens and Admin routes additionally check the role claim.

**Flow B — Browse, filter and view a listing (UC-05 to UC-08).** Visitor opens the marketplace → React Query requests `GET /api/v1/listings` with filter/sort/page parameters mirrored in the URL → API builds an indexed query (PostGIS for any spatial predicate), checks the Redis cache, and returns a page of listing cards → clicking a card requests `GET /api/v1/listings/{id}` → details page renders gallery, specifications, source attribution and mini-map.

**Flow C — Generate a verification report (UC-09, the core flow).** Logged-in buyer clicks "Generate Verification Report" on a details page → API creates a `verification_reports` row in `running` state → Master Orchestrator loads the listing, its scheme/developer links and coordinates, and dispatches the eight agents concurrently → each agent reads the database and/or external APIs and returns the standard JSON result → results are persisted to `agent_results` as they arrive and the dashboard renders each section as soon as it is available (NFR-P2) → an agent exceeding 20 seconds or failing after retries is marked "Unavailable" and the report still completes (NFR-R1) → the orchestrator aggregates available sub-scores into the Trust & Valuation Score with renormalised weights and a completeness label (Section 3.3) → the completed report, with explanations, data sources, LDA data date and disclaimer (NFR-U6), is returned and can be downloaded as PDF.

**Flow D — Tax calculation (UC-17).** Buyer selects buyer/seller filer status → API reads current rates from `tax_rates` → taxation module computes each component and the total → response lists every component separately with the Finance Act year and disclaimer. The same module runs inside Flow C.

**Flow E — Ingestion and LDA refresh (UC-21, UC-24).** Celery scheduler (or an administrator) triggers a run → scrapers/parsers fetch public listings or LDA list PDFs within rate limits → records are cleaned (unit/price conversion), validated, geocoded and upserted → run statistics and errors are stored → for LDA refresh, a change summary (added/removed/status-changed schemes) is produced for the admin panel, and every subsequent report shows the new list date (NFR-R3).

**Flow F — Administration (UC-22, UC-23).** Administrator edits a tax rate → API validates, writes the new rate and an audit row (admin, timestamp, old/new value) → subsequent tax calculations use the new rate. Role changes take effect on the user's next token refresh.

## 3.3 Trust & Valuation Score Design

Phase 1 named the Trust & Valuation Score but did not define its weighting. The design below fixes that gap. Weights are stored as configuration (NFR-M1) so the Product Owner can recalibrate them after beta feedback without code changes; the defaults are:

| Agent | Weight | Justification |
|---|---:|---|
| Property Verification (LDA legality) | 25 | Legality is the highest-impact risk: buying in an illegal scheme can mean total loss. It therefore carries the largest weight and a hard cap (below). |
| Hyper-Local Price Predictor (valuation) | 20 | Overpaying is the second-largest financial risk and the "Valuation" half of the score. |
| Developer Reputation | 10 | Delivery/reliability risk matters most for under-development projects. |
| Flood Risk | 10 | Environmental risk affects safety, insurability and resale value. |
| Shariah Compliance | 10 | Decisive for Islamic investors; flags require review before signing. |
| Neighbourhood & Accessibility (Livability) | 10 | Convenience and long-term desirability of the location. |
| Dynamic Taxation & Closing Costs | 10 | Rewards a complete, current and explainable total-cost picture (cost certainty), not a low tax bill. |
| Duplicate Listing Detection | 5 | Market-transparency signal; useful, but the least direct financial risk. |
| **Total** | **100** | |

**Aggregation.** Each available agent returns a sub-score `s_i` in [0, 100] with weight `w_i`. The score is the renormalised weighted mean over available agents only:

```
Trust & Valuation Score = Σ(w_i × s_i) / Σ(w_i)        over available agents
Completeness            = Σ(w_i over available agents)  (as a percentage of 100)
```

**Completeness labelling.** Completeness ≥ 80%: "Full report". 40–79%: "Partial report — provisional score" with the contributing agents named (FR-09/US-17 acceptance criteria). Below 40%: no overall score is shown; only the available sections are displayed, because a renormalised mean over a small weight would be misleading. In the Phase 2 prototype, LDA (25) + Taxation (10) + Neighbourhood (10) = 45% completeness, so the prototype correctly demonstrates a labelled partial score.

**Safety caps (override the weighted mean).**

- If the LDA agent returns **Illegal**, the overall score is capped at **39** and a critical warning is shown, regardless of other agents: a cheap, well-located plot in an illegal scheme is still a bad purchase.
- If the LDA agent is **Unavailable** or **Not Found/Needs manual review**, the score is capped at **69** and labelled provisional, because legality — the largest risk — is unverified.
- If **all** agents fail, no score is produced and an error is returned (Phase 1 test oracle).

**Explainability.** Every report shows each agent's sub-score, weight, explanation, data source and data date, plus which agents contributed (US-18, NFR-U3), and the decision-support disclaimer (NFR-U6). The score is decision support, not legal, financial or religious advice.

## 3.4 Agent Interface Contract

All worker agents implement the same contract (NFR-M2), which is what makes concurrency, timeouts, partial results and mock-based testing possible:

**Input** (assembled by the orchestrator): `listing_id`, listing fields (title, description, price, area, type, bedrooms, scheme name, developer name), coordinates, user-supplied options where relevant (filer status for taxation; instalment-plan text for Shariah review), and a per-agent deadline.

**Output** (JSON, persisted verbatim in `agent_results.output`):

```json
{
  "agent": "property_verification",
  "status": "done | unavailable | error",
  "sub_score": 0,
  "weight": 25,
  "headline": "Illegal — appears on LDA illegal schemes list",
  "explanation": "Plain-language explanation of the finding.",
  "data_source": "LDA illegal housing schemes list",
  "data_date": "2026-12-01",
  "details": { },
  "latency_ms": 0
}
```

Rules: `sub_score` is null when status is not `done`; `explanation` and `data_source` are mandatory for `done` results (FR-18); agents never throw across the contract boundary — failures are returned as `error`/`unavailable` with a reason; external calls use the shared retry/fallback helper (NFR-R2).


---

# 4. UML Diagrams

Rendered diagrams are shown below; the Mermaid source for each new Phase 2 diagram is retained in the project repository so diagrams can be versioned in Git and regenerated when the design changes. The architecture, use case and report sequence diagrams are reused from the Phase 1 SRS; the class, login/browse sequence, package, activity and state diagrams are new in Phase 2.

## 4.1 Use Case Diagram

Actors are Guest Visitor, Registered Buyer (including Overseas Investor and Islamic Investor specialisations), Administrator, and external data providers as secondary actors. The eight worker agents are internal components coordinated by the Master Orchestrator, not external actors (Phase 1, Section 3.1). Use cases UC-01 to UC-24 match Phase 1.

```mermaid
flowchart LR
    Guest([Guest Visitor])
    Buyer([Registered Buyer])
    Overseas([Overseas Investor])
    Islamic([Islamic Investor])
    Admin([Administrator])
    Ext([External Data Providers<br/>LDA, OSM, LLM APIs, portals])

    UC01([UC-01 Register Account])
    UC02([UC-02 Log In / Log Out])
    UC03([UC-03 Reset Password])
    UC04([UC-04 Manage Saved Properties])
    UC05([UC-05 Browse Listings])
    UC06([UC-06 Search and Filter])
    UC07([UC-07 View Property Details])
    UC08([UC-08 View Listings on Map])
    UC09([UC-09 Generate Verification Report])
    UC14([UC-14 Review Shariah Compliance])
    UC17([UC-17 Calculate Taxes and Closing Costs])
    UC18([UC-18 View Score Explanations])
    UC19([UC-19 Download Report as PDF])
    UC20([UC-20 Compare Properties])
    UC21([UC-21 Refresh LDA Scheme Data])
    UC22([UC-22 Update Tax Rates])
    UC23([UC-23 Manage Users and Roles])
    UC24([UC-24 Import Listings])

    Guest --> UC01
    Guest --> UC05
    Guest --> UC06
    Guest --> UC07
    Guest --> UC08
    Buyer --> UC02
    Buyer --> UC03
    Buyer --> UC04
    Buyer --> UC05
    Buyer --> UC09
    Buyer --> UC17
    Buyer --> UC18
    Buyer --> UC19
    Buyer --> UC20
    Overseas --> UC09
    Overseas --> UC19
    Islamic --> UC14
    Admin --> UC21
    Admin --> UC22
    Admin --> UC23
    Admin --> UC24
    UC09 -.->|includes UC-10 to UC-13,<br/>UC-15, UC-16 agent checks| Ext
    UC24 -.-> Ext
    UC21 -.-> Ext
```

*Figure 2. Use case diagram. UC-10 (Check Legal Status), UC-11 (Developer Reliability), UC-12 (Duplicate Listings), UC-13 (Flood Risk), UC-15 (Livability Index) and UC-16 (Fair Price) are included in UC-09 and executed by the worker agents.*

![Figure 2. Use case diagram (UC-01 to UC-24)](figures/fig02-use-case.png)

## 4.2 Class Diagram

The class diagram shows the domain model and the agent hierarchy. Persistence classes correspond to the schema in Section 5; agent classes implement the contract in Section 3.4.

```mermaid
classDiagram
    class User {
        +int user_id
        +string full_name
        +string email
        +string password_hash
        +Role role
        +register()
        +login()
        +saveProperty(listing)
    }
    class Listing {
        +int listing_id
        +string title
        +decimal price_pkr
        +float area_sqft
        +string property_type
        +int bedrooms
        +Point location
        +string scheme_name
        +string developer_name
        +string source_url
        +date posted_on
    }
    class ListingPhoto {
        +int photo_id
        +string image_url
        +string source_credit
    }
    class Developer {
        +int developer_id
        +string name
        +float reliability_score
        +string summary
    }
    class LdaScheme {
        +int scheme_id
        +string scheme_name
        +SchemeStatus scheme_status
        +date list_date
    }
    class DuplicateGroup {
        +int group_id
        +string match_basis
    }
    class SavedProperty {
        +datetime saved_at
    }
    class VerificationReport {
        +int report_id
        +float trust_valuation_score
        +float completeness_pct
        +ReportStatus status
        +datetime created_at
        +aggregate()
    }
    class AgentResult {
        +int result_id
        +string agent_name
        +AgentStatus status
        +float sub_score
        +json output
        +string explanation
        +string data_source
    }
    class TaxRate {
        +int rate_id
        +string tax_name
        +decimal rate
        +date effective_from
        +int finance_act_year
    }
    class TaxRateAudit {
        +int audit_id
        +decimal old_rate
        +decimal new_rate
        +datetime changed_at
    }
    class MasterOrchestrator {
        +runReport(listing, options) VerificationReport
        +aggregateTrustScore(results) float
    }
    class WorkerAgent {
        <<abstract>>
        +string name
        +float weight
        +run(context) AgentResult
    }
    class PropertyVerificationAgent {
        +matchSchemeName(name) LdaScheme
    }
    class DeveloperReputationAgent
    class DuplicateListingAgent {
        +findDuplicates(listing) list
    }
    class FloodRiskAgent
    class ShariahComplianceAgent {
        +flagShariahClauses(text) list
    }
    class NeighbourhoodAgent {
        +computeLivabilityIndex(distances) float
    }
    class PricePredictorAgent {
        +predictPrice(listing) decimal
    }
    class TaxationAgent {
        +calculateWithholdingTax(value, filerStatus) decimal
    }

    User "1" --> "0..*" SavedProperty : saves
    Listing "1" --> "0..*" SavedProperty : is saved in
    Listing "1" --> "0..*" ListingPhoto : has
    Developer "1" --> "0..*" Listing : built by
    LdaScheme "1" --> "0..*" Listing : located in
    DuplicateGroup "1" --> "0..*" Listing : grouped in
    User "1" --> "0..*" VerificationReport : requests
    Listing "1" --> "0..*" VerificationReport : is verified by
    VerificationReport "1" *-- "8" AgentResult : contains
    TaxRate "1" --> "0..*" TaxRateAudit : is logged in
    User "1" --> "0..*" TaxRateAudit : changes rates
    MasterOrchestrator --> "8" WorkerAgent : dispatches
    MasterOrchestrator --> VerificationReport : produces
    WorkerAgent <|-- PropertyVerificationAgent
    WorkerAgent <|-- DeveloperReputationAgent
    WorkerAgent <|-- DuplicateListingAgent
    WorkerAgent <|-- FloodRiskAgent
    WorkerAgent <|-- ShariahComplianceAgent
    WorkerAgent <|-- NeighbourhoodAgent
    WorkerAgent <|-- PricePredictorAgent
    WorkerAgent <|-- TaxationAgent
```

*Figure 3. Class diagram: domain entities, report aggregation, and the worker-agent hierarchy behind the common contract.*

![Figure 3. Class diagram](figures/fig03-class-diagram.png)

## 4.3 Sequence Diagram — Generate Verification Report (UC-09)

```mermaid
sequenceDiagram
    actor Buyer
    participant UI as React Dashboard
    participant API as FastAPI
    participant MO as Master Orchestrator (LangGraph)
    participant Agents as 8 Worker Agents
    participant DB as PostgreSQL/PostGIS
    participant EXT as External APIs (LLM, OSM)

    Buyer->>UI: Click Generate Verification Report
    UI->>API: POST /listings/{id}/verification-reports (JWT)
    API->>API: Verify token and role
    API->>DB: Create report (status=running)
    API->>MO: runReport(listing, options)
    MO->>Agents: Dispatch all 8 agents concurrently
    par Agent execution (20 s timeout each)
        Agents->>DB: Read scheme/developer/tax/amenity data
        Agents->>EXT: LLM / Overpass calls (retry x2, fallback)
        Agents-->>MO: AgentResult JSON (done)
    and Slow or failing agent
        Agents--xMO: Timeout / error after retries
        MO->>MO: Mark section Unavailable (NFR-R1)
    end
    MO->>DB: Persist agent_results as they arrive
    MO->>MO: Aggregate renormalised Trust Score + caps
    MO->>DB: Complete report (score, completeness)
    MO-->>API: Report payload
    API-->>UI: 200 report with explanations and sources
    UI-->>Buyer: Dashboard sections + partial/full label
    Buyer->>UI: Download PDF
    UI->>API: GET /verification-reports/{id}/pdf
    API-->>UI: PDF (WeasyPrint)
```

*Figure 4. Sequence diagram for generating a verification report (UC-09) and downloading it as PDF (UC-19). Sections appear as each agent finishes; a timed-out agent does not fail the report.*

![Figure 4. Sequence diagram — verification report](figures/fig04-sequence-report.png)

## 4.4 Sequence Diagram — Login and Browse/Filter Listings (UC-02, UC-05, UC-06)

```mermaid
sequenceDiagram
    actor User
    participant UI as React App
    participant API as FastAPI
    participant DB as PostgreSQL/PostGIS
    participant Cache as Redis

    User->>UI: Enter email and password
    UI->>API: POST /auth/login
    API->>DB: Fetch user by email
    API->>API: Verify bcrypt hash, check lockout
    alt Invalid credentials
        API-->>UI: 401 Invalid credentials
    else Valid
        API-->>UI: JWT access token (60 min) + refresh token
    end
    User->>UI: Open listings, set filters
    UI->>API: GET /listings?area=&min_price=&max_price=&type=&bedrooms=&page=
    API->>Cache: Check cached query
    alt Cache hit
        Cache-->>API: Cached page
    else Cache miss
        API->>DB: Indexed filter query (+ PostGIS if spatial)
        DB-->>API: Page of listings (20) + total count
        API->>Cache: Store page with TTL
    end
    API-->>UI: Listing cards (photo, price, size, location)
    User->>UI: Click a listing card
    UI->>API: GET /listings/{id}
    API-->>UI: Details, gallery, source link, coordinates
    UI-->>User: Details page with mini-map
```

*Figure 5. Sequence diagram for login (UC-02) and browsing/filtering listings (UC-05, UC-06).*

![Figure 5. Sequence diagram — login and browse/filter](figures/fig05-sequence-login-browse.png)

## 4.5 Package Diagram

```mermaid
flowchart TD
    subgraph Frontend["frontend (React)"]
        F1[pages: marketplace, details, report, compare, admin, auth]
        F2[components: ListingCard, FilterBar, MapView, ScoreGauge, AgentSection]
        F3[api client + React Query hooks]
        F4[utils: PKR lakh/crore, marla/kanal formatting]
    end
    subgraph Backend["backend (FastAPI)"]
        B1[api routes: auth, listings, reports, tax, admin]
        B2[services: auth, listings, reports, admin]
        B3[agents: orchestrator + 8 worker modules]
        B4[ingestion: scrapers, LDA parser, cleaning, geocoding]
        B5[ml: price model training and serving]
        B6[core: config, security, retry/fallback, logging]
        B7[db: SQLAlchemy models, migrations]
    end
    subgraph Infra["infrastructure"]
        I1[Docker Compose services]
        I2[GitHub Actions CI]
        I3[seed data and fixtures]
    end
    Frontend -->|REST JSON, JWT| Backend
    B1 --> B2
    B2 --> B3
    B2 --> B7
    B3 --> B6
    B4 --> B7
    B5 --> B3
    Infra --> Frontend
    Infra --> Backend
```

*Figure 6. Package diagram: front-end, back-end and infrastructure packages and their dependencies. Agent modules depend only on core utilities and the agent contract, so they can be tested and replaced independently (NFR-M2).*

![Figure 6. Package diagram](figures/fig06-package-diagram.png)

## 4.6 Activity and State Diagrams — Verification Report Lifecycle

```mermaid
flowchart TD
    Start([Buyer requests report]) --> Auth{Logged in?}
    Auth -->|No| Login[Prompt login] --> Start
    Auth -->|Yes| Create[Create report: running]
    Create --> Dispatch[Dispatch 8 agents concurrently]
    Dispatch --> Wait{All agents finished<br/>or timed out?}
    Wait -->|Agent done| Persist[Persist result, render section]
    Persist --> Wait
    Wait -->|Agent timeout/error| Unavail[Mark Unavailable]
    Unavail --> Wait
    Wait -->|Yes| Any{At least one<br/>agent done?}
    Any -->|No| Fail([Report failed: error shown])
    Any -->|Yes| Aggregate[Renormalised score + caps + completeness label]
    Aggregate --> Done([Report completed: partial or full])
    Done --> PDF[Optional PDF download]
```

*Figure 7. Activity diagram for verification report generation (UC-09), including partial-results handling.*

```mermaid
stateDiagram-v2
    [*] --> Running: report requested
    Running --> Completed: agents done/unavailable, score aggregated
    Running --> Failed: all agents failed
    Completed --> [*]
    Failed --> [*]
    state Running {
        [*] --> Dispatching
        Dispatching --> Collecting: agents running
        Collecting --> Collecting: result persisted / agent unavailable
        Collecting --> Aggregating: all settled or timed out
    }
```

*Figure 8. State diagram for a verification report. Agent results have their own states: pending, done, unavailable, error.*

![Figure 7. Activity diagram — report lifecycle](figures/fig07-activity-report.png)

![Figure 8. State diagram — verification report](figures/fig08-state-report.png)

---

# 5. Database Design (ERD)

## 5.1 ER Diagram

The schema extends the Phase 1 logical data model (Figure 5 of the SRS) with the supporting tables the design requires: `refresh_tokens`, `password_reset_tokens`, `lda_refresh_runs`, `ingestion_runs`, `ingestion_errors`, `amenity_cache` and `beta_feedback`. Embeddings are stored in Qdrant, not PostgreSQL; the listing row keeps the Qdrant point ID for traceability.

```mermaid
erDiagram
    USERS ||--o{ REFRESH_TOKENS : has
    USERS ||--o{ PASSWORD_RESET_TOKENS : has
    USERS ||--o{ SAVED_PROPERTIES : saves
    USERS ||--o{ VERIFICATION_REPORTS : requests
    USERS ||--o{ TAX_RATE_AUDIT : changes
    USERS ||--o{ BETA_FEEDBACK : submits
    LISTINGS ||--o{ LISTING_PHOTOS : has
    LISTINGS ||--o{ SAVED_PROPERTIES : "is saved in"
    LISTINGS ||--o{ VERIFICATION_REPORTS : "is verified by"
    DEVELOPERS ||--o{ LISTINGS : "built by"
    LDA_SCHEMES ||--o{ LISTINGS : "located in"
    DUPLICATE_GROUPS ||--o{ LISTINGS : "grouped in"
    VERIFICATION_REPORTS ||--|{ AGENT_RESULTS : contains
    TAX_RATES ||--o{ TAX_RATE_AUDIT : "is logged in"
    LDA_REFRESH_RUNS ||--o{ LDA_SCHEMES : updates
    INGESTION_RUNS ||--o{ INGESTION_ERRORS : records
    INGESTION_RUNS ||--o{ LISTINGS : imports

    USERS {
        bigint user_id PK
        varchar full_name
        varchar email UK
        varchar password_hash
        varchar role
        int failed_login_attempts
        timestamptz locked_until
        timestamptz created_at
    }
    LISTINGS {
        bigint listing_id PK
        varchar title
        text description
        numeric price_pkr
        double area_sqft
        varchar property_type
        int bedrooms
        int bathrooms
        varchar area_name
        varchar scheme_name
        varchar developer_name
        geography location
        varchar source_name
        varchar source_url
        date posted_on
        bigint scheme_id FK
        bigint developer_id FK
        bigint group_id FK
        varchar qdrant_point_id
        varchar status
    }
    VERIFICATION_REPORTS {
        bigint report_id PK
        bigint user_id FK
        bigint listing_id FK
        varchar status
        double trust_valuation_score
        double completeness_pct
        numeric fair_price_pkr
        timestamptz created_at
        timestamptz completed_at
    }
    AGENT_RESULTS {
        bigint result_id PK
        bigint report_id FK
        varchar agent_name
        varchar status
        double sub_score
        double weight
        text explanation
        varchar data_source
        date data_date
        jsonb output
    }
```

*Figure 9. Entity-relationship diagram (core entities shown with attributes; all tables are defined in Section 5.2).*

![Figure 9. Entity-relationship diagram (18 tables)](figures/fig09-erd.png)

## 5.2 Schema Tables

Conventions: PostgreSQL 16 with PostGIS; primary keys are `BIGINT GENERATED ALWAYS AS IDENTITY` unless stated; timestamps are `TIMESTAMPTZ` in UTC; money is `NUMERIC(14,2)` PKR; coordinates are `GEOGRAPHY(Point, 4326)` with a GiST index; enumerated values are enforced with `CHECK` constraints (kept as `VARCHAR` for migration flexibility).

### 5.2.1 `users`

| Column | Type | Constraints / notes |
|---|---|---|
| user_id | BIGINT | PK |
| full_name | VARCHAR(50) | NOT NULL, length 3–50 (US-01 acceptance criteria) |
| email | VARCHAR(254) | NOT NULL, UNIQUE, stored lower-case |
| password_hash | VARCHAR(255) | NOT NULL, bcrypt hash only (NFR-S1) |
| role | VARCHAR(10) | NOT NULL, CHECK in (`buyer`, `admin`), default `buyer` |
| failed_login_attempts | INT | NOT NULL, default 0 |
| locked_until | TIMESTAMPTZ | NULL; set after 5 failures in 15 minutes |
| is_active | BOOLEAN | NOT NULL, default true |
| created_at / updated_at | TIMESTAMPTZ | NOT NULL, default now() |

Indexes: unique index on `email`.

### 5.2.2 `refresh_tokens`

| Column | Type | Constraints / notes |
|---|---|---|
| token_id | BIGINT | PK |
| user_id | BIGINT | FK → users, NOT NULL, ON DELETE CASCADE |
| token_hash | VARCHAR(255) | NOT NULL, UNIQUE; only the hash is stored |
| expires_at | TIMESTAMPTZ | NOT NULL |
| revoked_at | TIMESTAMPTZ | NULL until logout/rotation/password change |
| created_at | TIMESTAMPTZ | NOT NULL |

Indexes: `user_id`, `expires_at`.

### 5.2.3 `password_reset_tokens`

| Column | Type | Constraints / notes |
|---|---|---|
| token_id | BIGINT | PK |
| user_id | BIGINT | FK → users, NOT NULL, ON DELETE CASCADE |
| token_hash | VARCHAR(255) | NOT NULL, UNIQUE |
| expires_at | TIMESTAMPTZ | NOT NULL; 30 minutes after issue (FR-03) |
| used_at | TIMESTAMPTZ | NULL until used; single-use |
| created_at | TIMESTAMPTZ | NOT NULL |

Indexes: `user_id`.

### 5.2.4 `developers`

| Column | Type | Constraints / notes |
|---|---|---|
| developer_id | BIGINT | PK |
| name | VARCHAR(200) | NOT NULL |
| normalised_name | VARCHAR(200) | NOT NULL, UNIQUE; for matching |
| reliability_score | DOUBLE PRECISION | NULL until analysed; CHECK 0–100 |
| summary | TEXT | NULL; LLM-assisted summary with sources in `agent_results` |
| score_updated_at | TIMESTAMPTZ | NULL |

### 5.2.5 `lda_schemes`

| Column | Type | Constraints / notes |
|---|---|---|
| scheme_id | BIGINT | PK |
| scheme_name | VARCHAR(300) | NOT NULL, as published by LDA |
| normalised_name | VARCHAR(300) | NOT NULL; indexed for fuzzy matching |
| developer_name | VARCHAR(200) | NULL, where published |
| scheme_status | VARCHAR(20) | NOT NULL, CHECK in (`approved`, `under_process`, `illegal`) |
| list_date | DATE | NOT NULL; date of the LDA list used (NFR-R3) |
| source_url | TEXT | NULL; provenance of the list |
| refresh_run_id | BIGINT | FK → lda_refresh_runs, NULL for seed data |
| created_at / updated_at | TIMESTAMPTZ | NOT NULL |

Indexes: `normalised_name` (trigram GIN for fuzzy search), `scheme_status`. Unique constraint on (`normalised_name`, `scheme_status`, `list_date`) to prevent duplicate imports.

### 5.2.6 `lda_refresh_runs`

| Column | Type | Constraints / notes |
|---|---|---|
| run_id | BIGINT | PK |
| triggered_by | BIGINT | FK → users, NULL for scheduled runs |
| status | VARCHAR(20) | CHECK in (`running`, `completed`, `failed`) |
| list_date | DATE | Date of the LDA lists processed |
| added_count / removed_count / status_changed_count | INT | Change summary (FR-21) |
| error_message | TEXT | NULL |
| started_at / finished_at | TIMESTAMPTZ | |

### 5.2.7 `duplicate_groups`

| Column | Type | Constraints / notes |
|---|---|---|
| group_id | BIGINT | PK |
| match_basis | TEXT | NOT NULL; thresholds/evidence summary |
| created_at | TIMESTAMPTZ | NOT NULL |

### 5.2.8 `listings`

| Column | Type | Constraints / notes |
|---|---|---|
| listing_id | BIGINT | PK |
| title | VARCHAR(300) | NOT NULL |
| description | TEXT | NULL |
| price_pkr | NUMERIC(14,2) | NOT NULL, CHECK > 0 |
| area_sqft | DOUBLE PRECISION | NOT NULL, CHECK > 0; converted from marla/kanal |
| area_original_value | DOUBLE PRECISION | NULL; as advertised |
| area_original_unit | VARCHAR(10) | CHECK in (`marla`, `kanal`, `sqft`, `sqyd`) |
| property_type | VARCHAR(20) | NOT NULL, CHECK in (`house`, `plot`, `flat`, `commercial`) |
| bedrooms | INT | NULL for plots; CHECK 0–20 |
| bathrooms | INT | NULL; CHECK 0–20 |
| area_name | VARCHAR(150) | NOT NULL; society/locality for filters |
| scheme_name | VARCHAR(300) | NULL; as advertised, matched by LDA agent |
| developer_name | VARCHAR(200) | NULL; as advertised |
| location | GEOGRAPHY(Point,4326) | NULL until geocoded; GiST index |
| latitude / longitude | DOUBLE PRECISION | NULL; denormalised for API responses |
| source_name | VARCHAR(100) | NOT NULL; portal/agency credit (NFR-L2) |
| source_url | TEXT | NOT NULL; link to original listing |
| source_listing_id | VARCHAR(150) | NULL; unique per source for upsert |
| posted_on | DATE | NULL |
| scheme_id | BIGINT | FK → lda_schemes, NULL until matched |
| developer_id | BIGINT | FK → developers, NULL until matched |
| group_id | BIGINT | FK → duplicate_groups, NULL until grouped |
| qdrant_point_id | VARCHAR(64) | NULL until embedded |
| ingestion_run_id | BIGINT | FK → ingestion_runs, NULL for seed data |
| status | VARCHAR(20) | CHECK in (`active`, `stale`, `removed`), default `active` |
| created_at / updated_at | TIMESTAMPTZ | NOT NULL |

Indexes: GiST on `location`; B-tree on `area_name`, `price_pkr`, `area_sqft`, `property_type`, `bedrooms`, `posted_on`, `status`; unique on (`source_name`, `source_listing_id`) where not null; trigram GIN on `title`/`scheme_name` for search and matching.

### 5.2.9 `listing_photos`

| Column | Type | Constraints / notes |
|---|---|---|
| photo_id | BIGINT | PK |
| listing_id | BIGINT | FK → listings, NOT NULL, ON DELETE CASCADE |
| image_url | TEXT | NOT NULL |
| source_credit | VARCHAR(200) | NULL; attribution (NFR-L2) |
| sort_order | INT | NOT NULL, default 0 |

Indexes: `listing_id`.

### 5.2.10 `saved_properties`

| Column | Type | Constraints / notes |
|---|---|---|
| user_id | BIGINT | FK → users, part of PK, ON DELETE CASCADE |
| listing_id | BIGINT | FK → listings, part of PK, ON DELETE CASCADE |
| saved_at | TIMESTAMPTZ | NOT NULL, default now() |

Primary key: (`user_id`, `listing_id`).

### 5.2.11 `verification_reports`

| Column | Type | Constraints / notes |
|---|---|---|
| report_id | BIGINT | PK |
| user_id | BIGINT | FK → users, NOT NULL |
| listing_id | BIGINT | FK → listings, NOT NULL |
| status | VARCHAR(20) | CHECK in (`running`, `completed`, `failed`) |
| trust_valuation_score | DOUBLE PRECISION | NULL until completed; CHECK 0–100 |
| completeness_pct | DOUBLE PRECISION | NULL until completed; CHECK 0–100 |
| score_label | VARCHAR(20) | CHECK in (`full`, `partial`, `insufficient`, `capped_illegal`, `provisional`) |
| fair_price_pkr | NUMERIC(14,2) | NULL until price agent completes |
| options | JSONB | Request options (filer status, plan text reference) |
| created_at / completed_at | TIMESTAMPTZ | |

Indexes: `user_id`, `listing_id`, `created_at`.

### 5.2.12 `agent_results`

| Column | Type | Constraints / notes |
|---|---|---|
| result_id | BIGINT | PK |
| report_id | BIGINT | FK → verification_reports, NOT NULL, ON DELETE CASCADE |
| agent_name | VARCHAR(50) | NOT NULL; one of the eight agent identifiers |
| status | VARCHAR(20) | CHECK in (`done`, `unavailable`, `error`) |
| sub_score | DOUBLE PRECISION | NULL unless done; CHECK 0–100 |
| weight | DOUBLE PRECISION | NOT NULL; weight applied at aggregation time |
| headline | VARCHAR(300) | NULL |
| explanation | TEXT | Mandatory when status = `done` (FR-18) |
| data_source | VARCHAR(200) | Mandatory when status = `done` (FR-18) |
| data_date | DATE | NULL; e.g. LDA list date |
| output | JSONB | NOT NULL; full agent contract payload |
| latency_ms | INT | NULL |
| created_at | TIMESTAMPTZ | NOT NULL |

Indexes: `report_id`; unique on (`report_id`, `agent_name`).

### 5.2.13 `tax_rates`

| Column | Type | Constraints / notes |
|---|---|---|
| rate_id | BIGINT | PK |
| tax_name | VARCHAR(100) | NOT NULL; e.g. `advance_tax_purchase_236k_filer` |
| rate | NUMERIC(8,5) | NOT NULL, CHECK ≥ 0; stored as a fraction |
| fixed_amount_pkr | NUMERIC(14,2) | NULL; for fixed-fee components |
| finance_act_year | INT | NOT NULL |
| effective_from | DATE | NOT NULL |
| effective_to | DATE | NULL; NULL means currently effective |
| updated_by | BIGINT | FK → users, NULL for seed data |
| updated_at | TIMESTAMPTZ | NOT NULL |

Indexes: `tax_name`, `effective_from`. Only one currently-effective row per `tax_name` is enforced in the service layer and audited.

### 5.2.14 `tax_rate_audit`

| Column | Type | Constraints / notes |
|---|---|---|
| audit_id | BIGINT | PK |
| rate_id | BIGINT | FK → tax_rates, NOT NULL |
| changed_by | BIGINT | FK → users, NOT NULL (FR-22) |
| old_rate | NUMERIC(8,5) | NULL on first insert |
| new_rate | NUMERIC(8,5) | NOT NULL |
| changed_at | TIMESTAMPTZ | NOT NULL, default now() |

### 5.2.15 `ingestion_runs`

| Column | Type | Constraints / notes |
|---|---|---|
| run_id | BIGINT | PK |
| source_name | VARCHAR(100) | NOT NULL |
| triggered_by | BIGINT | FK → users, NULL for scheduled runs |
| status | VARCHAR(20) | CHECK in (`running`, `completed`, `failed`, `partial`) |
| fetched_count / inserted_count / updated_count / rejected_count | INT | NOT NULL, default 0 |
| error_message | TEXT | NULL |
| started_at / finished_at | TIMESTAMPTZ | |

### 5.2.16 `ingestion_errors`

| Column | Type | Constraints / notes |
|---|---|---|
| error_id | BIGINT | PK |
| run_id | BIGINT | FK → ingestion_runs, NOT NULL, ON DELETE CASCADE |
| source_record_ref | VARCHAR(300) | NULL; URL or source ID of the rejected record |
| error_type | VARCHAR(100) | NOT NULL; e.g. `validation`, `geocoding`, `parse` |
| error_detail | TEXT | NOT NULL |
| created_at | TIMESTAMPTZ | NOT NULL |

Indexes: `run_id`.

### 5.2.17 `amenity_cache`

| Column | Type | Constraints / notes |
|---|---|---|
| cache_id | BIGINT | PK |
| lat_rounded | NUMERIC(9,5) | NOT NULL; coordinates rounded to ~100 m grid |
| lng_rounded | NUMERIC(9,5) | NOT NULL |
| amenity_type | VARCHAR(30) | CHECK in (`school`, `hospital`, `mosque`, `market`, `transport`) |
| nearest_name | VARCHAR(300) | NULL |
| distance_m | DOUBLE PRECISION | NULL when none within radius |
| source | VARCHAR(50) | NOT NULL, default `openstreetmap_overpass` |
| fetched_at | TIMESTAMPTZ | NOT NULL; entries expire after a configured TTL |

Unique constraint on (`lat_rounded`, `lng_rounded`, `amenity_type`) (NFR-P5).

### 5.2.18 `beta_feedback`

| Column | Type | Constraints / notes |
|---|---|---|
| feedback_id | BIGINT | PK |
| user_id | BIGINT | FK → users, NULL for anonymous beta feedback |
| listing_id | BIGINT | FK → listings, NULL |
| rating | INT | NULL; CHECK 1–5 |
| message | TEXT | NOT NULL |
| created_at | TIMESTAMPTZ | NOT NULL |

Supports the beta test with in-app feedback form (PB-33, Sprint 5).

**Qdrant collection (non-relational):** `listing_embeddings` — one point per listing, vector from the chosen sentence-embedding model, payload `{listing_id, area_name, property_type, price_pkr, area_sqft}` for filtered similarity search by the Duplicate Listing Detector.


---

# 6. API Design

The API is a versioned REST/JSON contract over HTTPS. Conventions:

- Base path `/api/v1`; request/response bodies are JSON unless stated (PDF download).
- Authentication is a JWT Bearer access token (60-minute expiry, NFR-S1). Auth column values: **Public**, **Buyer** (any authenticated user), **Admin**.
- Errors use a consistent envelope: `{ "error": { "code": "string", "message": "string", "fields": { } } }` with standard HTTP status codes (400 validation, 401 unauthenticated, 403 forbidden, 404 not found, 409 conflict, 429 rate-limited, 500 server error).
- List endpoints accept `page` and `page_size` (default 20, max 100) and return `{ "items": [...], "page": n, "page_size": n, "total": n }`.
- Prices are returned as numeric PKR plus a preformatted lakh/crore string; sizes as square feet plus marla/kanal equivalents (NFR-U5).

| # | Method | Endpoint | Auth | Input | Output |
|---|---|---|---|---|---|
| A1 | POST | `/api/v1/auth/register` | Public | `{full_name, email, password, confirm_password}` | `201 {user_id, email, role}`; `409` if email exists; `400` field errors |
| A2 | POST | `/api/v1/auth/login` | Public | `{email, password}` | `200 {access_token, refresh_token, token_type, expires_in, user}`; `401` invalid credentials; `429` locked |
| A3 | POST | `/api/v1/auth/refresh` | Public (refresh token) | `{refresh_token}` | `200 {access_token, refresh_token}` (rotated) |
| A4 | POST | `/api/v1/auth/logout` | Buyer | `{refresh_token}` | `204` (refresh token revoked) |
| A5 | POST | `/api/v1/auth/password-reset/request` | Public | `{email}` | `200 {message}` (always generic, no account enumeration); reset email sent if account exists |
| A6 | POST | `/api/v1/auth/password-reset/confirm` | Public | `{token, new_password, confirm_password}` | `200 {message}`; `400` expired/used token |
| A7 | GET | `/api/v1/users/me` | Buyer | — | `200 {user_id, full_name, email, role}` |
| A8 | GET | `/api/v1/users/me/saved-properties` | Buyer | `page, page_size` | `200` paginated listing cards |
| A9 | POST | `/api/v1/users/me/saved-properties` | Buyer | `{listing_id}` | `201 {listing_id, saved_at}` |
| A10 | DELETE | `/api/v1/users/me/saved-properties/{listing_id}` | Buyer | — | `204` |
| L1 | GET | `/api/v1/listings` | Public | Query: `area, min_price, max_price, min_area_marla, max_area_marla, property_type, bedrooms, search, sort (price_asc, price_desc, size, newest), page, page_size` | `200` paginated listing cards (photo, price, size, location, type, bedrooms, posted date, source) |
| L2 | GET | `/api/v1/listings/map` | Public | Same filters as L1 plus `bbox` (map bounds) | `200 {items: [{listing_id, latitude, longitude, price_pkr, title}]}` for markers/clustering |
| L3 | GET | `/api/v1/listings/{listing_id}` | Public | — | `200` full details: gallery, specifications, description, source link/credit, coordinates, scheme/developer names |
| L4 | GET | `/api/v1/listings/areas` | Public | — | `200 {areas: [...]}` for the searchable area filter |
| L5 | POST | `/api/v1/listings/compare` | Buyer | `{listing_ids: [2–3 ids]}` | `200` side-by-side listing + latest report summary per listing |
| L6 | GET | `/api/v1/listings/{listing_id}/duplicates` | Buyer | — | `200 {group_id, duplicates: [listing cards], match_basis}` |
| L7 | GET | `/api/v1/listings/{listing_id}/neighbourhood` | Buyer | — | `200` Livability Index, per-amenity nearest name/distance/sub-score, data source |
| L8 | POST | `/api/v1/listings/{listing_id}/legal-status` | Buyer | `{}` (uses listing scheme/developer names) | `200 {status, badge, matched_scheme, similarity, list_date, explanation}` |
| L9 | POST | `/api/v1/listings/{listing_id}/price-estimate` | Buyer | `{}` | `200 {estimated_price_pkr, range, label, factors, confidence}` |
| R1 | POST | `/api/v1/listings/{listing_id}/verification-reports` | Buyer | `{buyer_filer_status, seller_filer_status, instalment_plan_text?}` | `201` report object: status, Trust & Valuation Score, completeness, label, per-agent results with explanations/sources |
| R2 | GET | `/api/v1/verification-reports/{report_id}` | Buyer (owner) / Admin | — | `200` report object as R1 |
| R3 | GET | `/api/v1/users/me/verification-reports` | Buyer | `page, page_size` | `200` paginated report summaries |
| R4 | GET | `/api/v1/verification-reports/{report_id}/pdf` | Buyer (owner) / Admin | — | `200 application/pdf` report file |
| T1 | POST | `/api/v1/tax/calculate` | Public | `{property_value_pkr, buyer_filer_status, seller_filer_status}` | `200 {components: [{name, section, rate, amount}], total, finance_act_year, disclaimer}` |
| T2 | GET | `/api/v1/tax/rates` | Public | — | `200` currently effective rates with Finance Act year |
| S1 | POST | `/api/v1/shariah/review` | Buyer | `{instalment_plan_text}` | `200 {flags: [{clause, category, severity, explanation}], sub_score, disclaimer}` |
| D1 | GET | `/api/v1/developers/{developer_id}` | Public | — | `200 {name, reliability_score, summary, score_updated_at}` |
| AD1 | POST | `/api/v1/admin/lda/refresh` | Admin | `{}` | `202 {run_id, status}`; refresh runs as a Celery task |
| AD2 | GET | `/api/v1/admin/lda/refresh-runs` | Admin | `page, page_size` | `200` runs with added/removed/status-changed counts |
| AD3 | GET | `/api/v1/admin/tax-rates` | Admin | — | `200` all rates incl. history |
| AD4 | PUT | `/api/v1/admin/tax-rates/{rate_id}` | Admin | `{rate, finance_act_year, effective_from}` | `200` updated rate; audit row written |
| AD5 | GET | `/api/v1/admin/users` | Admin | `search, role, page, page_size` | `200` paginated users |
| AD6 | PATCH | `/api/v1/admin/users/{user_id}/role` | Admin | `{role}` | `200` updated user |
| AD7 | POST | `/api/v1/admin/ingestion/run` | Admin | `{source_name}` | `202 {run_id, status}` |
| AD8 | GET | `/api/v1/admin/ingestion/runs` | Admin | `page, page_size` | `200` runs with fetched/inserted/updated/rejected counts |
| AD9 | GET | `/api/v1/admin/agent-logs` | Admin | `agent_name, status, page, page_size` | `200` recent agent results with latency/status for diagnosis |
| F1 | POST | `/api/v1/feedback` | Public/Buyer | `{rating?, message, listing_id?}` | `201 {feedback_id}` (beta feedback, PB-33) |
| H1 | GET | `/api/v1/health` | Public | — | `200 {status, database, redis, qdrant}` for deployment checks |

**Prototype coverage.** Implemented in the Phase 2 prototype: A1, A2, A7, L1, L3, L4, L8, L7, T1, T2, R1/R2 (partial agents), H1. The remaining endpoints are designed here and delivered in the sprints shown in Section 2.

---

# 7. UI/UX Design (Prototypes)

## 7.1 Design Principles

- A buyer reaches a property's verification report from the listings page in no more than three clicks (NFR-U1): listings → details → Generate Verification Report.
- Responsive from 360 px (mobile) to 1920 px (desktop) (NFR-U2); WCAG 2.1 AA colour contrast (NFR-U4); status is never conveyed by colour alone — every badge also carries a text label.
- Prices in PKR with lakh/crore formatting; sizes in marla/kanal with square-foot equivalents (NFR-U5).
- Every score shows a plain-language explanation, its data source and, where relevant, the data date (NFR-U3); every report shows the decision-support disclaimer (NFR-U6).
- Legal status badges: Approved (green), Under Process (amber), Illegal (red, with critical warning), Not Found (grey), Needs Manual Review (amber outline) — per US-09 acceptance criteria.

## 7.2 Navigation Flow

```mermaid
flowchart TD
    Home[Home / Listings Marketplace] --> Filters[Search and Filters]
    Home --> Map[Map View]
    Home --> Card[Listing Card]
    Filters --> Card
    Map --> Card
    Card --> Details[Property Details]
    Details --> Legal[Check Legal Status]
    Details --> Tax[Taxes and Closing Costs]
    Details --> Report[Verification Report Dashboard]
    Report --> PDF[Download PDF]
    Details --> Save[Save Property]
    Details --> Compare[Compare up to 3]
    Home --> Login[Login]
    Login --> Register[Register]
    Login --> Forgot[Forgot Password]
    Login --> Saved[Saved Properties]
    Login --> MyReports[My Reports]
    MyReports --> Report
    Login -->|Admin role| Admin[Admin Panel]
    Admin --> LDA[LDA Refresh]
    Admin --> Rates[Tax Rates]
    Admin --> Users[Users and Roles]
    Admin --> Logs[Ingestion and Agent Logs]
```

*Figure 10. Navigation flow. Guest visitors can browse, filter, map and view details; saving, reports, comparison and Shariah review require login; admin screens require the Admin role.*

![Figure 10. Navigation flow](figures/fig10-navigation-flow.png)

## 7.3 Screens

Screenshots below were captured from the running Phase 2 prototype on 31 December 2026. All listings, LDA scheme statuses, amenity distances and tax rates shown are **seeded sample/demo data**, labelled as such in the interface; they are not live portal listings, official LDA lists, or current FBR rates. Screens not yet implemented are shown as clearly labelled design wireframes with the sprint in which the real screen will be captured.

### 7.3.1 Listings Marketplace (US-05, US-06)

Header with PROPLISTIX branding, search box, Login/Register or user menu; filter bar (area/society searchable dropdown, price range, size range, property type, bedrooms, sort); responsive card grid (photo, price in lakh/crore, size, area, type, bedrooms/bathrooms, posting date, source credit); pagination (20 per page); empty state "No properties match your filters" with Clear Filters; invalid price-range message. Filters are reflected in the URL.

![Figure 11. Listings Marketplace (prototype screenshot, seeded demo listings)](figures/fig11-listings.png)

*Figure 11. Listings Marketplace from the running prototype: 12 seeded demo listings, search/filter/sort bar, PKR lakh/crore prices, marla/kanal sizes, demo-data labelling and source credit on every card (US-05, US-06).*

### 7.3.2 Map View (US-08)

Leaflet map of Lahore with clustered listing markers synchronised with the active filters; clicking a marker shows a mini-card linking to details. The prototype details page links to the listing location on OpenStreetMap; the full in-app map view is Sprint 1, so Figure 12 is a design wireframe, not a screenshot.

![Figure 12. Map View design wireframe (Sprint 1)](figures/fig12-map-wireframe.png)

*Figure 12. Map View design wireframe (US-08, Sprint 1). Not yet implemented; the prototype currently links out to OpenStreetMap from the details page.*

### 7.3.3 Property Details (US-07)

Photo gallery, price and size summary, full specifications table, description, source attribution with link to the original listing, mini-map, legal-status check action, taxes section entry, Save and Compare actions, and the primary "Generate Verification Report" call to action.

![Figure 13. Property Details (prototype screenshot, seeded demo listing)](figures/fig13-details.png)

*Figure 13. Property Details from the running prototype (seeded demo listing): price/size summary, specifications, scheme/developer, source attribution, OpenStreetMap location link, Save action and the primary Generate Verification Report call to action (US-07).*

### 7.3.4 Verification Report Dashboard (US-17, US-18)

Trust & Valuation Score gauge (0–100) with Full/Partial/Provisional label and completeness percentage; one card per agent showing status (Done/Unavailable), sub-score, weight, headline, explanation, data source and data date; critical red warning banner when the scheme is Illegal; per-agent progress indicators while running; disclaimer footer; Download PDF button (Sprint 4). In the prototype, LDA, Taxation and Neighbourhood cards show real results and the other five show "Unavailable" with the reason.

![Figure 14. Verification Report — Approved example (prototype screenshot, sample data)](figures/fig14-report-approved.png)

*Figure 14. Verification Report from the running prototype for a seeded DHA Phase 6 listing: partial Trust & Valuation Score 89/100 from the 3 live agents (Property Verification: Approved; Neighbourhood Livability 78/100; Taxation), with the other five agents shown as Unavailable and the partial-score basis stated (US-17, US-18; NFR-R1). Sample data.*

![Figure 14b. Verification Report — Illegal example (prototype screenshot, sample data)](figures/fig14b-report-illegal.png)

*Figure 14b. The same report for a seeded listing in a scheme on the sample illegal list: Illegal badge with critical warning, non-filer tax calculation, and the Trust Score capped at 24/100. Sample data — not an official LDA determination.*

### 7.3.5 Taxes and Closing Costs (US-16)

Buyer/seller filer-status selectors; itemised components (Section 236K purchase tax, Section 236C sale tax, other configured duties/fees), total, Finance Act year, and "Estimates only; confirm with a tax adviser" disclaimer.

![Figure 15. Dynamic Taxation and Closing Costs card (prototype screenshot crop, sample rates)](figures/fig15-tax-card.png)

*Figure 15. Taxes and Closing Costs as shown in the prototype report (crop of Figure 14): itemised Section 236K purchase tax, stamp duty and registration fee from the configurable rates table, buyer total, total including price, seller Section 236C estimate shown separately, and the estimates-only disclaimer (US-16). Rates shown are sample/prototype values; the verified Finance Act 2026 rates (Section 3.1.4, reference [8]) replace them in the Sprint 1 configuration update.*

### 7.3.6 Register and Login (US-01, US-02)

Registration: full name, email, password and confirm password with show/hide eye icons, field-level validation messages, duplicate-email message. Login: email/password, forgot-password link, generic invalid-credentials message, lockout message after repeated failures. Successful login redirects Buyers to listings and Admins to the admin panel.

![Figure 16. Register (prototype screenshot)](figures/fig16-register.png)

*Figure 16. Register screen from the running prototype: full name, email, password and confirm password with show/hide control and the SRS password rule stated (US-01).*

![Figure 17. Login (prototype screenshot)](figures/fig17-login.png)

*Figure 17. Login screen from the running prototype (US-02). Invalid credentials return a generic message; repeated failures trigger lockout.*

### 7.3.7 Compare Properties (US-23, Sprint 4)

Side-by-side table of up to three listings: photo, price, size, area, legal status, fair-price label, Livability Index, Trust & Valuation Score and total closing cost, with the best value per row highlighted.

![Figure 18. Compare Properties design wireframe (Sprint 4)](figures/fig18-compare-wireframe.png)

*Figure 18. Compare Properties design wireframe (US-23, Sprint 4). Not yet implemented.*

### 7.3.8 Admin Panel (US-20, US-21, US-22, Sprint 4)

Dashboard cards for LDA data (last refresh, list date, Refresh button, change summary), tax rates (editable table with Finance Act year and audit history), users and roles, ingestion runs and agent logs with status/latency.

![Figure 19. Admin Panel design wireframe (Sprint 4)](figures/fig19-admin-wireframe.png)

*Figure 19. Admin Panel design wireframe (US-20, US-21, US-22, Sprint 4). Not yet implemented.*

### 7.3.9 Saved Properties and My Reports (US-04, Sprints 1/4)

Grid of saved listing cards with remove action; list of past verification reports with score, date and link back to the dashboard/PDF.

![Figure 20. Saved Properties / My Reports design wireframe](figures/fig20-saved-wireframe.png)

*Figure 20. Saved Properties / My Reports design wireframe. The prototype already implements saving/favouriting (US-04, heart toggle and saved-properties page, covered by API tests); My Reports history is Sprint 4.*


---

# 8. Sprint-wise Design Evolution

The design has evolved through proposal, Phase 1 (SRS) and Phase 2 (this SDS). The table records what was designed at each stage and what changed, including corrections made during Phase 2 self-review.

| Stage | Features / artefacts designed | Improvements and changes |
|---|---|---|
| Proposal | Ten-agent verification concept, including a Broker Authenticity Agent; verification of listings brought from external portals. | Initial concept approved with written idea-defence feedback from the Project Office (03/09/2026): similar products exist; problem defined clearly but legal issues expected; add/integrate LDA and PLRA (see Previous Phases Feedback). |
| Phase 1 — Sprint 0 (SRS) | Product vision, 13 epics (EP-01 to EP-13), 33 backlog items, 24 user stories (134 points), use cases UC-01 to UC-24, FR-01 to FR-24, NFRs, layered architecture, logical data model, deployment view, risk analysis. | Broker Authenticity Agent removed (no public broker register; CNIC/NTN privacy under PECA 2016) → nine agents total. Full Property Listings Marketplace added (EP-03) so users discover and verify in one place. Legal check scoped to scheme/developer name matching; price model scoped to asking prices; Shariah output scoped to review flags; flood risk scoped to an indicative score. |
| Phase 2 — Sprint 0 (SDS, this document) | Module decomposition, agent interface contract, Trust & Valuation Score weighting with renormalisation and safety caps, class/package/activity/state diagrams, complete schema (18 tables), full API contract (38 endpoints), UI prototypes and navigation flow, test design, revised 6-sprint plan. Prototype vertical slice: marketplace UI, authentication, LDA/taxation/neighbourhood agents. | Trust Score weights defined (were undefined in Phase 1). Schema completed with auth-token, ingestion, LDA-refresh, amenity-cache and feedback tables. Sprint plan re-baselined from 18 sprints to 6 to match Phase 3/4 templates. Partial-results behaviour (NFR-R1) turned from a requirement into a demonstrated prototype behaviour. |
| Sprint 1 (22 Feb–14 Mar 2027, planned) | Foundation completion: PostgreSQL/PostGIS, official LDA list import, map view, ingestion pipeline v1, marketplace completion, password reset. | Design feedback from prototype use; schema/API adjustments recorded here in Phase 3. |
| Sprint 2 (15 Mar–4 Apr 2027, planned) | XGBoost price predictor, duplicate detector, live Overpass livability; buyer survey/interviews. Phase 3 document preparation 5–26 Apr, submission 27–29 Apr 2027. | Model features/thresholds tuned on real collected data; R²/MAE/MAPE reported; user-research findings incorporated into UI and score explanations. |
| Sprint 3 (30 Apr–16 May 2027, planned) | Developer reputation, flood risk, Shariah validator. | LLM prompts/rules refined; fallback behaviour verified under free-tier limits. |
| Sprint 4 (17–31 May 2027, planned) | Full orchestration, PDF report, comparison, admin panel. Phase 4 document submission 1–3 Jun 2027. | Trust Score weights reviewed with Product Owner against complete-agent reports. |
| Sprint 5 (4–12 Jun 2027, planned) | Beta feedback, deployment hardening, final presentation 12 Jun 2027. | Beta feedback triaged into fixes; weights/thresholds recalibrated; release criteria checked. |
| Sprint 6 (13–20 Jun 2027, planned) | Final fixes and documentation buffer before 8th-semester examinations from 21 Jun 2027. | Defect fixes only; no new scope. |

---

# 9. Unit and Integration Testing

**Goal.** Show how individual modules are tested on their own, and how modules are connected and tested together as the system is integrated. Test design below extends the Phase 1 unit-test plan (Section 5.2 of the SRS) to the Phase 2 prototype modules. **Measured results from the prototype test run of 31 December 2026 are given in Tables T1 and T2 below; only numbers from that run are claimed.**

**Approach.** Backend unit tests use PyTest (with pytest-asyncio for the orchestrator); front-end component tests use Jest with React Testing Library. External dependencies (PostgreSQL, Overpass, LLM APIs, Qdrant) are mocked or stubbed in unit tests so tests are deterministic. Integration tests run against a Dockerised PostgreSQL/PostGIS test database with seeded fixtures. All tests run in GitHub Actions on every pull request; core agent logic targets at least 70% unit-test coverage (NFR-M3).

### Unit Test Design

| Module / unit | Framework | Linked story | Test design (valid / invalid / edge) | Oracle |
|---|---|---|---|---|
| `match_scheme_name()` — Property Verification | PyTest | US-09 | Valid: exact illegal/approved scheme names. Invalid: empty string, None. Edge: misspelling, extra spaces, mixed case, abbreviation variants, name matching nothing, ambiguous near-matches. | Similarity ≥ 0.85 returns correct status; uncertain returns Needs Manual Review with closest matches; no match returns Not Found; empty input raises ValueError. |
| `calculate_withholding_tax()` / tax breakdown — Taxation | PyTest | US-16 | Valid: PKR 10,000,000 filer and non-filer, both sections. Invalid: negative value, unknown filer status. Edge: value 0, very large value, missing rate configuration. | Amount equals value × fixture rate rounded to nearest rupee; components itemised with Finance Act year; invalid input raises ValueError. |
| `compute_livability_index()` — Neighbourhood | PyTest | US-14 | Valid: distances for all five amenity types. Invalid: negative distance. Edge: missing amenity, all amenities at 0 m, amenity beyond search radius. | Index in [0,100]; closer amenities score higher; missing amenity gets lowest category sub-score without crashing. |
| `aggregate_trust_score()` — Orchestrator | PyTest + pytest-asyncio | US-17 | Valid: eight agent results. Partial: three done, five unavailable. Edge: one agent times out, all agents fail, Illegal LDA result, LDA unavailable, malformed agent JSON. | Renormalised weighted mean over available agents; completeness and label correct; Illegal caps at 39; LDA unavailable caps at 69; all-fail returns error, not a crash. |
| `validate_registration()` / password policy — Auth | PyTest | US-01 | Valid: name, user@example.com, Passw0rd!. Invalid: malformed email, password without digit/uppercase/special character, mismatched confirm. Edge: 8- and 20-character passwords, 254-character email, duplicate email. | Valid only when all rules pass; otherwise the specific field error; duplicate email returns the specified message. |
| Login lockout — Auth | PyTest | US-02 | Valid credentials; wrong password; unregistered email; five failures within 15 minutes; correct password during lockout. | Generic invalid-credentials message (no enumeration); lockout after 5 failures; JWT issued with 60-minute expiry on success. |
| Listing filter query builder — Marketplace API | PyTest | US-06 | Single filters; combined filters; invalid price range (min > max); empty result set; pagination boundaries. | Correct subset returned; invalid range rejected with specified message; empty set returns empty page, not an error. |
| `predict_price()` — Price Predictor (Sprint 2) | PyTest | US-15 | Valid: 10-marla house in known locality. Invalid: missing area, unknown type. Edge: 1 marla, 20 kanal, unseen locality. | Positive PKR estimate with over/fair/under label; missing fields raise validation error; unseen locality falls back with low-confidence warning. Held-out R²/MAE/MAPE reported separately (NFR-A1). |
| `find_duplicates()` — Duplicate Detector (Sprint 2) | PyTest (Qdrant mocked) | US-11 | Same area/location/near-identical text; same text different size; same location different text; listing without text. | Only ads passing text and metadata thresholds are grouped. |
| `flag_shariah_clauses()` — Shariah Validator (Sprint 3) | PyTest (LLM mocked) | US-13 | Compounding late-penalty clause; clean clause; empty text; very long contract; Roman Urdu clause. | Penalty clause flagged as possible Riba with explanation; clean clause unflagged; empty input returns "No text provided". |
| `ListingCard` component — Marketplace UI | Jest + React Testing Library | US-05 | Listing with photo/price/size; missing photo; very long title; price formatting cases (lakh/crore). | Price in PKR lakh/crore format; placeholder image when photo missing; long titles truncated. |
| Report dashboard components — UI | Jest + React Testing Library | US-17, US-18 | Full report; partial report (3 done, 5 unavailable); Illegal warning; missing explanation fields. | Score, completeness label and per-agent sections render; Unavailable sections shown with reason; critical warning displayed for Illegal. |

**Table T1. Measured unit/API test results — prototype run, 31 December 2026**
(`cd backend && ../.venv/bin/python -m pytest -q --cov=app` → **50 passed, 0 failed**; backend `app` package coverage **90%**, 429 statements, 42 missed.)

| Module / unit | Framework | Test cases run | Pass / Fail | Notes |
|---|---|---:|---|---|
| Property Verification — `match_scheme_name()` + agent contract (US-09) | PyTest | 10 | 10 / 0 | Exact illegal/approved/under-process matches, misspelling/case/spacing, suffix handling, Not Found, uncertain → Needs Manual Review, empty/None raises. Coverage: `property_verification.py` 88%. |
| Taxation — `calculate_withholding_tax()`, closing costs, agent contract (US-16) | PyTest | 8 | 8 / 0 | Filer/non-filer, Sections 236K/236C, zero and very large values, invalid inputs raise, disclaimer present. Coverage: `taxation.py` 95%. |
| Neighbourhood — `compute_livability_index()` + agent contract (US-14) | PyTest | 5 | 5 / 0 | All-close scores 100, closer scores higher, missing amenity lowest sub-score without crash, negative distance raises. Coverage: `neighbourhood.py` 100%. |
| Orchestrator — `aggregate_trust_score()` (US-17) | PyTest | 4 | 4 / 0 | Renormalisation over available agents only, Illegal cap, all-unavailable returns no score (not a crash), malformed results ignored. Coverage: `orchestrator.py` 95%. |
| Authentication — `validate_registration()`, password policy, hashing (US-01, US-02) | PyTest | 12 | 12 / 0 | Valid case, 9 invalid-field cases, confirm-password mismatch, bcrypt hash round-trip. Coverage: `security.py` 92%. |
| API integration — health, register/login, listings/filters/details, verification reports, saved properties (US-01, US-02, US-04 to US-07, US-09, US-14, US-16, US-17) | PyTest (FastAPI TestClient) | 11 | 11 / 0 | Duplicate-email and field-error rejection, wrong-password rejection, seeded listings filterable, invalid price range rejected, details/404, report requires login, partial Trust Score for Approved and Illegal listings, saved-properties toggle. Coverage: `main.py` 84%. |
| **Total** | PyTest | **50** | **50 / 0** | Agent modules 88–100% coverage, above the 70% NFR-M3 target for core agent logic. No Jest front-end tests exist yet; front-end behaviour is evidenced by the Section 7 screenshots and scheduled for Sprint 1. Login lockout is implemented but not yet covered by an automated test. |

### Integration Test Design

Integration order follows dependency: database schema and seed data first, then authentication, then marketplace APIs with the UI, then individual agents against the database, then orchestration of multiple agents, then external-service integrations with recorded/mocked responses.

| # | Modules integrated | Sprint | Test scenario | Expected result | Actual result | Status |
|---|---|---|---|---|---|---|
| IT-01 | Schema + seed data + listings API | 0/1 | Seed listings/LDA schemes; call `GET /listings` with filters | Filtered, paginated cards returned within performance target | Seeded listings/LDA schemes served; filter, invalid-range and details/404 API tests pass (Table T1). | Pass (seeded data) |
| IT-02 | Auth API + database + UI | 0/1 | Register, then login, then call a protected endpoint | Account created with Buyer role; JWT accepted; unauthenticated call rejected 401 | Register/login API tests pass; duplicate email and invalid fields rejected; verification endpoint rejects unauthenticated calls; saved-properties toggle works with JWT. | Pass |
| IT-03 | Marketplace UI + listings API | 0/1 | Browse, filter, open details in the browser | Cards update with filters; details match API payload; source credit shown | Marketplace, details and report screens captured from the running app (Figures 11, 13, 14) against the live API with seeded data and source credit shown. | Pass (manual/screenshot evidence) |
| IT-04 | LDA agent + `lda_schemes` data | 0/2 | Report/legal-status for approved, illegal and unknown scheme listings | Correct badge, matched entry and list date for each case | Approved, Illegal, Under Process, Not Found and Needs Manual Review cases pass in agent tests; Approved (Trust 89) and Illegal (Trust 24, capped) reports captured (Figures 14, 14b). Sample scheme lists. | Pass (sample data) |
| IT-05 | Taxation agent + `tax_rates` config | 0/2 | Calculate for filer/non-filer combinations | Itemised components, correct totals, Finance Act year shown | Filer/non-filer and 236K/236C calculations pass in tests; itemised breakdown with disclaimer captured (Figure 15). Sample rates. | Pass (sample rates) |
| IT-06 | Neighbourhood agent + Overpass/cache | 0/2 | Livability for a seeded listing; repeat request | Distances and index returned; second request served from `amenity_cache` | Livability Index computed from seeded amenity distances and captured in Figures 14/14b; live Overpass querying and `amenity_cache` are not yet implemented. | Partially pass — Overpass/cache Sprint 2 |
| IT-07 | Orchestrator + 3 real agents + 5 unavailable | 0 | Generate report in prototype | Partial score renormalised over 45% weight, labelled Partial, unavailable sections shown, report completes | Partial report generated end to end: 3 agents done, 5 Unavailable, score renormalised over 45% weight and labelled partial (Figures 14, 14b; API tests). | Pass |
| IT-08 | Orchestrator timeout handling | 0/5 | Stub agent exceeding 20 s | Section marked Unavailable; rest of report completes (NFR-R1) | 20-second per-agent timeout is implemented in the orchestrator and unavailable/malformed/all-fail aggregation is unit-tested; a dedicated slow-stub timing test has not yet been run. | Partially verified — timing test Sprint 1 |
| IT-09 | Ingestion pipeline + database | 1–3 | Import run over fixture source data | Records cleaned/geocoded/upserted; run counts and errors recorded | Not yet run — planned for the sprint shown. | Planned |
| IT-10 | Price model service + report | 3 | Report for listing in trained locality | Fair-price estimate, label and factors in report within 1 s (NFR-P3) | Not yet run — planned for the sprint shown. | Planned |
| IT-11 | Duplicate detector + Qdrant | 3 | Report for listing with known duplicate ads | Duplicates grouped and shown as one property | Not yet run — planned for the sprint shown. | Planned |
| IT-12 | LLM agents + provider fallback | 4 | Primary LLM forced to fail; Shariah/developer agents run | Retry then fallback provider or rule-based result; report still completes (NFR-R2) | Not yet run — planned for the sprint shown. | Planned |
| IT-13 | Full 8-agent report + PDF | 5 | End-to-end report and PDF download | Complete report within 30 s for 90% of requests (NFR-P2); PDF matches dashboard | Not yet run — planned for the sprint shown. | Planned |
| IT-14 | Admin flows | 5 | LDA refresh, tax-rate update, role change | Change summary shown; audit rows written; role enforced on admin routes | Not yet run — planned for the sprint shown. | Planned |

**Table T2 summary.** IT-01 to IT-05 and IT-07 pass against the prototype (seeded/sample data, as labelled); IT-06 and IT-08 are partially verified with the remaining work scheduled in Sprints 1–2; IT-09 to IT-14 remain planned for Sprints 1–4 and no results are claimed for them.

## 9.1 Version Control

The team uses Git and GitHub with one shared project repository (`proplistix/PROPLISTIX-FYP`, https://github.com/proplistix/PROPLISTIX-FYP) under the separate project account https://github.com/proplistix. Every user story gets its own feature branch; changes reach `main` only through a reviewed pull request with passing GitHub Actions tests. Commit messages follow `feat|fix|test|docs|refactor: US-xx description`.

Example workflow: **US-02 User Login → `feature/US-02-login` → Commit → PR-02 → Review/Test → Merge to `main` → Done**

| Sprint 0/1 (prototype slice) |  |  |  |
|---|---|---|---|
| **User Story ID** | US-01, US-02, US-05, US-06, US-07, US-09, US-14, US-16, US-17 (partial) | **Backlog IDs** | PB-01, PB-02, PB-11, PB-12, PB-13, PB-17, PB-18, PB-23, PB-26, PB-27, PB-28 |
| **Assignees** | All three members (see branch table below) | **Priority** | High |
| **Activity** | **What the team does** | **Example** |  |
| Repository | One shared project repository with protected `main` | `proplistix/PROPLISTIX-FYP` (https://github.com/proplistix/PROPLISTIX-FYP) |  |
| Branch | One branch per user story/feature | `feature/US-02-login` |  |
| Commit | Small, meaningful commits referencing the story ID | `feat: US-02 implement JWT login API` |  |
| Pull Request | Completed feature submitted for review; Actions run tests | `PR-02: User Login` |  |
| Review & Test | Another member reviews and runs tests | US-02 tests passed; approved by reviewer |  |
| Merge | Approved code merged into `main`; board card moved to Done | `PR-02 → main` |  |
| Contribution | Visible commits and PRs from each member | Commits/PRs by Zain, Usman and Abdullah |  |

**Prototype repository status (31 December 2026).** The prototype is under Git version control on branch `main` and has been pushed to the GitHub repository above (9 commits, including the Phase 2 documents under `docs/`). The story-ID commits are:

| Commit | Message |
|---|---|
| `d39d7a6` | feat: US-24 seed demo listings, sample LDA schemes and tax rates |
| `7927cff` | feat: US-09/US-14/US-16 verification, neighbourhood and taxation agents with orchestrator (US-17) |
| `06185dd` | feat: US-01/US-02 auth, US-05/US-06/US-07 listings API, US-04 saved properties |
| `d26d1f0` | test: unit tests for agents/auth and API integration tests (50 passing) |
| `f76ef60` | feat: US-05 marketplace UI, details, auth and verification report pages |
| `8d5071a` | docs: README, demo script and Docker deployment shape |
| `a8f39aa` | docs: Phase 2 UI screenshots from running prototype |
| `299aa65` | docs: Phase 2 SDS, presentation, demo script and master plan |
| `81e2493` | docs: correct repo link, LDA and Finance Act references |

**GitHub accounts and repository status.** The project uses a separate project account, [github.com/proplistix](https://github.com/proplistix), with the public repository [github.com/proplistix/PROPLISTIX-FYP](https://github.com/proplistix/PROPLISTIX-FYP), created on 31 December 2026 for this project. Team accounts: Rana Muhammad Zain Zahid — [github.com/ranazain26](https://github.com/ranazain26); Muhammad Usman Butt — [github.com/Usman-0006](https://github.com/Usman-0006); Muhammad Abdullah Shahzad — [github.com/M-Abdullah-Shahzad](https://github.com/M-Abdullah-Shahzad). Collaborator invitations have been sent to all three team members and are pending their acceptance. The prototype code, screenshots and Phase 2 documents tabled above were pushed to the repository on 31 December 2026 (9 commits on `main`, HEAD `81e2493`, verified against the remote). No pull-request or per-member contribution history is claimed yet, as the Sprint 0 slice was committed directly to `main`. From Sprint 1 the branch-per-story and reviewed-pull-request workflow above applies, with visible commits from all three members.

![Figure 21. Git branching and pull-request workflow](figures/fig21-branching-workflow.png)

*Figure 21. Agreed Git workflow (reused from Phase 1 SRS): one feature branch per user story; `main` changes only through a reviewed pull request with passing tests.*

---

# 10. Design Quality Attributes

**Scalability.** The API is stateless (JWT), so API containers can be replicated behind a load balancer; PostgreSQL indexes and PostGIS GiST indexes keep filter/map queries within the 2-second target at 10,000 listings (NFR-P1); Redis caching absorbs repeated listing and amenity queries (NFR-P5); Celery workers scale ingestion and embedding generation independently of request handling; Qdrant handles vector search without loading the relational database. The design target is 50 concurrent beta users without errors (NFR-P4), with a clear path beyond that by replicating stateless tiers before any database sharding is considered.

**Reliability and availability.** Per-agent 20-second timeouts with partial reports (NFR-R1); two retries with cache/alternative-provider fallback for external APIs (NFR-R2); weekly LDA refresh with the data date shown on every report (NFR-R3); daily database backups restorable within one hour (NFR-R4); 95% availability during beta (NFR-R5). A single agent, LLM provider or map API failure degrades one report section, never the whole platform.

**Performance.** Listing search under 2 s for 95% of requests (NFR-P1); complete report under 30 s for 90% with progressive section rendering (NFR-P2); single price prediction under 1 s (NFR-P3); amenity/map caching in PostGIS/`amenity_cache` (NFR-P5). Concurrency in the orchestrator is the main mechanism: eight agents in parallel cost roughly the slowest agent, not the sum.

**Security.** bcrypt password hashing, HTTPS everywhere, 60-minute JWT access tokens with rotating hashed refresh tokens (NFR-S1); server-side validation of all inputs, OWASP Top 10 protections (parameterised queries via SQLAlchemy, output encoding in React, CORS allow-list), login rate limiting and lockout (NFR-S2); Admin functions restricted by role on every route (NFR-S3); secrets (LLM API keys, database credentials) supplied through environment variables/secret storage, never committed to Git.

**Legal and ethical data use.** Collection respects robots.txt, site terms and rate limits, uses only publicly available non-personal data, and avoids restricted government systems, in line with PECA 2016 (NFR-L1). Listing photos carry source credit and a link to the original listing and are removed on owner request (NFR-L2). Legal, Shariah and flood outputs are presented as decision support with explanations and disclaimers, not verdicts (NFR-U6).

**Accuracy.** Price model target R² > 0.80 on held-out data with MAE/MAPE also reported (NFR-A1); LDA matching tested on a labelled sample with precision/recall reported and uncertain matches sent to manual review (NFR-A2); low-confidence labelling where data is sparse.

**Maintainability.** Tax rates, scoring weights and thresholds are configuration, not code (NFR-M1); each agent is an independent module behind a fixed JSON contract (NFR-M2); at least 70% unit-test coverage of core agent logic (NFR-M3); Mermaid diagram sources, schema migrations and this SDS are versioned with the code so design and implementation evolve together.

**Usability and accessibility.** Report reachable in ≤3 clicks (NFR-U1); responsive 360–1920 px (NFR-U2); plain-language explanations with named sources (NFR-U3); WCAG 2.1 AA contrast (NFR-U4); PKR lakh/crore and marla/kanal formatting (NFR-U5); disclaimers on every report (NFR-U6).

**Portability.** All services run in Docker containers deployable to any cloud provider (NFR-PT1); no proprietary service is required — LLM and map providers sit behind fallback-capable interfaces.

---

# 11. Deployment Considerations

**Hosting.** All services run as Docker containers on a single host for the FYP deployment (any cloud provider or university server), orchestrated with Docker Compose; the same Compose file runs the development environment, so "works on my machine" issues are minimised. Services: `web` (React build served statically), `api` (FastAPI), `agents` (orchestrator/worker modules), `ingest` (Celery workers + scheduler), `postgres` (PostgreSQL + PostGIS), `qdrant`, `redis`. HTTPS is terminated at a reverse proxy with a managed certificate.

**Database.** PostgreSQL with PostGIS is the system of record; Qdrant stores listing embeddings; Redis is cache and Celery broker. Daily automated backups of PostgreSQL with a documented restore procedure (NFR-R4). Schema changes are applied through versioned migrations.

**External services.** LLM APIs (Groq primary, Gemini fallback) for developer-reputation and Shariah agents; OpenStreetMap Overpass as the primary amenity source to avoid Google Maps billing risk (Phase 1 risk R6), with Google Maps only if routing is later required; LangSmith for agent tracing. API keys are injected as environment secrets.

**CI/CD.** GitHub Actions runs lint and unit/integration tests on every pull request; on merge to `main` it builds Docker images and pushes them to the container registry; deployment pulls and restarts the Compose stack. Deployment steps are documented in the repository README and will be expanded into the Phase 4 deployment/installation guide.

**Environments and configuration.** Development, test and production differ only by environment variables (database URLs, API keys, cache TTLs, agent thresholds/weights, tax-rate seed). Seed scripts load demonstration listings, LDA schemes and tax rates for the prototype and for jury demonstrations without depending on live scraping.

![Figure 22. Deployment view](figures/fig22-deployment.png)

*Figure 22. Planned deployment view (reused from Phase 1 SRS Figure 6): Docker containers, external services and the GitHub Actions CI/CD pipeline.*

**Prototype run instructions (jury demo).** Prerequisites: Python 3.12+, Node 20+. From the prototype folder: create the virtual environment and install `backend/requirements.txt`; build the front end (`cd frontend && npm install && npm run build`); start the API, which also serves the built UI (`cd backend && ../.venv/bin/uvicorn app.main:app --port 8000`); open `http://localhost:8000` (API documentation at `http://localhost:8000/docs`). The database seeds itself with demo listings on first start; register any account to log in. Alternatively `docker compose up --build` runs the target deployment shape, with PostgreSQL/PostGIS, Redis and Qdrant behind the `target` Compose profile. Full instructions and a five-minute demo script are in the prototype README.


---

# 12. Future Enhancements

Features deliberately excluded from the current scope, recorded so they are not mistaken for omissions:

1. **PLRA ownership verification** — checking ownership records with the Punjab Land Records Authority if an authorised public interface becomes available; currently out of scope because restricted government systems must not be accessed (NFR-L1).
2. **Broker/agency authenticity** — removed in Phase 1 for lack of a public register and CNIC/NTN privacy concerns; revisit if an official dealer register is published.
3. **Agency-submitted listings** — a submission portal with moderation, reducing dependence on scraping and photo-copyright risk.
4. **Plot-boundary legal checks** — GIS boundary matching if LDA publishes scheme boundary maps.
5. **Transaction-price modelling** — training on actual sale prices if a lawful data source appears, instead of asking prices.
6. **Mobile application and Urdu localisation** — native/React Native app and Urdu/Roman-Urdu interface for wider accessibility.
7. **Alerts and saved searches** — notifications when a saved area gains listings or a scheme's LDA status changes.
8. **Mortgage/Islamic-finance calculators** — Diminishing Musharakah/Ijarah instalment modelling alongside the Shariah flagging agent.
9. **Expanded geography** — other LDA-like authorities (e.g. RDA, FDA) and cities beyond Lahore.
10. **Public API** — a documented API for agencies and researchers, with API keys and rate limits.

---

# 13. Revised Project Plan

## 13.1 Progress and Current Status

Phase 1 (SRS) was submitted in the window 1–3 December 2026: vision, epics, backlog, 24 user stories (134 story points), use cases, functional/non-functional requirements, architecture and risk analysis are complete. No production implementation existed before Phase 2. Phase 2 (this SDS, document submission 5–7 January 2027, jury presentation 16 January 2027) completes the design and a prototype vertical slice demonstrating the marketplace UI, authentication, and the LDA, taxation and neighbourhood agents with partial-report behaviour. The remaining work is implementation of the full design, ML model training/evaluation, beta testing, deployment and final documentation.

**Academic calendar.** Seventh-semester classes commenced on 28 September 2026; examinations run 25 January–3 February 2027 with results on 9 February 2027, so no development sprint is scheduled across the examination period. Eighth-semester classes commence on 22 February 2027. Eighth-semester milestone dates below are projected by the same day-offset from semester commencement as the corresponding seventh-semester milestones; Eid/public holidays or university calendar adjustments in Spring 2027 may shift them slightly, and the university submission windows remain authoritative.

| Milestone | Date |
|---|---|
| Phase 1 submission | 1–3 Dec 2026 |
| Phase 2 document submission | 5–7 Jan 2027 |
| Phase 2 presentation | 16 Jan 2027 |
| 7th-semester examinations | 25 Jan–3 Feb 2027 (result 9 Feb 2027) |
| 8th-semester classes commence | 22 Feb 2027 |
| Phase 3 submission (expected) | 27–29 Apr 2027 |
| Phase 4 document submission (expected) | 1–3 Jun 2027 |
| Phase 4 presentation (expected) | 12 Jun 2027 |
| 8th-semester examinations (expected) | 21–30 Jun 2027 (result 6 Jul 2027) |

**Re-baselining.** Phase 1 planned 18 two-week sprints. Because the Phase 3 template reports Sprints 1–2 completed with Sprints 3–4 active, and Phase 4 reports Sprints 3–4 completed with Sprints 5–6 active, the plan is re-baselined to **six development sprints** after a Sprint 0 (requirements + design/prototype). Total scope is unchanged (US-01 to US-24, 134 points). Several stories were already demonstrated in the Sprint 0 prototype; Sprints 1–2 productionise them against official/live data rather than re-claiming their points.

## 13.2 Sprint Plan

| Sprint | Dates | Goal | User stories | Phase milestone |
|---|---|---|---|---|
| 0 | 31 Dec 2026–16 Jan 2027 | Phase 2 design + prototype slice; document submission 5–7 Jan, presentation 16 Jan. Examination break 25 Jan–3 Feb 2027. | Design artefacts; prototype parts of US-01, US-02, US-04–US-07, US-09, US-14, US-16, US-17 | Phase 2 SDS + jury presentation |
| 1 | 22 Feb–14 Mar 2027 | Foundation completion: PostgreSQL/PostGIS migration, official LDA list import, map view, ingestion pipeline v1, marketplace completion, password reset, verified tax rates | US-01–US-09, US-16 (productionised), US-24 part | — |
| 2 | 15 Mar–4 Apr 2027 | XGBoost price predictor, duplicate detector, live OpenStreetMap Overpass livability; buyer survey and interviews | US-11 (8), US-15 (13), US-14 (live data), US-24 remainder | Phase 3 document preparation 5–26 Apr; **submission 27–29 Apr 2027** (Sprints 1–2 completed; 3–4 active) |
| 3 | 30 Apr–16 May 2027 | Developer reputation, flood risk and Shariah-compliance agents | US-10 (8), US-12 (8), US-13 (8) | — |
| 4 | 17–31 May 2027 | Orchestrator completion (full 8-agent report), explanations, PDF report, comparison, admin panel | US-17 (13), US-18 (5), US-19 (3), US-20 (3), US-21 (2), US-22 (3), US-23 (3) | **Phase 4 document submission 1–3 Jun 2027** (Sprints 3–4 completed; 5–6 active) |
| 5 | 4–12 Jun 2027 | Beta feedback, deployment hardening, release-criteria checks | Enablers; defect fixes | **Final presentation 12 Jun 2027** |
| 6 | 13–20 Jun 2027 | Final fixes and documentation buffer before examinations | Enablers; defect fixes only | 8th-semester examinations from 21 Jun 2027 |

Sprint 4 carries more points because the orchestrator, dashboard and admin modules reuse the prototype, agent contract and APIs built in earlier sprints; if velocity in Sprints 1–3 is lower than planned, US-23 (compare, Low priority) and US-19 (PDF, Low priority) move to Sprint 5 first, protecting the High-priority report flow. This is the scope-flex rule agreed for backlog refinement: low-priority items defer before quality or testing is cut. Eid/public holidays may shift sprint boundaries slightly; the university milestone windows above take precedence.

**Tracking.** Story points are tracked on the Kanban/Scrum board (To Do, In Progress, Testing, Done); a story counts as done only when merged, tested and accepted against its acceptance criteria. Velocity is reviewed at each Sprint Review; if actual remaining points stay above plan for two consecutive sprints, scope is reduced with the Product Owner using the flex rule above.

## 13.3 Gantt Chart

```mermaid
gantt
    title PROPLISTIX Revised Project Plan (confirmed 7th-semester dates; 8th-semester dates projected)
    dateFormat YYYY-MM-DD
    axisFormat %d %b %y
    section Sprint 0 / Phase 2
    SDS document and prototype slice      :done, p2, 2026-12-31, 2027-01-04
    Phase 2 document submission           :milestone, p2doc, 2027-01-05, 0d
    Jury presentation                     :milestone, pres, 2027-01-16, 0d
    7th-semester examinations             :crit, exams7, 2027-01-25, 2027-02-03
    section Sprint 1
    Foundation, PostgreSQL/PostGIS, LDA import, map, ingestion v1 :s1, 2027-02-22, 2027-03-14
    section Sprint 2
    Price predictor, duplicates, Overpass, survey :s2, 2027-03-15, 2027-04-04
    Phase 3 document preparation          :p3doc, 2027-04-05, 2027-04-26
    Phase 3 submission                    :milestone, p3, 2027-04-27, 0d
    section Sprint 3
    Developer, flood, Shariah agents      :s3, 2027-04-30, 2027-05-16
    section Sprint 4
    Orchestrator, PDF, compare, admin     :s4, 2027-05-17, 2027-05-31
    Phase 4 document submission           :milestone, p4, 2027-06-01, 0d
    section Sprint 5
    Beta feedback, deployment hardening   :s5, 2027-06-04, 2027-06-12
    Final presentation                    :milestone, final, 2027-06-12, 0d
    section Sprint 6
    Final fixes, documentation buffer     :s6, 2027-06-13, 2027-06-20
    8th-semester examinations             :crit, exams8, 2027-06-21, 2027-06-30
```

*Figure 23. Revised Gantt chart: Sprint 0 (Phase 2) followed by six development sprints aligned to the academic calendar. Seventh-semester dates are confirmed; eighth-semester milestone dates are projected by day-offset and may shift with Eid/public holidays.*

![Figure 23. Revised Gantt chart](figures/fig23-gantt.png)

---

# 14. References

[1] Lahore Development Authority, "Approved Schemes", "Illegal Schemes" and "Regular Schemes" lists, Government of the Punjab. [Online]. Available: https://lda.gop.pk/approved-schemes ; https://lda.gop.pk/illegal-schemes ; https://lda.gop.pk/regular-schemes [Accessed 31 Dec 2026]. Prototype seed schemes are sample data; official import is Sprint 1 (US-09/US-24).

[2] K. Schwaber and J. Sutherland, "The Scrum Guide: The Definitive Guide to Scrum: The Rules of the Game," Nov. 2020. [Online]. Available: https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf

[3] IEEE Recommended Practice for Software Requirements Specifications, IEEE Std 830-1998, 1998, doi: 10.1109/IEEESTD.1998.88286.

[4] Lahore Development Authority, Official website. [Online]. Available: https://www.lda.gop.pk

[5] Zameen.com, "LDA list of unapproved housing schemes in Lahore," Zameen News. [Online]. Available: https://www.zameen.com/news/lda-list-unapproved-housing-lahore.html

[6] Zameen.com, Property portal. [Online]. Available: https://www.zameen.com

[7] Graana.com, Property portal. [Online]. Available: https://www.graana.com

[8] Federal Board of Revenue, Pakistan, Finance Act 2026 (effective 1 July 2026): Income Tax Ordinance Section 236K advance tax on purchase — filer 1.25%, non-filer 10.5%/14.5%/18.5% by value slab; Section 236C advance tax on sale — filer 2.75%, non-filer 11.5%. [Online]. Available: https://www.fbr.gov.pk [Accessed 31 Dec 2026]. Punjab stamp duty is disputed between sources (1% reported under the Punjab Stamp (Amendment) Act 2026 vs 2% urban in the printed Stamp Act); the e-Stamp challan is final. PLRA e-registration 0.1% (minimum PKR 3,600). Prototype seed rates are sample values; verified rates are loaded in Sprint 1.

[9] National Disaster Management Authority, Pakistan, Official website. [Online]. Available: https://www.ndma.gov.pk

[10] Accounting and Auditing Organization for Islamic Financial Institutions (AAOIFI), Official website and Shariah Standards. [Online]. Available: https://aaoifi.com

[11] Government of Pakistan, Prevention of Electronic Crimes Act, 2016 (Act No. XL of 2016).

[12] OpenStreetMap Wiki, "Overpass API." [Online]. Available: https://wiki.openstreetmap.org/wiki/Overpass_API

[13] Google, "Google Maps Platform documentation." [Online]. Available: https://developers.google.com/maps/documentation

[14] T. Chen and C. Guestrin, "XGBoost: A scalable tree boosting system," in Proc. 22nd ACM SIGKDD Int. Conf. Knowledge Discovery and Data Mining, 2016, pp. 785–794, doi: 10.1145/2939672.2939785.

[15] FastAPI documentation. [Online]. Available: https://fastapi.tiangolo.com

[16] React documentation. [Online]. Available: https://react.dev

[17] PostGIS documentation. [Online]. Available: https://postgis.net/documentation/

[18] Qdrant documentation. [Online]. Available: https://qdrant.tech/documentation/

[19] pytest documentation. [Online]. Available: https://docs.pytest.org

[20] Jest documentation. [Online]. Available: https://jestjs.io

[21] W3C, "Web Content Accessibility Guidelines (WCAG) 2.1," 2018. [Online]. Available: https://www.w3.org/TR/WCAG21/

[22] OWASP Foundation, "OWASP Top 10." [Online]. Available: https://owasp.org/wwwproject-top-ten/

[23] LangGraph documentation. [Online]. Available: https://langchain-ai.github.io/langgraph/

[24] Docker documentation. [Online]. Available: https://docs.docker.com/

[25] GitHub Actions documentation. [Online]. Available: https://docs.github.com/en/actions

[26] Leaflet documentation. [Online]. Available: https://leafletjs.com/

[27] Tailwind CSS documentation. [Online]. Available: https://tailwindcss.com/docs

---

# Appendix A: Glossary

| Term | Definition |
|---|---|
| AAOIFI | Accounting and Auditing Organization for Islamic Financial Institutions; publishes Shariah standards for Islamic finance. |
| Agent | An independent software module that performs one analysis task and returns a structured JSON result to the Master Orchestration Agent. |
| API | Application Programming Interface; a defined way for software systems to exchange data. |
| Burndown chart | A chart showing story points remaining over time. |
| Celery | A Python task queue used for scheduled and background jobs (ingestion, refresh) with Redis as broker. |
| Completeness | Percentage of total Trust Score weight contributed by agents that completed successfully in a report. |
| DEM | Digital Elevation Model; a map of ground height used for flood-risk estimation. |
| Diminishing Musharakah / Ijarah | Shariah-compliant financing structures (joint ownership with gradual buy-out / leasing). |
| Epic | A large body of work broken down into user stories. |
| FastAPI | A Python framework for building fast, asynchronous web APIs. |
| Filer / Non-filer | Whether a person appears on FBR's Active Taxpayer List; affects withholding tax rates. |
| Gharar | Excessive uncertainty or ambiguity in a contract, prohibited in Islamic finance. |
| JWT | JSON Web Token; a signed token used to keep a user logged in securely. |
| Kanban board | A board showing tasks in columns by status (To Do, In Progress, Testing, Done). |
| LangGraph | A framework for building stateful multi-agent workflows as graphs; used for the Master Orchestrator. |
| LDA | Lahore Development Authority; approves housing schemes in Lahore and publishes lists of approved and illegal schemes. |
| Livability Index | A 0–100 score of neighbourhood convenience from distances to key amenities. |
| LLM | Large Language Model (e.g. via Groq or Gemini APIs), used to summarise text and detect contract clauses. |
| LOP / NOC | Layout Plan / No-Objection Certificate; approvals a housing scheme needs from the LDA. |
| MAE / MAPE | Mean Absolute Error / Mean Absolute Percentage Error; measures of price-prediction error. |
| Marla / Kanal | Local units of land area (1 kanal = 20 marla; 1 marla = 272.25 sq ft). |
| MLS | Multiple Listing Service; a central database of property listings and sales, not available in Pakistan. |
| NDMA | National Disaster Management Authority, Pakistan. |
| OSM / Overpass API | OpenStreetMap, a free map database, and its query service for finding nearby amenities. |
| PECA | Prevention of Electronic Crimes Act, 2016 (Pakistan). |
| PostGIS | An extension to PostgreSQL that stores and queries geographic data. |
| Product Owner | The person (here, the supervisor) responsible for the product backlog and accepting completed work. |
| Qdrant | A vector database used to find similar listing descriptions. |
| R² | Coefficient of determination; a measure from 0 to 1 of how well a model explains price variation. |
| Renormalisation | Recomputing the weighted score over available agents only when some agents are unavailable. |
| Riba | Interest or usury, prohibited in Islamic finance. |
| Scrum / Scrum Master | An Agile framework of short sprints / the team member who facilitates Scrum and removes blockers. |
| Sections 236C / 236K | Income Tax Ordinance sections for advance tax on the sale and purchase of immovable property. |
| SHAP | SHapley Additive exPlanations; a method for explaining individual model predictions. |
| Sprint | A fixed time-box in which a set of user stories is completed. |
| Sprint 0 | The requirements and design/prototype stage before development Sprint 1 (Phases 1–2 in this project). |
| Story point | A relative estimate of the effort for a user story. |
| Trust & Valuation Score | The overall 0–100 score PROPLISTIX produces by combining all agent results (Section 3.3). |
| XGBoost | Extreme Gradient Boosting; a tree-based machine-learning algorithm used for price prediction. |

---

# Appendix B: Sprint and Phase Retrospective Report

Advisor Name: Syeda Tayyaba Bukhari

Signature: ____________________

## Retrospective Overview

### Retrospective Header

| Item | Detail |
|---|---|
| Team Name / Project Name | PROPLISTIX (Group F26DS013) |
| Phase | Phase 2 |
| Sprint / Cycle Number | Sprint 0 — Design and Prototype (consolidated Phase 2 review) |
| Date | 30/12/2026 |
| Facilitator | Muhammad Usman Butt (rotated from Muhammad Abdullah Shahzad in Phase 1) |
| Attendees | Rana Muhammad Zain Zahid, Muhammad Usman Butt, Muhammad Abdullah Shahzad |
| Supervisor Present | [PLACEHOLDER: Yes / No — record honestly] |

### Sprint Summary: Planned, Achieved, and Carried Forward

| Type | Item / Artefact ID | Description | Status | If Not Achieved, Why |
|---|---|---|---|---|
| Architecture / Design | AD-01 | Layered architecture with agent orchestration (refined from Phase 1) | Achieved | |
| Architecture / Design | AD-02 | Agent interface contract and Trust Score weighting design | Achieved | |
| UML Diagram | UML-01 | Use case diagram (UC-01 to UC-24) | Achieved | |
| UML Diagram | UML-02 | Class diagram | Achieved | |
| UML Diagram | UML-03 | Sequence diagrams (report generation; login/browse) | Achieved | |
| UML Diagram | UML-04 | Package, activity and state diagrams | Achieved | |
| Architecture / Design | DB-01 | Complete database schema (18 tables) and ERD | Achieved | |
| Architecture / Design | API-01 | REST API contract (38 endpoints) | Achieved | |
| Other | UI-01 | UI/UX prototypes and navigation flow | Achieved | |
| User Story | US-01, US-02 | Registration and login in prototype | Achieved (prototype) | bcrypt + JWT, SRS password rules, field errors, lockout; Figures 16–17; API tests pass. Password reset (US-03) remains Sprint 1. |
| User Story | US-04, US-05, US-06, US-07 | Saved properties, browse, filter, details in prototype over seeded data | Achieved (prototype) | 12 seeded demo listings; Figures 11 and 13; filter/details/saved API tests pass. Live ingestion (US-24) remains Sprints 1–2. |
| User Story | US-09, US-14, US-16 | LDA, neighbourhood and taxation agents in prototype | Achieved (prototype, sample data) | Figures 14, 14b and 15; 23 agent unit tests pass. Import of the official LDA lists (reference [1]) and loading the verified Finance Act 2026 rates (reference [8]) into configuration remain Sprint 1; live Overpass remains Sprint 2. |
| User Story | US-17, US-18 | Partial verification report (3 of 8 agents) with explanations | Partially Achieved | Remaining five agents are scheduled in Sprints 2–3; partial behaviour is by design (NFR-R1). |
| User Story | US-10, US-11, US-12, US-13, US-15 | Developer, duplicate, flood, Shariah and price agents | Not Achieved (planned) | Designed in this SDS; implementation scheduled in Sprints 2–3. |
| Other | DOC-02 | Phase 2 SDS document | Achieved | |
| Other | TEST-01 | Unit/integration test design | Achieved | |
| Other | TEST-02 | Measured test results from prototype | Achieved | 50 passed, 0 failed, 90% backend coverage (Section 9, Tables T1–T2), run 31/12/2026. |
| Other | RES-01 | Buyer survey and interviews | Not Achieved | Planned in Phase 1 but not yet conducted; scheduled in Sprint 2. No findings claimed. |

#### Carried Forward to Next Sprint

| Item / Artefact ID | Description | New Target Sprint | Notes |
|---|---|---|---|
| US-24 | Automated listing ingestion (prototype uses seeded data) | Sprints 1–2 | Depends on source access within terms/robots.txt; seeded fallback retained. |
| US-15 | XGBoost price predictor and R² evaluation | Sprint 2 | Needs sufficient cleaned Lahore listings from ingestion. |
| US-11 | Duplicate detector with Qdrant embeddings | Sprint 2 | |
| US-10, US-12, US-13 | Developer reputation, flood risk, Shariah validator | Sprint 3 | LLM free-tier limits and flood-data availability are the main risks. |
| US-17 (full), US-18, US-19, US-23 | Full 8-agent report, PDF, comparison | Sprint 4 | Partial report already demonstrated in prototype. |
| US-20, US-21, US-22 | Admin panel (LDA refresh, tax rates, roles) | Sprint 4 | |
| RES-01 | Buyer survey (5–10+ responses) and interviews | Sprint 2 | Required user-research evidence for Phase 3. |

### Follow-up on Previous Action Items

The Phase 1 retrospective recorded action items concerning map marker clustering (US-08), splitting the XGBoost story (US-15) into subtasks, writing tests alongside feature branches, linking wireframes to board cards, and logging scope changes on the board. Because no implementation existed before Phase 2, implementation-related items are carried into the revised plan rather than marked done.

| # | Action Item (from last retrospective) | Owner | Status | Notes |
|---|---|---|---|---|
| 1 | Complete US-08 map marker clustering and merge PR | Muhammad Abdullah Shahzad | Carried forward | No code existed at Phase 1; rescheduled to Sprint 1 in the revised plan. |
| 2 | Split US-15 (XGBoost model) into subtasks on the board | Rana Muhammad Zain Zahid | In Progress | Subtasks identified: data preparation, feature engineering, training/tuning, serving + evaluation; board cards to be created in Sprint 1. [PLACEHOLDER: confirm board status] |
| 3 | Write unit tests alongside features, not at sprint end | Whole team | Done for prototype | 50 PyTest tests written with the prototype slice, all passing, 90% backend coverage (Section 9). Jest front-end tests still to add in Sprint 1. |
| 4 | Link UI wireframes to board cards before front-end coding | Muhammad Usman Butt | In Progress | UI prototypes defined in Section 7; link each screen to its story card. |
| 5 | Log scope adjustments on the board, not only in chat | Muhammad Abdullah Shahzad | In Progress | Sprint re-baselining (18 → 6) recorded in Section 13 of this SDS. |

### Discussion: Start, Stop, Continue

| Category | Notes |
|---|---|
| Start doing | Start building and testing small vertical slices earlier — the Phase 2 prototype exposed design gaps (Trust Score weights, missing tables) that documents alone had hidden. Start collecting evidence continuously: feedback screenshots, board screenshots, test logs and demo screenshots for Phases 3–4. Start the buyer survey/interviews now so Phase 3 can report real findings. |
| Stop doing | Stop planning sprints that do not match the phase templates; the 18-sprint plan had to be re-baselined. Stop leaving key design decisions (score weights, thresholds) undefined in submitted documents. Stop treating seeded/demo data and live data as interchangeable — always label which one a screenshot or result came from. |
| Continue doing | Continue the scope discipline from Phase 1 (name-based LDA matching, indicative flood score, Shariah flags not verdicts). Continue keeping IDs (EP/PB/US/UC/FR/NFR) stable across phases for traceability. Continue designing for partial failure — unavailable agents must never break the report. |

### New Action Items

| # | Action | Owner | Due Date | Linked To | Status |
|---|---|---|---|---|---|
| 1 | Confirm remaining submission items: submission format and advisor signature lines (SDP meeting report and retrospective) | Whole team | Before Phase 2 submission (5–7 Jan 2027) | Front matter, Section 9.1, Appendices | Open |
| 2 | Accept collaborator invitations on github.com/proplistix/PROPLISTIX-FYP (code pushed 31 Dec 2026, 9 commits); ensure visible commits/PRs from each member | Muhammad Abdullah Shahzad | Before Sprint 1 | Section 9.1 | Open |
| 3 | Launch buyer survey and schedule interviews; record participant counts honestly | Rana Muhammad Zain Zahid | Sprint 2 | RES-01 | Open |
| 4 | Obtain supervisor sign-off on the revised plan and calendar (Section 13); watch for Eid/holiday shifts to projected 8th-semester dates | Muhammad Abdullah Shahzad | Sprint 1 | Section 13 | Open |
| 5 | Secure data sources: import official LDA lists (reference [1] URLs, accessed 31 Dec 2026) with list dates; load verified Finance Act 2026 rates (reference [8]) into `tax_rates`, resolving the Punjab stamp-duty dispute against the e-Stamp challan; listing-source terms review | Rana Muhammad Zain Zahid | Sprint 1 | US-09, US-16, US-24 | Open |

### Metrics Snapshot

| Planned Points | Completed Points | Carried Over | Blockers Logged | Notes |
|---|---|---|---|---|
| Sprint 0 design artefacts (no story points claimed) | Prototype slice demonstrated: US-01, US-02, US-04, US-05, US-06, US-07, US-09, US-14, US-16 and partial US-17/US-18 over seeded/sample data; 50 tests passing | Remaining stories scheduled in Sprints 1–6 (134 points total scope) | 2 (official LDA import and verified tax-rate loading scheduled in Sprint 1) | Phase 2 is a design/prototype phase; story-point burn-down starts in Sprint 1. No Phase 1 story points are claimed as completed implementation. |

---

# Semester-wise SDP Meeting Report

**University of Central Punjab**
*(Incorporated by Ordinance No. XXIV of 2002 promulgated by Government of the Punjab)*
**Faculty of Information Technology and Computer Science**

**Semester-wise SDP Meeting Report**

| Group ID | F26DS013 | Advisor | Syeda Tayyaba Bukhari |
|---|---|---|---|

| Student Roll Number | Student Name and Signatures |
|---|---|
| L1F23BSDS0013 | Rana Muhammad Zain Zahid |
| L1F23BSDS0006 | Muhammad Usman Butt |
| L1F23BSDS0083 | Muhammad Abdullah Shahzad |

| Sr. | Date | Status (P/A/L) Student 1 | Status Student 2 | Status Student 3 | Agenda Items | Notes |
|---|---|---|---|---|---|---|
| 1 | 08/12/2026 | P | P | P | Phase 2 SDS planning and prototype scope | Agreed SDS structure from the official Phase 2 template, Sprint 0 scope, and prototype vertical slice (marketplace, authentication, three agents). Roles and responsibilities confirmed. |
| 2 | 15/12/2026 | P | P | P | Architecture, schema and API design review | Reviewed layered architecture, module decomposition, database schema (18 tables) and REST API contract; Trust & Valuation Score weighting and agent interface contract agreed. |
| 3 | 22/12/2026 | P | P | P | UI prototype and agent demonstration | Demonstrated marketplace UI, LDA verification, taxation and neighbourhood agents with partial Trust Score; UML diagrams and UI screens reviewed against user stories. |
| 4 | 29/12/2026 | P | P | P | Revised 6-sprint plan and Phase 2 submission readiness | Reviewed revised six-sprint plan and Gantt chart, test results, SDS document and presentation preparation for the 5–7 January 2027 submission and 16 January 2027 presentation. |
| 5 | | | | | | |
| 6 | | | | | | |
| 7 | | | | | | |
| 8 | | | | | | |
| 9 | | | | | | |
| 10 | | | | | | |
| 11 | | | | | | |
| 12 | | | | | | |
| 13 | | | | | | |

Date: ____________________

Advisor's Signatures: ____________________

