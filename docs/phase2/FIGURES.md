# PROPLISTIX Phase 2 SDS — Figures Inventory

Every figure/table-image needed by `SDS_Phase2.md`, where it comes from, and its status.
Sources: **Reuse P1** = image already embedded in `PROPLISTIX-P1-FINAL_Printed.docx`
(11 PNGs under `word/media/`; identify each by opening the DOCX — do not guess file order);
**Mermaid** = render the Mermaid code block already written in the SDS;
**Screenshot** = capture from the running prototype (seeded data — label it as such);
**Wireframe** = draw or screenshot when the screen is implemented in its sprint.

Status key: `Ready to insert` (source exists), `Render needed`, `Capture needed`,
`Later sprint`, `Blocked — does not exist`.

| Fig. | SDS section | Figure | Source | Status | Notes |
|---|---|---|---|---|---|
| — | Previous Phases Feedback | Idea-defence / Phase 1 feedback screenshot | None | **Blocked — does not exist** | No feedback was provided to the team. SDS states this honestly. Insert only if the FYP office/supervisor later supplies it. Never fabricate. |
| 1 | 1.2 | Layered system architecture diagram | Reuse P1 (SRS Figure 1) + Mermaid in SDS §1.2 | Ready to insert / render | Prefer the polished Phase 1 image; Mermaid is the regenerable source. Check it matches prototype structure. |
| 2 | 4.1 | Use case diagram (UC-01–UC-24) | Reuse P1 (SRS Figure 3) + Mermaid §4.1 | Ready to insert / render | Phase 1 image is more complete (all UCs); Mermaid groups agent use cases under UC-09. |
| 3 | 4.2 | Class diagram | Mermaid §4.2 | Render needed | New in Phase 2. |
| 4 | 4.3 | Sequence diagram — verification report (UC-09/UC-19) | Reuse P1 (SRS Figure 4) + Mermaid §4.3 | Ready to insert / render | Verify timeout/partial-results annotation is present. |
| 5 | 4.4 | Sequence diagram — login + browse/filter | Mermaid §4.4 | Render needed | New in Phase 2. |
| 6 | 4.5 | Package diagram | Mermaid §4.5 | Render needed | New in Phase 2. |
| 7 | 4.6 | Activity diagram — report lifecycle | Mermaid §4.6 | Render needed | New in Phase 2. |
| 8 | 4.6 | State diagram — verification report | Mermaid §4.6 | Render needed | New in Phase 2. |
| 9 | 5.1 | ER diagram | Reuse P1 (SRS Figure 5) **updated** + Mermaid §5.1 | Update needed | Phase 1 ERD lacks refresh/password-reset tokens, lda_refresh_runs, ingestion runs/errors, amenity_cache, beta_feedback. Redraw or render Mermaid and extend attributes. |
| 10 | 7.2 | UI navigation flow | Mermaid §7.2 | Render needed | New in Phase 2. |
| 11 | 7.3.1 | Listings Marketplace screenshot | Screenshot (prototype) | Capture needed | Seeded Lahore listings; show filters + cards + source credit. |
| 12 | 7.3.2 | Map View / details mini-map screenshot | Screenshot (prototype mini-map); full map Sprint 2 | Capture needed / later sprint | Label honestly which one is shown. |
| 13 | 7.3.3 | Property Details screenshot | Screenshot (prototype) | Capture needed | Gallery, specs, source link, Generate Report CTA visible. |
| 14 | 7.3.4 | Verification Report dashboard screenshot | Screenshot (prototype) | Capture needed | Must show 3 real agents + 5 Unavailable, Partial label, completeness %. Ideally capture both an Approved and an Illegal example if seed data allows. |
| 15 | 7.3.5 | Taxes & Closing Costs screenshot | Screenshot (prototype) | Capture needed | Itemised 236C/236K, filer selectors, Finance Act year, disclaimer. |
| 16 | 7.3.6 | Register screenshot | Screenshot (prototype) | Capture needed | Include validation state if possible. |
| 17 | 7.3.6 | Login screenshot | Screenshot (prototype) | Capture needed | |
| 18 | 7.3.7 | Compare Properties | Wireframe now; screenshot Sprint 5 | Later sprint | SDS placeholder states sprint. |
| 19 | 7.3.8 | Admin Panel | Wireframe now; screenshot Sprint 5 | Later sprint | SDS placeholder states sprint. |
| 20 | 7.3.9 | Saved Properties / My Reports | Wireframe/screenshot Sprint 2/5 | Later sprint | Capture earlier if prototype includes saved UI. |
| 21 | 9.1 | GitHub repo / branches / PRs / contributions evidence | Screenshot (GitHub) | Capture needed | Only if remote repo exists by submission; otherwise SDS must state local-only honestly. |
| 22 | 11 | Deployment diagram (Docker host, CI/CD) | Reuse P1 (SRS Figure 6) | Ready to insert | Check service names match prototype Compose file. |
| 23 | 13.3 | Revised Gantt chart (6 sprints) | Mermaid §13.3 + matplotlib render `fig23-gantt.png` | Done (31 Dec 2026) | Real calendar dates: Phase 2 doc 5–7 Jan 2027, presentation 16 Jan, Phase 3 27–29 Apr, Phase 4 doc 1–3 Jun, final presentation 12 Jun; 8th-semester dates projected, holidays may shift. Recreate in MS Office only if FYP office requires. |
| T1 | 9 | Unit test results table + coverage | Test run output (PyTest/Jest) | Capture needed | Insert real counts only. No invented pass/fail. |
| T2 | 9 | Integration results IT-01–IT-08 | Test run / manual demo log | Capture needed | Fill Actual/Status from prototype; IT-09–IT-14 stay planned. |
| — | 8 / 13 | Burndown chart | Board export | Later sprint | Phase 1 burndown is a planned baseline for 18 sprints — do not reuse as actuals. Start fresh in Sprint 1. |
| — | 9.1 | Git branching workflow diagram | Reuse P1 (SRS Figure 8) | Optional | Only if space allows; workflow is already tabled in §9.1. |

## Rendering / capture checklist

1. Render all Mermaid blocks (Figures 1–10, 23) to PNG/SVG at print resolution; keep the Mermaid source in the repo beside the images.
2. Extract Phase 1 DOCX images (`word/media/image1.png` … `image11.png`) and identify architecture, use-case, sequence, ERD, deployment and branching images by viewing them; record the filename mapping here once known.
3. Capture prototype screenshots at desktop width (and optionally one mobile-width marketplace shot for NFR-U2 evidence) with seeded data clearly labelled in captions.
4. Replace every `[PLACEHOLDER: ...]` in `SDS_Phase2.md`; search for `PLACEHOLDER` before submission — zero should remain except intentionally-labelled later-sprint items, which should be reworded as planned work.
5. Confirm figure numbering in the final document matches this inventory after insertion.

## Assembly status (31 December 2026)

All figures rendered/captured into `figures/` and inserted into
`PROPLISTIX-P2-SDS.docx` / `.pdf` (60 pages). Phase 1 DOCX image mapping
(identified by viewing): image1 = UCP logo, image2 = idea-defence feedback
e-mail screenshot, image3 = architecture (Fig. 1), image4 = 18-sprint Gantt
(not reused), image5 = use case (Fig. 2), image6 = report sequence (Fig. 4),
image7 = Phase 1 ERD (superseded by redrawn 18-table Fig. 9), image8 =
deployment (Fig. 22), image9 = burndown (not reused), image10 = branching
workflow (Fig. 21), image11 = UCP/PCIT logo. New diagrams (Figs. 3, 5–10,
12, 18–20 wireframes, 23 Gantt) rendered by `make_figures.py`.
Screenshots Figs. 11, 13, 14, 14b, 15 (crop), 16, 17 from the running
prototype with seeded/sample data labelled. Remaining placeholders are
listed in the assembly report (submission date/format, GitHub link, SDP
meeting entries/signatures, supervisor presence, official LDA/FBR sources,
academic-calendar dates, Phase 1 feedback if later supplied).
