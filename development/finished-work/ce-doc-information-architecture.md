# CE beta documentation information architecture

**Status:** Stage 1 requirements approved; Stage 2.1 root navigation and Stage 2.2 homepage working design approved; deeper layouts remain in review. Prior working design retained below; implementation partial.  
**Version/date:** 0.3.35 — 1 January 2027 (Stage 2.1 review amendment; Stage 1 v0.2 approved with narrow homepage exception; prior design retained)  
**Scope:** Reviewer beta branch `RTD_ReviwersFeedback_Integrtaion`; not an official CE standard or approved release plan.  
**Companion:** [Technical architecture](ce-doc-technical-architecture.md) · [Migration log](ce-doc-beta-migration-log.md).

## 0. Controlled redesign restart — Stage 1: documentation requirements

**Checkpoint:** 31 December 2026; requirements approved as the beta design baseline in user review. Approved source revision: [e67bdaa](https://github.com/ashraf-widaa/calibrated_explanations/commit/e67bdaa2dc19543c16fa8ca9a80e4cc626139b62). Approval applies to DR-01–DR-15 and reviewer traceability as design inputs, not to individual reviewer issue closure, implementation or official maintainer acceptance.  
**Mode:** Documentation design only (no public source migration, runtime change, or release scope change).  
**Implementation baseline:** [cd8fc6b](https://github.com/ashraf-widaa/calibrated_explanations/commit/cd8fc6b76463661dad06de0583da2340a2f3463a) on the beta branch. Historical official audit: [c0e3365](https://github.com/Moffran/calibrated_explanations/commit/c0e336558687d81cee6e24237a1248c4fbaddb28), not assumed to be current upstream.

Earlier sections below remain the preserved working design (v0.1); they are inputs, not evidence that all layouts have been accepted or implemented. Restart means re-review and control the design, not reset Git history or discard verified beta changes. The user expressly requires the current approved homepage layout and wording to be retained; only necessary destinations may change without a new visual-design decision.

### 0.1 Purpose and boundaries

CE is both a scientific methodology and an open-source Python software project. Documentation must communicate the scientific motivation, methods, gaps/contributions and limitations; the current package, capabilities, interfaces and implementation; practical learning and use; and research/software evolution and participation. Treat these as four dimensions of the same project, with independent reader journeys and contextual cross-links. Do not equate the four CE pillars with four Diátaxis page types.

Scope: `docs/` and necessary documentation-related verification/dependencies on the named beta branch. Exclude official upstream changes, PR preparation/submission, Python runtime changes, `site/` or RTD administration changes. Use root code, examples, notebooks, configuration, release history, research references and standards as authoritative source material, not parallel manually maintained copies. No new engineering policy, release plan, capability registry or commitment is created here.

### 0.2 Sources and evidence hierarchy

- User decisions: preserve current homepage, prior Get Started direction, dual CE identity, four independent pillars, retain API reference and audience identities, separate reader-facing and technical source structure, incremental saved review gates. These are beta design constraints, not upstream approval.
- Original Reviewer 1 report: *Review Report: New Beta Version of the Calibrated Explanations Documentation*, dated 18 December 2026, 11 pages, reviewed `docs-two-path-fixes-20261127` (reported v1.1.0.dev0). The reviewer executed the classification path using CE 1.1.3, reviewed other modes and captured Expert Hub examples without executing them independently.
- Original Reviewer 3 feedback, initial and extended assessment, 10 December 2026, five pages: engineering and reproducibility focus. Documented classification execution with CE 1.0.2 and scikit-learn 1.8.0; extended message reports numerical agreement across core modes. Initial detailed execution explicitly did not run the full regression walkthrough. Do not infer comprehensive validation.
- Both originals were read from the user's saved files for this checkpoint. The summaries below are paraphrased; personal correspondence and screenshots are not copied into Git. Reviewer page references are to the original reports, not the current RTD build.
- CE governing constraints: [STD-004](../standards/STD-004-documentation-audience-standard.md), [ADR-021](../adrs/ADR-021-calibrated-interval-semantics.md), [ADR-012](../adrs/ADR-012-documentation-and-gallery-build-policy.md), and repository contributor rules. External methods: [ISO/IEC/IEEE 26514:2022](https://www.iso.org/standard/77451.html) (public scope only), [Diátaxis](https://diataxis.fr/), [Docs as Code](https://www.writethedocs.org/guide/docs-as-code/). Existing CE authority takes precedence.

### 0.3 Audience needs

| Audience | Required outcome |
|---|---|
| Newcomer | Understand what CE adds, how calibration differs from accuracy, the basic workflow and first example without assuming statistical expertise. |
| Practitioner | Choose a task/mode, run CE, read the output, apply it to own data and evaluate results with prerequisites and limits. |
| Researcher | Understand motivation, research gaps/contributions, mathematics and mode-specific assumptions/limits; find papers, reproducibility resources and open questions. |
| Engineer/integrator | Select compatible model/input/interface, integrate CE into pipelines/applications, inspect output shape/schema, configure/diagnose safely. |
| Contributor | Understand software and research evolution, extension boundaries, governance, setup, verification and contribution process. |

Roles may overlap. Preserve direct audience hubs and support readers entering any pillar independently.

### 0.4 Documentation design requirements (beta-local traceability)

These IDs track documentation design needs only; they are not CE capability requirements or replacements for engineering standards.

| ID | Requirement | Evidence source | Acceptance evidence to collect |
|---|---|---|---|
| DR-01 | Preserve the current homepage visual design, approved wording, card order, Quick Start, audience and project/resource links, and separate Commercial Services. Explicit approval for visible changes. | User; R1 pp. 1, 11; R3 p. 5 | Source/render comparison with baseline; test destinations and select audience start routes. |
| DR-02 | Four standalone subject journeys, distinct page responsibilities and canonical detail. Link between pillars only where useful. | User; R1 pp. 6–8; Diátaxis; STD-004 | Reviewed navigation map and content ownership; no competing detailed sources. |
| DR-03 | Get Started introduces value, functional lifecycle, conceptual software capabilities and separate browser/Python routes. Distinguish core vs optional operations and task/mode/capability. | User; R1 pp. 1–3, 7–8, 11 | Approved entry-page layout; reader can choose route and reach first result. |
| DR-04 | Scientific explanations distinguish calibration, accuracy, binary/multiclass bounds, interval regression, threshold-event probabilities, weight ranges and limitations; no causal or statistical significance overclaim. | R1 pp. 1–7, 10–11; STD-004; ADR-021 | Mode-specific canonical semantic review; author decisions and concise contextual pointers. |
| DR-05 | Show data/label prerequisites and independent evaluation; fit preprocessing only on training data, calibrate on separate labelled data, pass feature rows for prediction/explanation. | R1 pp. 2–5; R3 pp. 1–4 | Correct workflow diagram and validated examples; distinguish evaluation from inference labels. |
| DR-06 | Preserve example and learning-path continuity, first-use definitions, readable annotated visuals and no-code interpretation; align sidebar, page steps and next links. | R1 pp. 2–8, 10–11; R3 p. 5 | Browser/Python walkthroughs including installation-to-first-example-to-interpretation, focused screenshots and mobile/readability review. |
| DR-07 | Clarify output semantics, explained class, threshold arguments, original prediction vs feature weights/perturbed predictions, and contracts for fields/array shapes/units/schema. | R1 pp. 2–6; R3 p. 1 | Verify public API examples and consolidated reference against stated version. |
| DR-08 | Explain supported estimator interfaces, array vs named DataFrame pipeline restrictions, fitted pipeline check and configured preprocessing adaptation. | R3 pp. 1–3 | Reproduce supported and unsupported cases; verify diagnostics, preserve column order. |
| DR-09 | Supply reproducible runnable examples, pinned tested environment and immutable data, checks for rows/outputs, downloadable code where useful; separate latest release from reproduced capture. | R1 pp. 4–5, 8–11; R3 pp. 1, 3–4; ADR-012 | Run version-specific examples, retain observed outputs and note untested modes/warnings. |
| DR-10 | Correct blocking alternative plot call; qualify renderer colors, optional plotting extras, fonts/warnings and headless behavior. | R1 pp. 3–6, 10; R3 p. 4 | Reproduce supported plotting on intended versions; regression tests and visual check. |
| DR-11 | Make integration, serialization, configuration, telemetry, safe defaults, extension contracts and troubleshooting findable without duplicating public reference. | R3 pp. 1, 5; user | Engineer task review, link checks, validate output/telemetry contracts and failure behavior. |
| DR-12 | Distinguish companion browser/enterprise experiences, illustrated cases, scientific claims, optional plugins and actual OSS capabilities; obtain author review where required. | R1 pp. 3, 5–7, 11; user | Qualified lab and categorical/alternative examples; preserve open scientific questions; no unsupported deployment, causal or compliance claims. |
| DR-13 | Maintain scholarly, concise, audience-first documentation: page-purpose/type/tier, progressive disclosure, cross-references, glossary and accessible layouts. | STD-004; ISO public scope; Diátaxis; R1/R3 | Page design review against all applicable STD-004 §7 criteria with source/reader checks. |
| DR-14 | Separate user-facing routes from canonical physical file organization; preserve old URLs/anchors and dependency integrity. | User; Docs as Code; ADR-012 | Technical design traceability, dependency scan, strict render, URL/anchor/redirect checks. |
| DR-15 | Record each stage, user review decision, changed files, original comment disposition and verification evidence. Do not mark untested items as resolved. | User; Docs as Code; ADR-012 | Versioned checkpoint and migration log; clean checkout/RTD and full conformance reviewed before future PR. |

### 0.5 Original reviewer feedback traceability — grouped by concern

All groups are **review inputs, verification pending in the restarted process**. Prior implementation evidence in the migration log is retained, but a group is not closed automatically. Detailed item-level dispositions can be refined during page review.

| Group | Reviewer evidence (original pages) | Required response and mapping |
|---|---|---|
| R1-A | Homepage clarity and next actions (p. 1); retain overall beta structure (p. 11) | Preserve homepage layout; make next steps evident in Get Started and connected routes. DR-01–03. |
| R1-B | Calibration intuition; workflow diagram and test set; core before optional features (pp. 1–2, 7) | Intro probability example and train/calibration/evaluation separation; use consistent task/mode/capability. DR-03–05. |
| R1-C | Binary vs multiclass bounds, explained class, probabilistic regression threshold args (p. 2) | Mode-specific descriptions, public API calls and explicit class/threshold semantics. DR-04, DR-07. |
| R1-D | Expert Hub feature abbreviations, Venn–Abers, ensured/Pareto concepts, screenshot crops, color convention and enterprise Decision Lab qualification (pp. 2–3) | Explain at first use, focus images, distinguish renderer sign and lab guarantees; author review lab wording. DR-06, DR-10, DR-12–13. |
| R1-E | Feature substitution reference and percentage-point interpretation; exchangeability/fixed model and preprocessing (p. 3) | Interpret actual quantity, distinguish assumptions; link canonical semantics. DR-04–05, DR-07. |
| R1-F | Conflicting next steps, installation before first example, pin environment/data, preprocessing/zero missing values, case-slice rationale (p. 4) | Separate browser and Python paths; reproducibility and data/shape explanations. DR-05–06, DR-08–09. |
| R1-G | Font/plot warning; categorical encoding; example switch; alternatives may confirm prediction; no-code vs Python collections and variable reuse (p. 5) | Correct visual/code continuity, qualify categorical encoding and alternatives. DR-04, DR-06–10, DR-12. |
| R1-H | Prediction-value metadata, **blocking** unregistered alternative plot style, weight range not significance, `uq_interval=True`, point estimate vs class change, repetitive onboarding/motivation (p. 6) | Verify public fields, use tested plotting call, mode-specific terminology and canonical ownership. DR-02, DR-04, DR-07, DR-10. |
| R1-I | Author confirmation of Venn–Abers, CPS, multiclass normalization, threshold-event and feature-weight statements (p. 7) | Maintain canonical semantics and explicit unresolved questions; no formal scientific approval inferred. DR-04, DR-12. |
| R1-J | Positive classification execution evidence, captured outputs, script/notebook, limits of testing; font/cropped figure and sequence feedback (pp. 8–11) | Preserve reproducibility and separate executed/not executed cases; review reader routes and display. DR-06, DR-09–10, DR-13, DR-15. |
| R3-A | **Blocking** fitted named-DataFrame pipeline case, recommended array compatibility probe and positional selectors (pp. 1–3) | Document compatible inputs and verified adaptation, not unconditional pipeline support. DR-05, DR-08. |
| R3-B | Quick API wording about three labelled parts (p. 3) | Explicitly distinguish labels required for training/calibration/evaluation from feature-only inference. DR-05. |
| R3-C | Version-pinned optional install, immutable dataset and row count checks, version-specific plotting warnings (pp. 1, 3–4) | Pin environment/data for reproducibility; qualify warnings, optional viz and outputs. DR-09–10. |
| R3-D | Supported model interfaces, consolidated return types/array dimensions/uncertainty, unresolved pipeline telemetry link (p. 1) | Verify engineering contract and cross-reference routing. DR-07–08, DR-11, DR-14. |
| R3-E | Positive engineering route, same-case outputs, contributor checklist; readable classification alternatives figure (pp. 4–5) | Retain approved entry routes and reproducible coherent cases. DR-01–03, DR-06, DR-09, DR-15. |

Two reviewers' blocking findings may already have beta corrections; this checkpoint records the original severity and requires current-version confirmation. Do not confuse their test versions or treat either review as formal validation of all scientific guarantees.

### 0.6 Controlled stage sequence and approval gates

| Stage | Saved deliverable | Current status |
|---|---|---|
| 1 — Requirements | Section 0 of this specification and traceability groups | Approved by user, 31 December 2026 |
| 2 — Information architecture | Revise sections below: navigation map, each entry/child page purpose, audience, type/tier, exact layout, content, cross-pillar links and acceptance checks. Save approved decisions after each page group. | Stage 2.1 draft saved for user review; prior work retained |
| 3 — Technical architecture | Update companion technical design with approved source ownership, file map, dependencies, URL/version/build rules. | Prior draft retained; restart pending |
| 4 — Gap analysis | Compare official, current beta and approved design; map reviewer disposition and missing content. | Prior audit retained; refresh pending |
| 5 — Implementation | Small verified commits and evidence entries; no uncontrolled moves. | Paused after previous slice |
| 6 — Acceptance | Reader tasks, standards checks, verified RTD preview and clean-checkout evidence, unresolved review list. | Pending |

Stage 1 user review completed on 31 December 2026. Proceed to Stage 2 (information architecture design review), starting with the overall navigation map; save each reviewed page group before continuing. Maintain Git history and append a stage checkpoint to the migration log after every saved design/review or implementation stage. Do not call a draft approved merely because it is committed. Record approval or requested changes separately. No public page change is part of this checkpoint.

## Stage 2.1 — Overall user-facing navigation architecture (draft checkpoint)

**Date:** 31 December 2026. **Status:** proposed for user review, not yet approved or implemented.  
**Stage 1 authority:** approved requirements DR-01–DR-15, [approval commit 0c88b57](https://github.com/ashraf-widaa/calibrated_explanations/commit/0c88b579032c68df0a59c63cc3d964d4d2b71879).  
**Current source baseline:** same commit. Read current homepage, seven entry routes and audience hubs, foundations/tasks/API references, installation/browser routes and maintenance page; this is a source review, not a live RTD screenshot or browser test.

### A. Design distinction

Three independent navigation mechanisms serve one canonical content collection:
1. Homepage: approved visual layout, wording and card arrangement are locked; only necessary destinations may change after dependency verification.
2. Sidebar: persistent orientation and direct entry routes; keep it concise and audience-first under STD-004. A sidebar group caption is not necessarily a page or physical directory.
3. Page-local navigation and contextual links: expose internal sections, child topics and links across pillars. A journey is not a mandatory ordered sequence through all pillars. One topic has one intended sidebar parent and can be linked from many other entry points.

The reader-facing map below does not prescribe physical paths or renames. Exact leaf-page ownership, title, page layout and depth will be reviewed during subsequent page-group checkpoints. The technical design is separate.

### B. Observed current root sidebar (source, not render)

| Group | Entries in current order |
|---|---|
| Start here | Get started; Practitioner Hub; Research and Reproducibility; Contributor hub |
| Learn Calibrated Explanations | CE: What & Why; How CE Works; CE Software Architecture & Integration; CE in Practice |
| Core references | Shared Foundations; Tasks and capabilities; API Reference |
| Companion projects | Plugins |
| Migration and project docs | Project & Resources; Migration; Upgrade; Documentation maintenance |

The homepage has four learning cards, with two belonging to the scientific pillar, one software and one practice. The Project card is under Project & Resources, not a fifth learning card. Commercial Services stays in its own homepage area (external link). Quick Start directly reaches the browser learning route; Get Started is the overall onboarding entry; Python can be chosen without completing the browser route.

### C. Proposed navigation map (logical reader-facing design, not sidebar rendering)

```text
Home [existing layout retained]
  Get Started [introductory orientation]
    Browser route -> worked example -> interpretation
    Python route -> installation or skip if ready -> first explanation -> interpretation
    Contextual next choices -> practical application, science, software or project

  Pillar 1: CE: What & Why / How CE Works
    What & Why -> motivation, gaps/contributions, scope, related methods
    How CE Works -> scientific prerequisites, workflow, calibration by task,
                    explanation methodology, advanced concepts, semantics and limits

  Pillar 2: CE Software Architecture & Integration
    Overview and capabilities -> architecture and implementation ->
    interfaces/contracts -> integration -> configuration/operations -> extensibility
    API Reference is a direct shared lookup route, not a competing copy

  Pillar 3: CE in Practice
    Explore via Expert Hub, Practitioner Hub or Decision Lab (qualified companion)
    Practical objectives -> tutorials/how-to -> interpretation -> own data/evaluation
    Applications and illustrative use cases

  Pillar 4: Project & Resources
    Scientific and software development journeys
    Limitations, research questions and roadmap
    Researcher Hub and Contributor Hub
    Governance, support, citations, glossary, releases, source and license

  Direct audience routes: Practitioner Hub, Researcher Hub, Contributor Hub
  Core reference routes: foundations, tasks/capabilities, API
  Companion projects: plugins and qualified linked resources
  Commercial Services [separate external route, not a pillar]
```

Arrows denote a possible reading sequence, not a required prerequisite or extra page. The labels for pillar 1's two visible cards and the other existing cards remain unchanged. The four dimensions remain standalone, with Home and Get Started as orientation rather than a fifth pillar. Audience hubs remain discoverable early; their role is curation, not duplicated subject content.

### D. Candidate persistent sidebar refinement — decision required

Recommend maintaining the approved homepage and current order of learning cards and audience entries, while making project evolution visible as a primary navigation group rather than burying it in a migration-labelled group. Proposed root sidebar group order (headings only; no implementation yet):

| Group | Entries | Proposed change and reason |
|---|---|---|
| Start here | Get started; Practitioner Hub; Research and Reproducibility; Contributor hub | Retain audience-first entry order (STD-004). Quick Start remains homepage direct action and a route from Get Started. |
| Learn Calibrated Explanations | CE: What & Why; How CE Works; CE Software Architecture & Integration; CE in Practice | Preserve existing order and names; readers can enter any route. |
| Project & Resources | Project (existing Project & Resources landing); Migration; Upgrade | Bring pillar 4 forward and use a descriptive group name; migration/upgrade remain accessible prior to detailed placement review. |
| Core references | Shared Foundations; Tasks and capabilities; API Reference | Retain direct shared lookup routes; no duplicate topic copies. |
| Companion projects | Plugins | Preserve existing companion route, not a fifth pillar. |

Documentation maintenance remains accessible under Contributor Hub through a contextual link (candidate change from its current root slot); no content, legacy path or link retirement authorized. Review whether migration and upgrade should remain direct within Project & Resources or be accessed from its maintenance/support section when designing that page. Commercial Services remains separate on the homepage and relevant project context; no added commercial sidebar group proposed. Alternate option: retain current sidebar grouping exactly. The recommendation is a limited sidebar refinement, not a homepage visual edit, and requires user approval. Existing links remain in place until an approved implementation.

### E. Navigation rules and acceptance checks

| Stage 1 requirement | Navigation decision / check |
|---|---|
| DR-01 | Compare approved homepage source and rendered layout; no visible change without user decision. |
| DR-02 | Four pillar dimensions have entry routes; no duplicated detailed page to give it another route; each audience reaches its goal without unrelated reading. |
| DR-03, DR-05, DR-06 | Quick Start vs Get Started vs Practice distinct. Browser and Python can follow their own routes until interpretation; installation leads to first example, not interpretation of a nonexistent result. Keep task/mode/capability identity consistent. |
| DR-04, DR-07–12 | Canonical scientific semantics and software/API routes accessible by contextual links; user can navigate directly to tasks, integration, output details, limitations and qualified companion experiences. |
| DR-13 | STD-004 Tier 1–3 depth is independent of sidebar depth; Diátaxis page type independent of pillar. Audience hubs above deep architecture; labels/links describe destination. |
| DR-14–15 | Canonical ownership, compatibility and dependency checks performed before source moves; record each reviewed and saved group explicitly. |

Reviewer 1 R1-A/F/J: distinct starting points and consistent learning-path continuity; Reviewer 3 R3-A/D/E: engineering entry, practical path, and contribution discoverability. These are navigation design responses, not evidence that reviewer findings are resolved. Validate with reader tasks (newcomer, practitioner, researcher, engineer and contributor): find a first browser/Python example, interpretation guide, mode-specific semantics, public API/output contract, integration guidance and contribution steps from their intended entry without unrelated mandatory reading. Check rendered sidebar/next links, mobile navigation, accessibility and old URLs during implementation.

### F. Next review sequence

After user approval of Stage 2.1, review and save separately: 2.2 homepage (preserve exact approved source and layout); 2.3 Get Started and both beginner routes; 2.4 scientific pillar, including both entry pages; 2.5 software pillar; 2.6 practical pillar; 2.7 project evolution and resources; 2.8 cross-pillar links and audience hubs. Each review captures page purpose, audience, required content, actual and intended layout, child-page map, sources, reviewer mapping, type/tier, acceptance and open issues. Stage 3 file mapping/migration remains paused until user-facing design is reviewed. No source relocation or rendered re-layout was attempted here.

### G. User review amendment — single onboarding entry and clearer pillar identity (31 December 2026)

**Decision confirmed by user:** Remove Quick Start as a separate homepage entry point and retain Get Started as the single primary onboarding route. This is a narrow, explicit exception to the previously approved homepage-preservation requirement DR-01. The rest of the approved homepage layout/style is preserved unless separately agreed. This changes presentation/navigation, not the underlying tutorial content or published legacy routes: retain browser-first guidance and Python exploration within Get Started, preserve compatibility and route to the same canonical material. Exact Get Started content and layout are to be agreed in Stage 2.3; exact homepage button wording/layout in Stage 2.2. Do not remove an existing quickstart page, anchor or external route from the technical sources during this design checkpoint.

**Pillar purpose refinement:** The following reader-facing questions and candidate title directions are for review, not final card labels. Scientific and software identity remain complementary. The capability map is central to Pillar 2, not a second API reference or a replacement for architecture.

| Pillar | Central question / proposed title direction | Ownership and boundary |
|---|---|---|
| 1 — Understanding the theoretical foundations behind CE | Why does CE exist, and what scientific principles make it work? | Motivation, gaps, contributions, theoretical/mathematical foundations, calibration and explanation methodology, assumptions/guarantees/limits. Preserve What & Why and How CE Works as two current homepage entry routes unless user later approves combining/renaming them. |
| 2 — CE library capabilities and architecture | What does the CE library provide, and how are those capabilities realized? | Capabilities map by task/mode, core/optional operations, public interfaces, technical contracts, architecture, integration/configuration/extensions. Link scientific semantics and practical guide, not duplicate them. |
| 3 — How can the CE library be used? | Who can use CE, for which practical objectives, and how? | Guided learning and applications, objectives, tutorials/how-to, interpreting and communicating outputs, own-data adaptation and evaluation. Use authoritative capabilities/semantics links. |
| 4 — CE research and software development journey | How has CE evolved, what remains unresolved, and how can we contribute? | Scientific and software history, open questions, roadmap, research/contribution paths, governance and project resources. Keep commercial services separately identified. |

Example: a factual explanation is described scientifically in pillar 1, technically as an operation and output in pillar 2, applied/interpreted in pillar 3, and discussed in terms of open research/development in pillar 4. One canonical detailed source per perspective; no duplicate content.

**Audience links: user has raised a question, not decided to remove them.** Recommend avoiding a separate audience-links block on the homepage if it crowds the main conceptual routes. Retain the audience identities and direct access through the audience-first sidebar (STD-004 §4) and contextual entry points: Practitioner Hub within practice; Researcher and Contributor Hubs within Project & Resources; Engineer/integrator via Pillar 2 and API Reference. Do not delete hub pages or change sidebar paths during design. Reviewer 1 asks for clear starting points; Reviewer 3 values engineering and contribution access. Review homepage direct audience links explicitly in Stage 2.2 and decide sidebar presentation before accepting Stage 2.1. The earlier proposed sidebar order remains a draft, not an approved change.

**Status:** Single Get Started entry decision recorded; detailed pillar wording, number of visible scientific cards, audience-link presentation, and sidebar refinement require user review. Stage 1 scope otherwise remains approved. DR-01 amendment is specific to the homepage Quick Start action; DR-02/03/06/07/11/13/14/15 remain applicable. No public page changes, removals, RTD deployment or technical migration authorized here.

### H. User review amendment — practical integration versus project contribution (31 December 2026)

**User-directed scope refinement:** Pillar 3 is about using CE and integrating the existing library into the reader's workflow. Pillar 4 is about contributing to CE, framed by how the project has evolved, its current state, and how to contribute. This amendment takes precedence over earlier descriptions where practical integration was assigned primarily to Pillar 2. Final reader-facing titles and page group order remain proposals.

| Pillar | Candidate title | Responsibility |
|---|---|---|
| 1 | Scientific Foundations of CE | Motivation, scientific foundations, methods, assumptions and guarantees. |
| 2 | CE Library Capabilities & Architecture | Capability map, current supported interfaces, architecture and technical contracts, including integration and extension mechanisms. |
| 3 | Using & Integrating CE | Practical objectives, guided browser/Python exploration, Expert Hub/Decision Lab/Practitioner Hub, own-data workflows, task-oriented integration with existing ML pipelines/applications and interpretation/evaluation. |
| 4 | CE Evolution & Contribution | How CE has evolved (scientific publications and software milestones), where it stands today (maturity, limitations, open questions and roadmap), and how to contribute (research/reproducibility and software development through the Researcher and Contributor Hubs), plus project resources. |

**Canonical ownership rule:** Pillar 2 describes what integration/extension interfaces are and their contracts; Pillar 3 owns the reader's practical adoption tasks, including use of existing plugins, pipelines, application integration and consuming outputs; Pillar 4 owns contributing changes to the CE project, including research extensions, new plugins and software contributions. Cross-link shared technical contracts instead of repeating them. An integration guide is primarily a Pillar 3 how-to, even if accessible from Pillar 2; retain physical sources and URLs until the technical architecture mapping is reviewed. Pillar 4 current-state narrative links to the current capability map (Pillar 2), canonical scientific limitations (Pillar 1) and practical constraints (Pillar 3), rather than duplicating them. Do not equate illustrative companion examples with open-source CE functionality or infer validated deployment, causal effects or roadmap commitments.

**Status:** User-directed scope recorded; exact labels, page maps, homepage layout and audience-link presentation await review. No source-folder relocation, implementation or upstream PR authorized by this amendment. Stage 1 remains approved; Stage 2.1 remains in review.

### I. User approval — Pillars 2, 3 and 4 (31 December 2026)

**Decision:** User requested saving the agreed design for Pillars 2, 3 and 4. Record their identities, purposes and content ownership as the approved working design for this stage; detailed page structures, exact public labels and homepage presentation are to be reviewed separately. Pillar 1 is not included in this approval.

| Pillar | Agreed working name | Approved purpose |
|---|---|---|
| 2 | CE Library Capabilities & Architecture | What the existing CE library provides and how its capabilities are realized in software. |
| 3 | Using & Integrating CE | How users adopt CE for practical objectives and integrate it into their existing workflows. |
| 4 | CE Evolution & Contribution | How CE has evolved, where it stands today and how readers can contribute to its research and software development. |

**Pillar 2 content direction:** Capability map by supported task/mode, core and optional capabilities, architecture, public interfaces, configuration, integration and extension mechanisms, and API/output contracts.

**Pillar 3 content direction:** Practical objectives; explore CE (Expert Hub and Decision Lab, with companion scope qualifications); use CE in Python (tutorials and Practitioner Hub); apply CE to own data; integrate CE into workflows, ML pipelines and applications; interpret and evaluate results.

**Pillar 4 content direction:** Scientific and software evolution; current state, limitations, open questions and roadmap; research contributions (Researcher Hub, reproduction and evaluation); software contributions (Contributor Hub, development, tests, reporting and extensions); project resources (governance, community, citation, source, licensing and support). Commercial services remain distinct.

**Non-duplication rule:** Pillar 2 owns technical explanations and contracts, Pillar 3 task-oriented use and integration instructions, Pillar 4 scientific and software contribution instructions. All three link to Pillar 1 for scientific rationale and guarantees, and cross-link canonical details where needed. Retain the approved requirements, reviewer traceability, existing URLs and scope restrictions. This is a design agreement, not a verification of current capabilities or reviewer issue closure.

**Next gate:** Review Pillar 1 identity before finalizing Stage 2.1; then review homepage and Get Started layout. Technical mapping and physical implementation remain paused.

### J. User approval — Pillar 1 and scientific-to-software connection (31 December 2026)

**Decision:** User explicitly approved Pillar 1, Scientific Foundations of CE, with a refinement: scientific contributions should also explain how they are realized in the CE library. All four pillars now have approved working identities and content scope. This does not approve their exact public labels, page layouts, sidebar presentation, or source reorganization.

**Pillar 1 entry-point design:** Retain the two complementary existing scientific entry routes, subject to exact homepage layout review:

- **CE: What & Why:** background and motivation; research gaps; scientific contributions and their realization in the CE library; scope and applicability; relationship to existing methods. Conceptual explanations should be understandable without advanced mathematics.
- **How CE Works:** machine-learning and statistical foundations; CE methodology and conceptual workflow; calibration methods; construction of factual and alternative explanations; advanced scientific concepts; assumptions, guarantees and limitations. Progressively introduce notation, equations, worked examples and original research references. Preserve mode-specific semantics and author-review qualifications.

**Revised content requirement — scientific contributions:** Explain CE's main scientific contributions and how the underlying methods are realized in the CE library to provide calibrated predictions and uncertainty-aware factual and alternative explanations. Establish a conceptual research-to-software mapping: method → role in CE workflow → observable capability/output. For example, connect the Venn–Abers and conformal predictive-system constructions to their distinct supported prediction modes, and explanation methodology to the corresponding factual and alternative outputs. Verify current behavior against the documented release and distinguish published results, current implementation and experimental/proposed capabilities. No claim of formal feature-level coverage, causal effects or universally applicable guarantees.

**Boundary with Pillar 2:** Pillar 1 explains the algorithm and mathematical principles, including how they are applied conceptually in the library; Pillar 2 owns the current capability map, software components, execution paths, architecture, API contracts and technical implementation detail. Pillar 3 owns runnable use and integration guidance; Pillar 4 owns research/software evolution and contribution. Add contextual cross-links at the point of need rather than duplicate method derivations or API details.

**Existing beta content:** Retain and reconcile the two scientific landing routes, motivation and ML essentials, CE workflow, calibration methods, factual/alternative concept guides, canonical calibrated interval semantics and advanced concepts; link to literature and replication sources. Review the mixed Shared Foundations landing role and overlap with Get Started, practical guides and technical references. Preserve existing source paths, aliases and anchors pending technical mapping. Keep worked mathematical examples in Pillar 1 and operational how-to steps in Pillar 3; retain traceability to Reviewer 1 and Reviewer 3 requirements. No reviewer item closed by this decision.

**Next gate:** All four pillar identities/content scopes agreed. Complete remaining Stage 2.1 navigation decisions and review exact homepage (Stage 2.2) and Get Started (Stage 2.3) designs, with detailed layouts and physical mapping separately approved. No public page changes or technical migration authorized here.

### K. User-directed refinement — capability framework shared across Pillars 1 and 2

**Requirement:** Explain the scientific contributions and core capabilities, optional capabilities, data roles/splitting, training through the wrapper versus wrapping a fitted estimator, and calibration by mode consistently in Pillars 1 and 2. Get Started introduces these concepts briefly; Pillar 3 provides practical how-to guidance and Pillar 4 research/software contribution paths.

| Category | Content |
|---|---|
| Prerequisites and conventional ML | User prepares compatible supervised estimator and feature representation, separate training and held-out labelled calibration sets, and independent test data for evaluation. Data splitting is the user's responsibility in the recommended workflow. Fit preprocessing on training data only. |
| Model preparation | Wrap an unfitted compatible estimator and delegate fitting via wrapper fit, or wrap an already fitted compatible estimator without retraining. CE is not a new supervised-learning algorithm. |
| Core CE methodology | Calibrate outputs using labelled calibration data; request calibrated predictions and task-specific uncertainty, factual explanations or alternative explanations. These post-calibration operations are independently requested, not mandatory successive calls. |
| Optional scientific capabilities | Conditional/Mondrian calibration, difficulty normalization, guarding, rejection, conjunctions and alternative filtering; distinguish stages, eligibility, scope and experimental/version-specific status. Not every operation is applicable to every mode or configuration. |
| Supporting software capabilities | Wrapper lifecycle, visualization, result access/export/serialization, runtime configuration, plugin mechanisms and integration interfaces. Distinguish supporting software functionality from scientific contributions. |

**Mode mapping:** classification (binary/multiclass) → Venn–Abers → class probability estimate and reported bounds; interval regression → CPS → numerical prediction and requested percentile interval; probabilistic regression → CPS plus Venn–Abers → probability estimate and reported bounds for a defined target event. The latter two can use the same fitted regressor; distinguish task, semantic mode, calibration method and capability. Keep mode-specific qualifications (including pair vs merged probability and multiclass normalization), exchangeability/data conditions and author-review flags in the canonical semantics source. Do not equate reported explanation ranges with formal feature-level coverage.

**Ownership:** Pillar 1 explains why separate data are needed, the theoretical workflow, scientific contributions, method selection, mathematical construction, interpretation and limitations; Pillar 2 explains compatible model/data interfaces, wrapper lifecycle and delegated training, current supported capability map, calibrator/runtime selection, API/output contracts and optional configuration. Pillar 3 owns executable task-focused workflows, visual interpretation and integration; Pillar 4 owns research and software contributions. Get Started visually introduces the common workflow. The capability map should classify operations by workflow stage, task/mode, core/optional/supporting status and eligibility; link to canonical science, technical references and use instructions rather than duplicate them.

**Existing evidence and reconciliation:** Read current branch sources `docs/tasks/capabilities.md`, `docs/get-started/ce-tasks-and-modes.md`, `docs/get-started/index.md`, `docs/get-started/quick_api.md`, `docs/get-started/apply-to-your-data.md`, `docs/foundations/concepts/ce_workflow.md`, `docs/software/index.md`, `docs/software/architecture/index.md` and parameter reference. Existing manifest mixes guarding and optional plugins into a core table; the tasks-and-modes page describes optional operations and a clearer lifecycle. Reconcile one canonical capability map and preserve existing URLs. Source descriptions inspected, not new runtime validation; verify current version-specific optional behavior against source and tests before implementation. Reviewer 1 scientific consistency and Reviewer 3 model/data and output-contract requirements remain open for verification.

**Status:** Shared content requirement recorded; exact page layout and source mapping pending; four pillar working identities remain approved. No public page change authorized here.

### L. User confirmation — shared capability framework

**Decision:** User confirmed saving the framework in Section K as the agreed content requirement for Pillars 1 and 2, including the distinction between prerequisites, model preparation, core CE methodology, optional scientific methods and supporting software capabilities, data roles, model fitting/wrapping and calibration by mode.

**Scope:** This confirms the design content, not version-specific functionality verification, exact page layouts, technical migration or reviewer closure. Use Section K as a design input for subsequent Get Started, scientific and software page reviews. All four pillar identities remain approved; remaining navigation/layout decisions are pending.

### M. Figure design checkpoint — approved placement and interactive capability-map proposal

**User decision:** User agreed with the figure-review recommendations and requested removal of visual redundancy, organization by figure type and consideration of interactive capability/execution figures. This approves the working placement and consolidation direction, not deletion of existing assets or immediate implementation. Preserve public URLs, anchors and existing figures pending physical migration and verification.

**Evidence:** The beta figure audit at commit `e7d16282c0ce692678939d6ae7559e39857b4249` inspected all 156 Markdown/RST documentation files, six conceptual illustrations, four mobile variants, nine library-output plots, nine browser screenshots and eight inline Mermaid diagrams. Static originals are collected in [CE_Beta_Figure_Review.pdf](https://chatgpt.com/library?file_id=libfile_d9d346fa1d748191b2dd97e58bb0c846&account_id=personal); mobile variants count as the same conceptual figure. The review did not regenerate plots, render Mermaid diagrams or verify live RTD. The `ce-at-a-glance` figure was not referenced in the scanned Markdown/RST pages; check other repository references before removal.

| Figure class | Approved working placement | Consolidation direction |
|---|---|---|
| Introductory ML/CE workflow | Get Started, what CE adds | Retain and refine `ce-adds-to-workflow`; show delegated fitting or pretrained estimator and independent calibrated operations. |
| Scientific workflow, methods and statistical outputs | Pillar 1 | Retain `ce-in-ml-workflow` with data roles/mode-specific methods and `ce-output-types` with canonical semantics; avoid duplicate introductory message. Retain mode-specific qualifications. |
| Capability map and software architecture | Pillar 2 | Refine `ce-capability-map`; keep separate public lifecycle, ownership, ordinary inference, reject execution, plugin/configuration and optional/downstream architecture views. |
| Interpretation and practical examples | Pillar 3 | Canonical `ce-reading-an-output` in interpretation; link from scientific motivation rather than repeat full figure. Keep actual tutorial plots and browser screenshots near corresponding tasks; retain companion limitations. |
| Evolution and contribution | Pillar 4 | Candidate new timeline and/or contribution pathway, supported by verified research and release evidence; not yet existing or approved as exact figures. |
| Redundant compact workflow | `ce-at-a-glance` | Avoid adding as another primary figure; assess legacy links and archive/retain as appropriate. Do not delete until impact reviewed. |

**Interactive map proposal for review:** Maintain static scientific workflow diagrams, add an optional interactive capability explorer in Pillar 2 with mode selector (classification, interval regression, probabilistic regression) and selectable workflow stages (model/data preparation, calibration, independently requested prediction and explanation, optional refinement, result access/visualization/serialization/integration). Optional calibration operations belong at the calibration stage; optional inference/refinement functions are not mandatory successive calls. Each node may reveal a short explanation, category, applicability, interface, prerequisites, limitations, and contextual links to Pillars 1 and 3/API reference. Mode/stage selection changes documentation content only; it does not execute CE. A real executable workflow or live result generation belongs in a separately scoped Pillar 3 learning environment. Prefer accessible inline expansion for substantive details and short popovers for definitions; no hover-only content. Never hide all essential content behind JS. Keep a static/text equivalent with descriptive headings, keyboard access, focus handling and mobile behavior; verify no-script and Sphinx/RTD rendering and avoid duplicate canon. Use version-specific source/test evidence for mode eligibility and API behavior. The beta already includes `sphinx_design`, `sphinxcontrib.mermaid`, CSS and custom JS via its template; this demonstrates possible implementation infrastructure, not an implemented or tested interactive map. Exact interaction, layout and implementation stack remain pending review.

**Future technical figure organization:** Group sources by figure type/purpose in the technical documentation design, with stable canonical asset names, responsive variants paired, and plot/screenshot provenance/version and generation metadata where available. Keep inline Mermaid diagrams with their owning explanation pages unless a justified reusable source is needed. Inspect existing figure generation scripts, references, static path and build constraints before any file move; preserve redirects/compatibility where required. No extra figure repository or runtime dependency assumed.

### N. User approval — figure design and interactive capability explorer

**Decision:** User approved the proposed figure design, organization direction and interactive capability explorer demonstrated in chat as the working design for now, explicitly allowing later adjustments. Sections K–M remain the design basis. Record the prototype structure so implementation and later reviews can reproduce the decision.

- **Static visual hierarchy:** Get Started introductory workflow; Pillar 1 scientific workflow/methods and canonical output semantics; Pillar 2 capability map and deeper architecture views; Pillar 3 real plots, interpretation and browser examples; Pillar 4 candidate evidence-backed evolution/contribution visuals. Reduce overlapping figure messages; preserve responsive variants and legacy references.
- **Explorer location:** Pillar 2, as the comprehensive capability map. Get Started retains a compact static overview.
- **Controls:** Select classification, interval regression or probabilistic regression; select wrapping an unfitted estimator (delegated fit) or an already fitted one (no retraining); select individual data roles or scientific/software capabilities. The complete map remains visible while one selected capability's description updates in a contextual expandable/detail panel.
- **Visual groups:** Data and model preparation (training, calibration and evaluation datasets, wrapper); core calibration with mode-specific method and independent prediction/factual/alternative branches; optional conditional calibration, difficulty normalization, guarding, rejection, conjunctions and alternative filtering, applied at their actual eligible stages; supporting result access, visualization, serialization, integration and plugins.
- **Detail content:** Purpose/category, mode-specific output or method, verified public interface, prerequisites/availability, limitations and meaningful deep links to the scientific, software/API or practical pages. Distinguish application-side policy and evaluation. Use only short popups for supplementary definitions; substantive information should be accessible in a persistent detail panel and static/text equivalent.
- **Interaction boundary:** This explorer teaches and navigates; it does not fit a real model or compute new predictions. Real execution belongs to separately scoped Pillar 3 labs/tutorials. Preserve keyboard, mobile and no-script access; test against the Sphinx theme and RTD before public use.
- **Technical organization direction:** Group figure assets logically by type (workflows, scientific, capabilities, architecture, outputs, screenshots, project) with canonical naming, responsive pairs, provenance and compatibility. Exact folder paths and migration remain subject to technical design, reference inventory and verification.

**Approval boundary:** User-approved working design, revisable after review. Not a claim that the prototype exists in the beta, all optional API combinations are valid, or that detailed implementation, page layouts, folder migration, reviewer closure, upstream PR or deployment are approved. Preserve four pillar identities, Stage 1 requirements and capability semantics. Proceed with remaining user-facing navigation/homepage design before physical migration.

### O. Homepage review — partial approval and Project & Resources discussion

**User decision:** Approves proposed homepage sections except the content of Project & Resources, which requires separate discussion. Requests removal of the standalone homepage sentence “Guarantees are mode-specific. See Calibrated interval semantics” and asks for semantics at the appropriate pillar/pages. Retain the current visual arrangement and accepted introduction, single Get Started entry, four learning cards (two scientific, one software, one practice), distinct Commercial Services area. Remove the separate direct-audience-links row from the proposed homepage; retain accessible audience hubs in navigation and contextual routes. This approval does not yet finalize Project & Resources content, exact sidebar grouping or page layout implementation.

| Homepage area | Approved working content |
|---|---|
| Introduction | Existing agreed wording about open-source Python library, calibration, predictive uncertainty, local explanations, compatible supervised ML models, and interfaces for prediction, explanation, visualization and integration. |
| Onboarding | Get Started only; no separate Quick Start homepage action. |
| Learning cards | CE: What & Why (motivation, research gaps, scientific contributions); How CE Works (theory, calibration and explanation methodology); CE Library Capabilities & Architecture (capabilities, implementation, technical interfaces); Using & Integrating CE (practical objectives, workflow integration). Preserve current four-card arrangement. |
| Project & Resources | Content pending a distinct review; include Pillar 4 entry and direct resource access, no final card/link inventory yet. |
| Commercial Services | Separate Grejna AB section, distinguish from open-source library and license. |

**STD-004 constraint:** Existing homepage is Tier 1 and STD-004 §5.2 explicitly requires a one-to-three-line pointer identifying mode-specific guarantees and naming/linking the internal RTD semantics page. User requests removal of the prominent standalone sentence; recommend retaining a less intrusive contextual mode-specific pointer rather than deleting the requirement entirely. Exact wording/placement remains unresolved; removal of all homepage pointer text would require an explicit standards exception and future maintainer review. No exception inferred, no STD-004 change. Keep canonical full semantics under Pillar 1, scoped interpretation in Get Started and Pillar 3, output-contract links in Pillar 2, limitations/open research in Pillar 4. Tier 2 and Tier 3 requirements remain unchanged.

**Project & Resources proposal (not approved):** Distinguish the Pillar 4 narrative and participation route (CE Evolution & Contribution, scientific/software journey, state, limitations, roadmap, research/software contribution, governance/community) from direct project-reference access. Preserve four existing resource-card slots but propose CE Evolution & Contribution, Citing CE (instead of duplicate Contribute shortcut), Glossary, GitHub Repository, plus license and release/changelog links. Retain Contributor Hub in sidebar and Pillar 4. Review whether publications/citation, license, releases, issues and support should be direct or contextual; retain plugin, replication, upgrade/migration routes under appropriate owning pillars, with access wherever useful. The recommendation is not authorization to remove existing links/URLs. Commercial services stays separate. Existing Project & Resources source was reviewed, including research/software journey, future directions, two hubs, governance/support, project resources and commercial link.

**Next gate:** Discuss and agree Project & Resources homepage content and resolve mode-specific pointer placement; confirm remaining sidebar/navigation details separately. No public page change or physical migration authorized here.

### P. Beta-only homepage semantics exception and contextual resource navigation

**User decision and PR review item:** User approves removal of the prominent standalone homepage semantics pointer for beta, including permission to omit the homepage pointer if a less intrusive contextual placement is not used. User asks that the STD-004 issue be retained in the log for a possible future PR. If the beta homepage omits the pointer entirely, explicitly record the deviation from STD-004 §5.2 and §7.2/§7.5 for this Tier 1 page; contextual links elsewhere do not by themselves satisfy the homepage requirement. Prefer a less intrusive compliant contextual placement if suitable. Before an official PR, either restore a short mode-specific internal RTD pointer on the homepage or obtain explicit maintainer approval for an exception/standard change. No official exception, change to STD-004, maintainer approval or compliance pass is implied. Preserve other Tier 1/2 requirements and canonical full semantics under Pillar 1, plus relevant scoped links/notes throughout the other pillars.

**Resource navigation requirement:** Ensure seamless contextual links and distinguish content ownership from shortcuts. The glossary is a shared documentation reference, not a topic owned by Pillar 4. The current `docs/glossary/index.md` provides a combined A–Z index and two categories, Scientific & Theoretical and Software & Technical, with MyST term links to definitions; respective content lives in `docs/glossary/science.md` and `docs/glossary/software.md`. Preserve the dual identity, A–Z, canonical definitions, aliases and author-review flags; audit terminology correctness and use existing term cross-references where appropriate. Add selective links at meaningful first use across the four pillars and links from short definitions to canonical scientific explanations, software/parameter references or applicable guides. Do not hyperlink every recurrence or duplicate full theory/API in glossary entries. Do not require the reader to return to the homepage.

**Placement proposal for user review:** Make Glossary a direct Core References sidebar entry (rather than a child of Pillar 4), accessible from all pillars and optionally a homepage shortcut within the broad Project & Resources section. Retain the existing four-card homepage arrangement with candidate cards: CE Evolution & Contribution (Pillar 4), Citing CE, Glossary and GitHub Repository, plus license/releases/changelog links. The homepage is a shortcut surface, not a content hierarchy. Canonical semantics in Pillar 1, capabilities/API in Pillar 2, practical workflow in Pillar 3, research/reproduction/citations and project development in Pillar 4, glossary and project source/license resources available across routes. Exact Project & Resources card inventory and sidebar labels remain pending user approval; preserve existing URLs and assess dependencies before moving or hiding redundant links.

### Q. User approval — homepage design and contextual references

**Decision:** User agreed to the proposed homepage design including Project & Resources and glossary placement and requested review of the sidebar alone next. Record the approved homepage working arrangement: preserve existing visual layout, title/search and introduction; single Get Started entry; four existing learning card slots (CE: What & Why, How CE Works, CE Library Capabilities & Architecture, Using & Integrating CE); Project & Resources four slots (CE Evolution & Contribution, Citing CE, Glossary, GitHub Repository), plus license and release/changelog links; separate Commercial Services. Remove redundant direct audience-link row and prominent standalone guarantees sentence in beta; retain audience access in sidebar, canonical resources and contextual links. The Section P beta-only STD-004 issue remains open for official PR review. Glossary is a cross-pillar shared reference, not owned by Pillar 4; homepage card is a shortcut. Keep scientific/software dual categories and A–Z with selective contextual links.

**Sidebar proposal for separate review:** Home; Start Here (Get Started, Practitioner Hub, Researcher Hub, Contributor Hub); Learn Calibrated Explanations (four routes above); Project & Resources (CE Evolution & Contribution, upgrade and migration access); Core References (Glossary, ML and Statistical Foundations, Tasks and Capabilities, Calibrated Interval Semantics, API Reference); Companion Projects (Plugins). Exact grouping and expansion structure remain for review, including whether upgrade/migration should be a child rather than a root route; keep existing destinations/aliases pending verification. Use the actual audience hubs before deep reference sections and one intended sidebar parent for each canonical topic where feasible. This map is a proposal, not implementation or inferred sidebar approval.

**Scope:** Homepage design approved as a revisable beta working design, no public page updates, layout implementation, file movement, official PR or standards compliance claim. Continue sidebar review before Get Started.

### R. Sidebar review — audience order and API reference ownership

**User-directed verification:** User requests verification of the proposed removal of an independent audience grouping, and a future PR confirmation log before upstream integration. Read current STD-004 §4.1 and §7.6. Both require getting-started and audience hubs before deep architecture, but do not mandate a heading named Explore by Audience or first-level sidebar nodes specifically. The proposed navigation removes the independent audience group, places Practitioner Hub in Pillar 3 and Researcher/Contributor Hubs in Pillar 4, and retains direct contextual shortcuts from Get Started. This preserves audience access, but does not by itself establish navigation-order compliance: links within Get Started may not satisfy how the official project interprets persistent navigation/page order. Mark as an open beta design exception candidate; before official PR validate actual rendered navigation and obtain maintainer confirmation, adjust early navigation if required, or seek explicit approved exception/standard change. No compliance or official exception inferred.

**Future PR confirmation register:** Maintain the existing migration log as the consolidated register. PR-CONF-01 concerns the homepage Tier 1 semantics pointer (Section P, beta-only omission approval; restore compliant contextual pointer or obtain maintainer-approved exception). PR-CONF-02 concerns audience hub ordering (this section). Both are OPEN and must be explicitly resolved before claiming STD-004 compliance for an upstream PR. No official PR preparation/submission initiated.

**API Reference source review:** `docs/api/index.md` is a reference entry point, with seven directly stored files (including index) in `docs/api/`: calibrated_explainer, exceptions, cli, plugins, serialization and visualization pages. It also exposes generated autosummary class/method reference, a foundations reference index, Quick API, Parameter Reference, Output Schema v1 and Errors & Validation. Its main explainer page documents public wrapper/runtime classes, input and prediction contracts, output shapes, explanation objects and reject-aware returns. Some references are physically stored outside `api/`; the sidebar title is not a storage map. The current content was inspected; runtime contract parity and historical/duplicate material require a later version-aware review.

**Recommendation for review:** Do not create a separate primary Shared Documentation Reference or Reference group solely because Diátaxis recognizes reference content. The approved homepage principal routes remain Get Started and the four pillars plus Project & Resources/Commercial Services. Make the API Reference a directly discoverable child of Pillar 2 (capabilities, architecture, public interface reference, configuration/extensions) and contextual link from capability explorer, tutorials and contributor guidance. Deliberately retain physical `docs/api/` path; no relocation. Keep Glossary as a shared cross-pillar reference with its approved homepage shortcut and accessible contextual links, not a subject owned by Pillar 4. Whether a distinct sidebar Glossary shortcut is retained or placed alongside homepage resources remains for exact sidebar review. No new reference landing page required. Exact sidebar layout and titles await user agreement; no public changes.

### S. User approval — sidebar mirrors homepage

**Decision:** User approved the revised sidebar and explicitly requires it to resemble the homepage. The overall user-facing root navigation and homepage working design are now approved, subject to future adjustments and the open STD-004 confirmation items. Sidebar headings and link labels mirror homepage groupings; child routes reveal depth rather than introduce alternative root taxonomies.

```text
Home
Get Started
Learn Calibrated Explanations
  CE: What & Why
  How CE Works
  CE Library Capabilities & Architecture
  Using & Integrating CE
Project & Resources
  CE Evolution & Contribution
  Citing CE
  Glossary & Terminology
  GitHub Repository (external)
Commercial Services
  Contact Grejna AB (external)
```

**Consistency decisions:** Homepage and sidebar use matching primary labels and order. The two scientific entry cards remain routes into Pillar 1. Pillar 4 remains in Project & Resources. Rename the approved homepage Glossary shortcut and sidebar entry consistently to Glossary & Terminology; preserve existing A–Z, scientific and software glossary pages, and link the existing version-specific terminology guide; distinguish short definitions, preferred terminology/aliases and technical API contracts. Keep API Reference as a directly discoverable Pillar 2 child, with contextual links elsewhere; retain physical `docs/api/`. No independent Reference or Explore by Audience root group. Primary hub routes: Practitioner Hub under Pillar 3, Researcher and Contributor Hubs under Pillar 4; direct Get Started contextual audience links. Plugins, workflows, upgrade/migration, calibrated interval semantics and other references remain accessible through their owning topics; existing paths and anchors preserved pending mapping. Commercial Services stays separate and external. Compact homepage license/release shortcuts need not add root sidebar entries; they remain available from project pages.

**Approval and standards:** This is the agreed working beta user-facing navigation, not a rendered sidebar, implementation, official standards exception or proof of compliance. PR-CONF-01 and PR-CONF-02 remain OPEN; verify/resolve before upstream integration. Further child-page trees, exact layouts, responsive behaviour, technical source hierarchy and dependencies are reviewed separately. Next stage: exact Get Started layout and content.

### T. Get Started review — software overview and objective-based exploration

**User-directed adjustment:** Section 4 should show different options for exploring and using CE, with no direct audience-hub links. This supersedes earlier planned direct Get Started shortcuts to Practitioner, Researcher and Contributor Hubs (including Sections R/S). Keep the hubs available through Pillar 3 (Practitioner) and Pillar 4 (Researcher/Contributor) and relevant contextual routes there. This is a material refinement of the proposed navigation order; PR-CONF-02 remains OPEN. With neither an independent early sidebar audience group nor direct Get Started audience-hub shortcuts, early access cannot be claimed to meet STD-004 §4.1/§7.6. Before upstream integration, verify actual reader routes and restore compliant early hub links/order or seek explicit maintainer-approved exception. No official standard change or compliance claim.

**Section 3 — CE Software Overview (proposal for review):** Distinguish Section 2's conceptual ML/CE workflow from Section 3's new-user functional view of the library, then link to Pillar 2 for detailed architecture/capability explorer/API. Use five concise areas: (1) model interaction/public interfaces (compatible estimator, wrapping or delegated fit), (2) calibrated functionality (core prediction/explanation and supported optional capabilities at summary level), (3) result access and visualization, (4) integration and persistence/structured outputs, (5) configuration and extensibility/plugins. Do not reproduce the full workflow or interactive explorer, class signatures, internal component diagrams or technical contracts here.

**Section 4 — Explore and Use CE (proposal for review):** Objective-oriented parallel options: (1) follow a no-code worked example, (2) explore browser-based interactive examples including Expert Hub and qualified Decision Lab companion experience, (3) use CE in Python via install or already-installed path and guided examples, (4) apply CE to own data/compatible model or integrate/evaluate within an existing workflow. Link to the corresponding Pillar 3 canonical tutorials, how-to or companion routes. These are independent choices, not mandatory ordered steps. Use a brief companion qualification where appropriate and maintain mode-specific semantics pointer in Get Started. No direct hub links, no duplicated tutorial content; retain existing URLs and legacy anchors during later implementation.

**Status:** Sections 3 and 4 content/layout proposals are not yet approved; no change to Sections 1/2 approval or actual public source. Overall homepage/sidebar design remains approved except refinement of early audience access recorded above. Further review required before Get Started stage approval.

### U. User approval — Get Started Section 3 and transition to software pillar

**Decision:** Get Started Section 3 (CE Software Overview) is complete at the design level. Retain the five conceptual functional areas in Section T as a brief newcomer orientation, with a clear contextual link to **CE Library Capabilities & Architecture** for full explanation. Do not copy the detailed capability map, internal architecture, API contracts or extension mechanics into Get Started. Section 2 remains the workflow view; Section 3 is the software view. This is approval of Section 3 only; Section 4 remains proposed for review and the full Get Started stage is not yet closed.

**Next review — Pillar 2 entry page (working proposal, not approved):** use progressive disclosure: (1) library scope, supported capabilities and interactive capability map (core/optional/supporting functions, grouped in the five conceptual areas); (2) public lifecycle and interfaces (model preparation, separate calibration and prediction/explanation requests); (3) architecture and component responsibilities (link existing six architectural views); (4) results and software contracts (objects, plotting, serialization, persistence, API and schema reference); (5) configuration and extension points (supported plugins and technical contracts). Link practical implementation and integration tasks to Pillar 3 and contribution/development procedures to Pillar 4; link scientific methods and semantic qualifications to Pillar 1. Keep the existing software overview, versions, architecture, reference pages and anchors as migration inputs. Exact page tree, labels, layout and source ownership still require user review. No implementation or reviewer closure is inferred.

### V. User correction — remove Get Started Section 3 and consolidate in Pillar 2

**Controlling decision (supersedes Section U and the five-area Get Started proposal in Section T):** Remove the standalone CE Software Overview section from Get Started altogether. Consolidate its five functional areas and all associated software details in **CE Library Capabilities & Architecture** (Pillar 2), with progressive disclosure from capability overview to technical detail. Get Started contains three sections: (1) What does CE provide? (2) What CE adds to a machine-learning workflow; (3) Explore and Use CE (formerly Section 4, detailed layout still for review). Section 2 retains the introductory workflow, including the approved static figure, task/mode distinction and concise core/optional operations as necessary for understanding the workflow. A contextual link from Section 2 leads to Pillar 2 for the software capabilities and architecture; do not retain a separate overview heading, cards or duplicate capability map. Preserve legacy anchors/URL compatibility at implementation. No direct audience-hub links. Homepage, sidebar, Pillar 2 ownership and open PR-CONF-01/02 are unchanged. This corrects the earlier interpretation of the user's instruction; no public documentation edits have occurred in this design review.

### W. User approval — three high-level Get Started exploration routes

**Controlling decision:** User approved the three routes below and requested only high-level details on Get Started, with contextual links to the relevant pillar where necessary. This supersedes the earlier two- and four-option sketches and completes the Get Started user-facing design checkpoint (implementation and verification still pending).

| Card | Concise reader-facing purpose | Canonical destination in Pillar 3 — Using & Integrating CE |
|---|---|---|
| Try CE without installation | Explore what CE provides through worked examples and interactive demonstrations. | Worked examples, browser demonstrations (Expert Hub and separately qualified Decision Lab companion), result interpretation. |
| Learn to install and use CE | Set up the Python library and learn its capabilities through guided, runnable tutorials. | Installation/verification, first explanation, task-specific tutorials, supported optional capability tutorials. |
| Adopt and integrate CE | Build on existing experience with ML, explainable AI or uncertainty quantification to incorporate CE into an existing or new workflow. | Transition from existing approaches (existing Coming from SHAP or LIME page; proposed calibration/conformal transition guidance subject to content audit), select capabilities, own-data implementation, evaluation and practical integration. |

Present all three as independent choices, using the existing card layout style, not mandatory steps or audience categories. Keep card text concise; do not render the detailed navigation trees, tutorials, API details, or scientific comparisons on Get Started. Link to the corresponding canonical practical route within Pillar 3; contextual links to Pillar 1 for method comparisons and mode-specific semantics, Pillar 2 for software capabilities/interfaces/architecture, and Pillar 4 only where project evolution or contribution is relevant. Retain the required Get Started mode-specific semantics pointer and companion-tool qualification at the appropriate location. No direct Practitioner, Researcher or Contributor Hub links in Get Started. Preserve existing URLs and legacy anchors during implementation.

**Approved page structure:** (1) What does CE provide? (2) What CE adds to a machine-learning workflow (approved static workflow figure, supported task/mode distinction, high-level core/optional operations, contextual Pillar 2 link) (3) Explore and Use CE (three cards above). Remove standalone CE Software Overview and redundant Further reading list; redistribute useful links contextually rather than deleting useful material. Pillar 2 owns the former software overview. Pillar 3 owns the detailed practical navigation, which remains to be reviewed; proposed transition pages are not yet approved as new files or assumed to exist. PR-CONF-01 and PR-CONF-02 remain OPEN.

### X. User approval — Pillar 1 scientific navigation hierarchy

**Decision:** User approved the proposed Pillar 1 logical hierarchy. Keep two complementary homepage/entry routes, **CE: What & Why** and **How CE Works**, within one Scientific Foundations pillar. This approval concerns the logical navigation and thematic scope, not the exact individual page layouts, physical file organization or scientific validation.

- CE: What & Why: motivation/problem formulation and research gaps; scientific contributions and conceptual realization in CE; scope/applicability; comparison with related methods.
- How CE Works: theoretical foundations; CE methodology/workflow; calibration methods (Venn–Abers, conformal predictive systems, probabilistic regression); factual and alternative explanation methodology; advanced scientific methods (conditional calibration, difficulty normalization, guarding, rejection, conjunctions and filtering where applicable); statistical properties (assumptions, mode-specific guarantees, limitations and non-guarantees).
- Maintain progressive depth, direct entry into either route, and canonical scientific semantics at the existing calibrated interval semantics page. Figures: existing canonical scientific workflow and three-output-types figure remain as agreed in Section N; output-reading figure belongs to practical guidance. Separate scientific research evidence from project evolution/replication (Pillar 4); implementation and API belong to Pillar 2, procedural guides/interpretation tasks to Pillar 3. Preserve links to canonical content rather than duplicate it.
- Reconcile existing Why CE, ML essentials, CE workflow, calibration methods, alternatives, comparison, concepts and theory/literature pages. Shared Foundations should no longer function as parallel primary navigation; classify its content by actual purpose, preserve URLs/anchors and decide physical moves only during technical architecture review. No claims of new guarantees or closure of author/reviewer questions.

**Next review:** exact CE: What & Why entry-page content and visual layout, then How CE Works. No public page changes, assets, technical folder moves, runtime changes or RTD deployment.

### Y. User approval — CE: What & Why entry-page layout

**Decision:** User approved the conceptual scientific entry page, with four main content sections, brief introductory definition and contextual onward routes:

1. Motivation and research gaps: use three compact conceptual cards (prediction reliability, predictive uncertainty, explainability); distinguish scientific problem formulation from Get Started orientation.
2. Scientific contributions: concise contribution-to-observable-output mapping for calibration and uncertainty, factual and alternative explanation construction, and supported advanced methods; separate scientific principles from software internals and empirical evidence. Link deeper methodology and original research.
3. Scope and applicability: concise table distinguishing binary classification, multiclass classification, interval regression and probabilistic regression by question. Link the software capability map for version-specific support; keep scientific assumptions and guarantee qualifications in the canonical semantics source.
4. Relationship to other methods: high-level relationship to SHAP, LIME, counterfactual explanations, probability calibration and conformal prediction; link the canonical comparison rather than reproduce it. No performance-ranking or novelty claim without supporting evidence.

Finish with contextual onward links to How CE Works and CE Library Capabilities & Architecture, and a concise Tier 1 internal mode-specific semantics pointer. Do not copy the Get Started workflow figure, interactive capability explorer, derivations, API details, or full comparison tables into this page. No independent audience links. Preserve existing layout style and legacy anchors/URLs during implementation; verify claims against cited research and release-specific behavior and preserve author-review qualifications.

**Status:** Entry-page design approved; exact final wording, rendered accessibility, citations and source implementation still to be verified. Next review How CE Works entry-page layout. No public page changes, assets, technical folder moves, runtime changes or RTD deployment.

### Z. User approval — How CE Works entry-page layout

**Decision:** User approved the scientific methodology entry-page layout and completes the Pillar 1 user-facing entry design checkpoint. Use six progressively ordered content sections:

1. Theoretical foundations: machine-learning foundations and statistical foundations (including calibration, predictive uncertainty, probability distributions and exchangeability).
2. CE methodology and workflow: conceptual role of compatible model, separate held-out labelled calibration data, mode-specific prediction and independently requested explanation operations. Use the existing canonical scientific workflow figure; the simplified chat diagram was only a layout preview, not a replacement asset or new execution graph.
3. Calibration methods: concise comparison of classification (Venn–Abers), interval regression (CPS), probabilistic regression (CPS plus Venn–Abers); link deeper mathematical constructions.
4. Explanation methodology: factual conditions, weights and uncertainty ranges; alternative conditions, calibrated predictions and associated uncertainty. No equivalence to causal effects or feature-level formal coverage.
5. Advanced scientific methods: conditional calibration/difficulty normalization, guarding/rejection, conjunctions/filtering where supported. Verify scientific scope and version-specific eligibility; do not imply common guarantees or mandatory execution.
6. Statistical properties and limitations: link the canonical calibrated interval semantics source and retain explicit mode-specific assumptions, guarantees, non-guarantees and outstanding author-review qualifications.

Finish with contextual links to Pillar 2 for software realization and Pillar 3 for practical use. Detailed notation, derivations, worked mathematical examples, research evidence and references belong to deeper pages. Retain the approved figure allocation: Get Started uses ce-adds-to-workflow; scientific methodology uses ce-in-ml-workflow; semantics uses ce-output-types; interactive capability explorer belongs to Pillar 2; output-reading/plot examples belong to Pillar 3. Preserve existing URLs/anchors and accessible static figures.

**Status:** Both Pillar 1 entry-page designs approved (Sections X–Z). No scientific reviewer closure, final claim verification, rendered-page acceptance or physical migration implied. Next gate: Pillar 2 CE Library Capabilities & Architecture, starting with capability map and logical entry hierarchy. No public page changes, assets, technical folder moves, runtime changes or RTD deployment.

### AA. User approval — lifecycle-based functional implementation and cross-pillar reconciliation

**Decision:** Adopt the lifecycle-based Pillar 2 organization as controlling design: Library Overview (including capability/interface explorer), CE Functional Implementation, Software Architecture, Configuration & Extensibility, API Reference. Explain each lifecycle stage through scientific principle (brief contextual link to Pillar 1), implementation mechanism, core capability, eligible optional capabilities, public class/method/configuration, inputs/outputs, version-specific limits and contextual links to architecture/reference and Pillar 3 practical guides. Use short implementation-oriented code fragments, not replicated runnable tutorials. Stages: model/data preparation and delegated fit or wrapping a fitted estimator; calibration; independently requested prediction and explanation; explanation refinement; result access/visualization; output handling/persistence. Interpretation, evaluation and application decisions remain user/application activities. Do not depict optional functions as mandatory stages.

**Figure refinement:** Retain approved interactive capability explorer, augment selected detail with concrete public method/component/output, prerequisites and optional eligibility. Retain the existing public lifecycle, ownership, ordinary inference, reject, plugin/configuration and optional/downstream views. Candidate new API/result relationship figure and any implementation-flow subfigures must answer distinct technical questions and be checked against current code; no duplicate workflow figures or automatic execution claims. Figure messages/placement approved as working direction; exact render, asset creation and verified API combinations remain pending.

| Capability perspective | Canonical ownership |
|---|---|
| Scientific motivation, mathematical construction, assumptions and interpretation of statistical quantities | Pillar 1 |
| Realization of theory as software algorithms and lifecycle operations; exact supported interfaces, runtime/objects and configuration | Pillar 2 |
| Runnable examples, task-based workflows, interpretation in context, empirical evaluation and actual application integration | Pillar 3 |
| Research/software development journey, open questions, extension development, testing and contribution processes | Pillar 4 |

For example, factual rule methodology and weights belong to Pillar 1; CE's feature partitions, substitution, calibrated internal evaluations, rule construction and returned objects belong to Pillar 2; generating and interpreting those results for a task belongs to Pillar 3; research or code improvements belong to Pillar 4. Keep mathematical formulas in science unless a minimal contextual equation is needed to explain code behavior. Verify current implementations against source and tests; preserve author-review qualifications and do not infer formal feature-level guarantees or causality. Extension contracts belong to Pillar 2, using supported plugins to Pillar 3, developing/testing/contributing extensions to Pillar 4. Retain distinct canonical owners and link at point of need.

**Get Started impact review:** The existing beta public source at commit ae3d8cb43cd910af584125fa2c5ea69c1a5a325e still contains the legacy software overview, two-route Explore CE block and Further reading list; their replacement/removal was already approved in Sections V/W, not yet implemented. No additional section or new card is needed. Keep the approved three-section design. In Section 1 link to What & Why for scientific motivation rather than repeat it. In Section 2 align the approved static workflow and short operations summary with the lifecycle: prepare data/model, calibrate, then independently request prediction and/or explanation; briefly distinguish optional operations from core ones (including conditional calibration/difficulty normalization, guarding/rejection, conjunctions/filtering only where supported), and optionally inspect/visualize results without implying automatic processing. User handles separate training/calibration/evaluation data, interpretation and decisions. Retain supported task/mode distinction and concise canonical semantics pointer. Add contextual links to How CE Works for theory and CE Functional Implementation/capability explorer for software realization; do not duplicate API methods, implementation steps or the interactive map on Get Started. Section 3 preserves exactly three approved high-level routes to Pillar 3, with no direct audience hub links. Preserve old URLs/anchors and reconcile contextual links at implementation. Homepage/root sidebar remain unchanged. No new homepage scientific-pointer or audience-order exception; PR-CONF-01/02 remain OPEN.

**Status:** Cross-pillar content ownership and lifecycle direction approved. Pillar 2 detailed entry layout and per-page hierarchy, verified source/API details and physical migration remain to be reviewed. No public page changes, assets, runtime changes, RTD deployment or official PR.

### AB. User approval — Pillar 2 entry map and deeper lifecycle documentation

**Decision:** User confirmed that the lifecycle-based functional implementation is the backbone of Pillar 2, not merely an interactive figure, and requested saving it. Retain the entry-page design (intro, one interactive capability/interface map with mode and model preparation selection, four onward cards for Functional Implementation, Software Architecture, Configuration & Extensibility, API Reference, version/compatibility and mode-specific semantics links). Sidebar uses equivalent hierarchy, with Library Overview & Capabilities as the map destination. This confirms design direction, not rendered UI, exact assets or source validation.

**Three levels:** (1) high-level interactive capability/lifecycle entry and navigation; (2) detailed Functional Implementation pages mapping scientific principle → implementation mechanism → illustrative figure → components → core/eligible optional capabilities → public interfaces → input/output and limits → contextual deeper links; (3) technical architecture, configuration and API reference for exact internals/signatures/contracts. No simplification of level 2 into a collection of API calls. Shared explanation mechanism precedes factual/alternative-specific details; the documented single-feature factual example (discretization/feature condition, representative substitution, calibrated evaluation, weight and associated range, explanation object) sets the intended level, subject to source/version verification. Do not equate illustrative calculation with all rule configurations.

**Logical route:** Library Overview & Capabilities / Interactive Capability & Lifecycle Map; Functional Implementation → Model and Data Preparation, Calibration, Prediction, Explanation (shared mechanisms, factual, alternative), Result Inspection and Refinement, Output Handling and Integration Interfaces; Software Architecture; Configuration & Extensibility; API Reference. Final grouping of physical pages and exact anchors remains pending. Preserve approved static and interactive figure strategy, independently requested prediction/explanation, optional eligibility and user-owned interpretation/evaluation/application decisions. Contextual links to Pillars 1, 3 and 4 maintain the agreed ownership boundaries.

**Next review:** detailed Functional Implementation page designs beginning with Model and Data Preparation. No public page changes, assets, runtime, RTD deployment or official PR.

### AC. User approval — Model and Data Preparation page and terminology corrections

**Decision:** User approved the Model and Data Preparation functional page, requesting correctness and consistent terminology. Preserve its conceptual-to-software structure: data roles, model compatibility, two preparation routes, public wrapper, preprocessing/feature representation, inputs and outputs, onward calibration. Apply terminology consistently across pillars, figures, API examples and glossaries: **proper training set** (the labelled data used to fit the predictive model and its recommended preprocessing; first use may explain "training data"), **calibration set** (separate held-out labelled data in the recommended workflow), **independent test set** (labelled evaluation data), **query instances** (feature rows submitted for prediction/explanation; not a fourth mandatory disjoint dataset), **predictive model (learner/estimator)** (use model in prose, learner for actual parameter), **fitted model** vs **calibrated explainer/runtime** (distinct states), **wrapper** for WrapCalibratedExplainer. Use X_train/y_train (proper training), X_cal/y_cal, X_test/y_test, X_query consistently in illustrative snippets unless actual documented signature is being quoted. Use exact public identifiers, not invented method names.

**Source review at beta commit 3ed853a2e02ac410be7625c63eb0533b2f27678a (static inspection, not runtime test or release-tag verification):** inspected core/wrap_explainer.py (__init__, from_config, fit, calibrate), core/calibrated_explainer.py (__init__), core/validation.py (validate_model), api/config.py (ExplainerConfig), scientific/software glossaries, and existing API/pipeline/own-data/architecture docs. Confirmed wrapper accepts learner, checks fitted state, delegates fit to underlying learner and returns the wrapper; for an already fitted compatible model no extra fit is required. Standard new wrapper around a raw estimator is not yet calibrated; the wrapper also has an advanced constructor branch accepting an existing CalibratedExplainer, which is not the standard preparation route. Compatibility: underlying model must expose predict, classifier additionally predict_proba; fitting through wrapper requires fit; directly wrapped model must accept two-dimensional array input with stable feature order. Explain fit and calibration separately; direct CalibratedExplainer(fitted_model, X_cal, y_cal, mode="classification") is an advanced calibration-entry interface, not a mere model-preparation step; link it forward to Calibration rather than implying it only prepares the model.

**Preprocessing correction:** Recommend fitting preprocessing on the proper training set and applying consistent transformations thereafter. Do not claim CE always enforces this automatically: inspected calibrate contains a branch that fits an unfitted configured preprocessor on calibration data. Flag this as an implementation behavior requiring targeted review/testing and clarification before final guidance; recommend the documented proper-training route rather than calibration-time fitting. ExplainerConfig(model=..., preprocessor=...) and WrapCalibratedExplainer.from_config(config) are confirmed; categorical metadata during calibration describes feature indices/labels and is not estimator encoding. Keep advanced OOB calibration separate from standard held-out-data guidance; source exposes oob with different prerequisites and limitations, not a general exception to promise; review affected versions, known issues and semantics at the calibration gate. No new scientific guarantees.

**Approved page structure:** Data Roles and Requirements; Compatible Predictive Models; Model Wrapping and Training (delegated fit or fitted model reuse); Preprocessing and Feature Representation; Public Interfaces and Configuration; Prepare for Calibration. Two preparation routes illustrated; result is fitted wrapper ready for calibration in ordinary lifecycle. Contextual links to scientific data roles, next calibration stage and practical pipeline guide. No duplicate tutorial or extra physical files committed. Keep corrections consistent with glossary and Get Started; no layout change.

**Next review:** Calibration. Source-level facts above are checked statically, not a claim that all examples ran or all version-specific combinations were validated. No public page changes, assets, runtime changes, RTD deployment or official PR.

### AD. User requirement — adopt authoritative official CE terminology across all documentation

**Controlling requirement:** User requires terminology consistent with official CE documentation (official RTD and the corresponding official GitHub documentation source) in all four pillars, homepage, Get Started, navigation, figures, examples, API references and glossary. Official terminology pages and accepted ADRs are authoritative for naming; exact class, method, parameter and result identifiers are governed by the documented release's source/API contracts. Use explicit version context if RTD/source versions differ; flag a conflict or ambiguous term for maintainer review, rather than invent or silently change an official technical term. Generic plain-language descriptions and explanatory aliases are allowed where useful, but not new formal terminology without justification and approval. Apply this review to every subsequent page and the final terminology audit.

**Correction to Section AC:** Do not adopt “query instances” as a preferred formal term. At official main commit c0e336558687d81cee6e24237a1248c4fbaddb28, all 121 docs/ Markdown/RST files were inspected: the exact phrase “query instance(s)” was absent; “test instance(s)” and “new instance(s)” were present; Quick API and Alternatives examples use X_query. Use "new instances" or descriptive "instances to predict or explain" for general prose, "test instances" for instances from the test set; retain X_query where appropriate in illustrative code and exact API parameter names in reference. A query is not a mandatory separate fourth dataset. Proper training set/split, held-out calibration set/split and test set remain appropriate; independent describes the evaluation separation rather than a new formal term.

**Official explicit nomenclature:** Official [Terminology Standardization](https://github.com/Moffran/calibrated_explanations/blob/c0e336558687d81cee6e24237a1248c4fbaddb28/docs/foundations/concepts/terminology.md), [Terminology: thresholded vs probabilistic regression](https://github.com/Moffran/calibrated_explanations/blob/c0e336558687d81cee6e24237a1248c4fbaddb28/docs/foundations/concepts/terminology_thresholded_vs_probabilistic_regression.md) and ADR-021 specify **probabilistic regression** as the canonical user-facing term and allow **thresholded regression** for the implementation mechanism; never describe them as separate modes. Preserve exact public threshold-related parameters/methods. Check each release's actual API behavior separately from naming. This is a terminology control, not new scientific or software claims.

**Acceptance check:** compare changed headings, prose, tables, figure labels/alt text, glossary, code and references against official terminology sources and relevant version-specific API; record proposed deviations or ambiguities for review before official integration. Current check used official GitHub main source, not a live RTD version verification. No public page changes, assets, runtime changes, RTD deployment or official PR.

### AE. User approval — Calibration page and newcomer-readable Pillar 2

**Decision:** User approved the Calibration functional implementation page and requires all of Pillar 2 to be easily read and understood by a reader new to CE. Technical depth must increase progressively, not presume familiarity with CE source code or statistical terminology.

**Approved calibration page:** Purpose and scientific context (brief link to Pillar 1); implementation flow (fitted model and held-out labelled calibration set → public wrapper call → validation/configuration → calibrated runtime); built-in methods (classification Venn–Abers; interval regression CPS via IntervalRegressor; probabilistic regression CPS event scoring and Venn–Abers); core public call calibrate(X_cal, y_cal), returned wrapper/runtime; optional conditional (Mondrian) calibration (bins or stored categorizer mc) and difficulty estimation/normalization where supported; separate advanced calibration path (OOB) and recalibration/state handling; onward Prediction/Explanation and contextual scientific/API/practical references. Distinguish underlying software classification/regression selection from the two regression prediction questions, and standard built-in calibration from configurable plugins. Use official terminology (Section AD), precise input/output semantics and avoid implying all options apply simultaneously. The internal class names and call were inspected statically at beta commit 02009ee2b2bdae78c0bea6493b9c4950f87d6523. Exact threshold calibration initialization timing, optional combinations, calibration-time preprocessing finding, OOB issues/version restrictions and statistical claims remain verification items; no runtime validation or new guarantees.

**Newcomer-readability requirement across all Pillar 2 pages:** Start with a short plain-language statement of purpose and why a capability is needed, explain the minimum prerequisites and define CE-specific terms on first use (link glossary/official terms), use a small illustrative example or purposeful diagram and a minimal public call with inputs/outputs before introducing internal modules and advanced conditions. Separate the recommended public workflow from advanced/direct/internal interfaces; present optional capabilities after core behavior with clear eligibility and consequences. Move detailed signatures, private implementation specifics, mathematical derivations and extended runnable tutorials to canonical reference/architecture, Pillar 1 and Pillar 3 respectively; link at point of need. Keep useful technical detail reachable through progressive disclosure, do not remove it. Use concise academic language, descriptive headings, consistent terminology and figures, accessible text alternatives and optional deeper sections; reader must be able to follow the core path without prior study of every pillar. Verify through newcomer review: can identify capability, purpose, required model/data, public call, output and where to go next; this is a design/acceptance criterion, not a passed usability test. Apply also to previously approved Model and Data Preparation and all subsequent lifecycle pages without changing their approved navigation.

**Next review:** Prediction. No public page changes, assets, runtime changes, RTD deployment or official PR.

### AF. User refinement — explain result generation and brief output interpretation in Pillar 2

**Controlling requirement:** In each Pillar 2 functional implementation page, a newcomer should understand how the library generates the result, not simply which call is available. Briefly relate the relevant scientific principle to the canonical Pillar 1 explanation, then focus on software realization: inputs and prerequisites, public method, major implementation steps/components, returned type/shape/fields and a small representative output with a brief explanation of what it means. Explain optional capabilities in terms of how they change the generation process, output or contract, where supported. For lifecycle operations not producing predictions/explanations (fit, calibrate, serialization), show the resulting software object/state or artifact and how to recognize it. Keep examples minimal and illustrative, not duplicated full runnable tutorials; label hypothetical values as illustrative or cite verified captured output/version and preserve exact API identifiers. Prefer a purposeful figure when it clarifies generation.

**Boundary:** Brief output interpretation in Pillar 2 is necessary to understand the software contract, e.g. identify the predicted class versus probability being explained, units of a prediction interval, an explanation weight vs a scenario prediction, and output changes under rejection. Link to Pillar 1 canonical semantics for scientific meaning, assumptions, guarantees/non-guarantees and derivations; link to Pillar 3 Using & Integrating CE for extended result-reading, visual plots, runnable examples, evaluation and application-specific decision interpretation. No causal or feature-level guarantee inference; distinguish model output, statistical claims, and decision/action. Pillar 4 owns research/software improvements. Maintain official terminology (AD) and newcomer-readable progressive disclosure (AE) for all lifecycle pages, including already approved preparation/calibration. No primary navigation or Get Started design change.

**Acceptance:** A newcomer can explain what CE computes, how it is produced at an appropriate software level, which interface is used, what the returned result means at a basic level, and where to learn more; test remains pending. Next gate: Prediction. No public page changes, assets, runtime changes, RTD deployment or official PR.

### AG. User general approval — complete capability inventory and newcomer quality controls

**Decision:** User generally approved organizing all core, optional and supporting software capabilities by lifecycle stage, with cross-cutting advanced/runtime capabilities and one canonical version-specific capability inventory driving the entry explorer. Approval is of organizational principle, not confirmation that the proposed list is exhaustive or each optional behavior/combination is verified. Individual capability names follow official CE terminology (AD); category labels are documentation organization, not new CE API taxonomy. Preserve Sections AA–AF.

**Organization:** Introduce model/data preparation and standard calibration first; after calibration independently request prediction or explanation; inspect/refine/visualize returned results as needed; handle output/serialization/persistence explicitly. Use optional capabilities where they actually affect a stage: conditional calibration, difficulty estimation, recalibration and separately qualified OOB; rejection at supported prediction/explanation paths; guarding, FAST and supported multiclass options at explanation; conjunctions and supported ensured/super/semi/counter filtering/ranking at result refinement. Supporting visualization, PlotSpec, narratives, serialization, validation and persistence have their own result interfaces. Cross-cutting configuration, trusted plugins, cache/parallel execution, feature filtering, logging and telemetry are not sequential steps or necessarily universally available. Verify status, interface, prerequisites and compatibility against the documented release. Reject-aware return type must be checked per entry point; no single generic envelope claim.

**Canonical inventory:** Reconcile existing docs/tasks/capabilities.md, task guides, API and parameter references, public wrapper/direct/container interfaces, plugin catalog and architecture. Inventory each capability with official name, owning stage, category/status, applicable model/task/mode/release, prerequisites/configuration, public interface, implementation path, result/contract, limitation and canonical scientific/software/practical links; preserve source/test or accepted standard evidence. Derive interactive map and summary views from one maintained source rather than competing lists. Do not label the inventory complete until verified; include all relevant public capabilities and distinguish historical, experimental, private and independently versioned extension interfaces. Keep exact physical schema/source design for technical architecture stage.

**Required page quality and newcomer acceptance checks:** (1) logical flow: orient, state prerequisites, explain ordinary operation, show how software generates a result and what it returns, then optional variants and contextual next links; distinguish execution dependencies and optional invocation; (2) readability: short academic plain-language explanations, official first-use terminology with glossary links, scannable headings, purposeful figures with alternative text, minimal code fragments, advanced details progressively disclosed; (3) correctness: verify class/method names, signatures, state and return types, supported modes, compatibility, release status and scientific assumptions using source/tests and accepted ADRs; label illustrative numbers, preserve author/ reviewer qualifications; (4) clarity: distinguish feature rules/weights/scenario outputs, prediction vs explanation, software state/result vs statistical guarantee, user decision/interpretation vs CE computation; (5) navigation: each route usable independently with contextual canonical links, no duplicated full derivations/tutorials or unrelated links. Evaluate with newcomer tasks: identify purpose, input, call, generation, result and next step. These are acceptance requirements, not a passed usability or comprehensive verification claim.

**Existing approved pages:** apply the same controls to Model and Data Preparation and Calibration and the upcoming functional stages, without changing homepage, Get Started or root sidebar. Next gate: Prediction page. No public page changes, assets, runtime changes, RTD deployment or official PR.

### AH. User approval — Prediction functional implementation and continued quality requirements

**Decision:** User approved progression from Prediction and reaffirmed that the same requirements apply to all subsequent pages (official terminology, logical flow, newcomer readability, correctness, clarity, coverage, software result generation and brief interpretation). Retain Prediction page structure: purpose; choose interface by mode; ordinary implementation path; outputs and dimensions; optional behavior; contextual onward links.

**Content:** Standard calibrated calls with rejection disabled: classification class labels via predict, binary/multiclass probabilities via predict_proba, interval regression via predict with requested low_high_percentiles, probabilistic regression via predict_proba with threshold event. uq_interval=True requests mode-specific endpoints; standard binary/event output (n,2) and endpoint (n,), multiclass (n,k) and endpoint (n,k), interval regression (n,) and endpoint (n,); verify exact version/normalization and selected class contract. Explain predicted label vs probability, interval target units vs probability bounds, and event definition. Show minimal illustrative or verified captured results, not full tutorial. Keep statistical guarantees/author-review qualifications in Pillar 1 and practical interpretation/evaluation in Pillar 3.

**Realization:** Public wrapper checks state, applies configured preprocessing, resolves conditional categories/validates input and delegates calibrated calls to runtime; ordinary PredictionOrchestrator/active interval implementation (VennAbers or IntervalRegressor for built-in paths, plugin selection can differ) produces prediction output. Prediction and explanation are independently requested; reuse internal calibrated evaluation concept for explanation generation. Optional settings: conditional calibration labels and difficulty estimation where supported; explicit uncalibrated baseline with calibrated=False; reject_policy with canonical NONE, FLAG, ONLY_REJECTED, ONLY_ACCEPTED, with reject decision distinguished from policy-specific payload and application action. Reject-aware prediction typically returns RejectResult, with strict v2 contract where explicitly supported; inspect actual version-specific return fields and do not assume one envelope for explanations. No automatic rendering or export. Uncalibrated wrapper fallback may return underlying model predictions with warning (and degenerate endpoints in some paths); never present that as valid calibrated uncertainty. Static source reviewed at e9b250ff4bac65e44221a37a2e679bc98bfddf83; all combinations, release alignment and runtime/reviewer checks still pending.

**Figure/layout:** mode-to-interface/output explorer with ordinary execution diagram, optional reject pathway linked separately; preserve official nomenclature, accessible static/text alternative and illustrative-data qualification. No duplicate tutorial or scientific guarantee statements. Next gate: Explanation shared mechanisms, factual/alternative methods, eligible optional methods, result interpretation. No public page changes, assets, runtime changes, RTD deployment or official PR.

### AI. User approval — Explanation functional implementation and official CE cross-check

**Decision:** User approved the Explanation page design and requested comparison with official CE documentation. Retain the shared ordinary explanation mechanism first (original calibrated prediction, feature conditions/discretization, representative substitutions, calibrated evaluations, rule construction), then factual and alternative-specific implementation and minimal public calls, return types/brief interpretation, mode-specific quantity explained and eligible optional variants. The shared abstraction is not a claim that factual/alternative/guarded/FAST use identical partitions, candidate selection or mathematical computations. Explanation requests are independent of separate public prediction calls. Explain the distinction between factual weight and alternative scenario prediction. Result inspection/refinement/conjunctions/ensured and other filtering/ranking belong in the next stage; full plotting and practical interpretation link to Pillar 3.

**Official cross-check (GitHub main c0e336558687d81cee6e24237a1248c4fbaddb28):** API Calibrated Explainer reference confirms explain_factual, CalibratedExplanations, FactualExplanation and AlternativeExplanation; Alternatives concept guide confirms explore_alternatives and threshold argument; Explanation Structures covers discretization, rules and weight/range data; Classification quickstart confirms multi_labels_enabled for classification; Guarded Explanations confirms GuardedOptions and representative/candidate limitations; Plugins identifies FAST as in-tree opt-in; Reject Policy guide describes entrypoint-specific reject-aware explanation collections; Calibrated Interval Semantics defines mode-specific explanation-envelope limits and non-guarantees. Thus general organization and terminology align with official sources. The official API describes AlternativeExplanation as often called a counterfactual explanation and may imply a different prediction; retain official name "alternative explanation" and clarify in beta that these are model-response scenarios that may reinforce, oppose or change a prediction, not necessarily causal/actionable or an optimized minimal flip. Do not copy ambiguous phrasing merely for terminology alignment.

**Evidence boundary:** Detailed shared-mechanism presentation and numeric benign-probability worked example (0.286 original, 0.476 substituted, weight -0.190; alternative range 0.333–0.600) are from the beta's CE workflow, not claimed to be an existing official RTD example. Label as documented beta example and verify data/version/output against source/tests before publication. Source inspection at beta 53d17c6f44e7ad4417adba4ace5f8b83ae4ff6c8 confirmed wrapper names, multi_labels_enabled, interval_summary, orchestrator/discretizer and explanation classes. Interval-summary eligibility, FAST/guarded/reject combinations, categorical alternative affected-version behavior and precise weight/range computation still require focused source/test review. No new statistical claims or reviewer closure; no live official RTD version verification. Preserve official terminology and newcomer quality controls (AD–AG).

**Next review:** Result Inspection and Refinement. No public page changes, assets, runtime changes, RTD deployment or official PR.

## AJ. User approval — Result inspection and refinement; cross-pillar notebook-style examples

**Decision (31 December 2026):** Proceed with the previously reviewed inspection/refinement page and carry the notebook-style code execution approach across all four pillars. Maintain the existing requirements on newcomer readability, progressive detail, official CE terminology, correctness, completeness, briefly interpreting outputs, and canonical ownership. The executable presentation is a cross-pillar content pattern, not an additional navigation route or a requirement to add code to every page.

**Result inspection/refinement (Pillar 2):** Present the collection and individual explanation object first, then inspecting stored rule data, eligible conjunctions, rule filters/ranking, plots and narrative outputs. Use exact version-supported public calls and explain assumptions, returned objects, mutation/copy behavior, and a short interpretation. Verify `get_rules()` actual dictionary of aligned fields against its inconsistent list-oriented docstring; distinguish normalized `list_rules` where supported. Verify `add_conjunctions(n_top_features=5, max_rule_size=2)` mutation/return semantics and do not infer conjunction weights by adding individual weights. Cover `ensured_explanations`, `super_explanations`, `semi_explanations`, `counter_explanations`, `pareto_explanations`, ranking and display-only selection only where eligible; do not imply causal actionability. Preserve PlotSpec and narrative/renderer distinctions. Open source reconciliation: ensured playbook wording "narrower" versus inclusive "no wider" in implementation documentation (check equality boundary); preserve official narrative selection/ranking details absent in beta guide; older PlotSpec opt-in language versus newer default claims (check version/renderer/type). No new API or mathematical claims accepted without execution/source tests.

**Notebook-style example pattern across reader routes:**

| Route | Purpose | Example scale |
|---|---|---|
| Get Started | A first outcome, optional link to executable example | One simple preview; no mandatory code or extra navigation group |
| Pillar 1 — Scientific Foundations | Illustrate concepts, assumptions and scientific contributions | Short experiment with controlled inputs, observed output and scientific interpretation; not proof of guarantees |
| Pillar 2 — CE Library Capabilities & Architecture | Trace public calls, generation and output objects | Small cell sequence for each substantive core/optional capability where runnable; mark mode and eligible settings; link to full tutorial |
| Pillar 3 — Using & Integrating CE | Learn, adopt and integrate CE for practical objectives | Complete guided notebook from input/data split to interpretation/evaluation/integration |
| Pillar 4 — CE Evolution & Contribution | Reproducibility, investigation, testing and extension | Paper experiment, regression test or plugin example with expected behavior and version scope |

Each suitable example has a short question/objective, setup and inputs, code cell(s), genuine executed output (text, table or figure), concise interpretation and onward links. Interactive execution is a desired beta presentation capability, not a claim that RTD currently provides a Python runtime. Prefer a light in-page code/output preview, accessible precomputed fallback, downloadable executable notebook, and evaluate optional browser/hosted execution separately. Do not add code to pure orientation/reference material merely for consistency. Reuse canonical notebooks/functions and generated outputs rather than copy full notebooks between pillars. Keep no-install exploration available independently of optional execution provider.

**Version rule:** For newest stable documentation, target latest verified *official released* CE version; historical versioned docs use their matching release, and development previews explicitly identify the commit/version. Never install an unpinned moving latest release behind a historical page or silently mix API/output versions. At review, official GitHub latest release is v1.1.3 (2026-12-12), official main metadata is 1.1.4-dev and beta metadata is 1.1.2. This is GitHub evidence, not PyPI/live RTD verification. Plan release alignment as a separate verified step, not an automatic package/source upgrade. Show tested CE version and pin/record environment; execute in clean environment, regenerate output and verify before promoting an updated release. Label stale/unverified/skipped examples accurately.

**Existing evidence and technical adoption:** Official and beta trees already contain `notebooks/` (quickstarts, core classification/regression, advanced conditional/reject/narrative and developer plugins/internals, paper-based examples), `docs/contributor/notebook_policy.md`, `scripts/docs/run_notebooks.py`, and `nbsphinx` configuration. Official ADR-012 governs example build/release gates; ADR-010 governs extras. Both conf files disable nbsphinx execution on RTD and linkcheck; build-time rendering is distinct from live interactive execution. Beta additionally has `scripts/docs/build_quickstart_walkthrough.py`, which executes canonical cells with nbclient and generates the walkthrough, code-free companion, images and downloadable notebook. Reuse/adapt this verified source pattern after auditing version and generation provenance. See companion technical architecture §9. Preserve notebook contribution policy, seeded headless runs, light data, optional dependencies, explicit skip/failure reporting. No provider, hosting, dependencies, runtime, public page or official policy changes authorized by this design approval.

**Next review:** Output Handling and Integration Interfaces, with the notebook-style pattern applied. 

## AK. User approval — targeted placement of notebook-style examples and scientific illustrations

**Decision (1 January 2027):** Refine AJ: executable examples are available across pillars where useful, not a uniform page format. Adopt the following distribution as the controlling presentation decision.

| Route | Primary presentation | Executable examples |
|---|---|---|
| Homepage | Concise introduction and navigation | None |
| Get Started | Conceptual orientation, static workflow and simple illustrations; three approved exploration routes to Pillar 3 | No embedded notebook cells; link to practical experiences |
| Pillar 1 — Scientific Foundations | Academic explanation, mathematical formulation, static/interactive scientific illustrations | Selective optional experiments when they add conceptual value; link to Pillar 2 for software calls and Pillar 4 for research reproduction |
| Pillar 2 — CE Library Capabilities & Architecture | Progressive software explanation and short capability-oriented executable cells with genuine outputs | Strongly recommended for suitable capabilities; do not force code into orientation or reference pages |
| Pillar 3 — Using & Integrating CE | Complete guided tutorials, executable notebooks and interactive labs | Primary execution-oriented route |
| Pillar 4 — CE Evolution & Contribution | Evolution, current state, contribution routes | Selective reproducible research, tests and software extension examples |

Scientific illustrations must be distinguished from actual CE execution and proof: synthetic examples are labelled, formal assumptions and guarantees remain in scientific text, and software cells remain version-matched and verified. Preserve AJ canonical source, dependency, execution, fallback and migration requirements and all existing navigation decisions. No embedded notebook cells in Get Started; no new audience routes. The optional live execution provider remains undecided. No implementation or release upgrade approved here.

**Next review:** Pillar 2 — Output Handling and Integration Interfaces.

## AL. User approval — output handling and stable-release execution requirement

**Decision (1 January 2027):** User agreed to the final functional lifecycle stage and reiterated that code and outputs must be based on the latest stable CE version. Retain the output interfaces overview, explanation serialization/validation, PlotSpec and narrative, state persistence and optional streaming/telemetry, with practical application workflows owned by Pillar 3. Distinguish runtime prediction arrays, exported explanation collection metadata and per-item Explanation Schema v1, visualization specifications and persisted explainer state. Use `batch.to_json()`, `CalibratedExplanations.from_json()` (exported domain collection, not a live explainer), `validate_payload(item)` (full jsonschema validation when installed, minimal structural checks otherwise), and version-supported streaming/narrative/PlotSpec surfaces. Multiclass all-label collections may export an item per instance/class pair. Preserve mode/class/threshold/percentile context; schema structural validation is not scientific validity. State persistence uses schema v3 ADR-031 and requires caller-supplied fitted learner for calibrated state; custom preprocessor/difficulty estimator where required. It stores calibration data; require appropriate data protection. Check conditional restoration/bins, schema boundaries, rule order and version-specific conjunctive payloads, optional statuses and runtime behavior before publishing. Official main c0e336558687d81cee6e24237a1248c4fbaddb28 and beta source checked in prior step; no live execution claim. Reconcile official schema rule-table and order clarifications with older beta text.

**Latest stable requirement:** At 1 January 2027, GitHub latest and PyPI latest identify v1.1.3 (12 December 2026). Current beta package metadata is 1.1.2; do not silently relabel or mix outputs. Latest stable route must use exact verified release, while historical pages keep matching release and development examples identify commit. Every shown real result must come from matching version-pinned execution, not hand-entered data; synthetic illustrations explicitly identified. Release-aware regeneration, weekly scheduled checks and changed-example checks proposed for user review (technical architecture §9.2); cadence not yet approved/implemented. No public page changes, runtime upgrade, RTD deployment or upstream PR.

**Next review:** confirm freshness/automation policy, then remaining Pillar 2 software architecture, configuration/extensibility and API reference.

## AM. User approval — Pillar 2 software architecture layout

**Decision (1 January 2027):** Approved the software architecture page design: architectural overview, core components/responsibilities, runtime execution paths, configuration/plugin architecture, supporting services/output boundaries, source map and architectural contracts. Preserve six existing official/beta architectural views and architectural invariants, improve reading order and add a dedicated calibration initialization view after source/version checks. The public lifecycle remains owned by Functional Implementation; architecture links to it rather than repeating the tutorial. Add a conceptual interactive component explorer with static accessible fallback and version-matched source links; no notebook execution is necessary for structural views. Selective short cells where an actual public capability benefits; do not promote private methods as public interfaces. Keep detailed configuration/extensibility in its own next route, practical workflows in Pillar 3 and contribution/development in Pillar 4.

**Source evidence:** official main c0e336558687d81cee6e24237a1248c4fbaddb28 and beta b0ae50f1ca275681a35a09f3ce338c69f6850378. Both architecture pages cover lifecycle, ownership, ordinary inference, reject execution, plugin/configuration resolution and optional/downstream services, output contracts/invariants. Beta canonical page docs/software/architecture/index.md; official docs/foundations/concepts/architecture.md. Compared source contents of core/calibrated_explainer.py, plugins/manager.py, core/prediction/orchestrator.py, core/explain/orchestrator.py and core/reject/orchestrator.py; identical between snapshots. WrapCalibratedExplainer is recommended lifecycle facade, CalibratedExplainer lower-level runtime, PluginManager selects implementations and initializes orchestrators; shared state does not imply all orchestrators run for every request. Distinguish structural relationships, execution paths and optional services, rejection only when applicable, explicit output transforms. Proposed conceptual map and source map are not exhaustive dependency diagrams; validate calibration initialization, plugin/config resolution and release-specific contracts, optional capabilities and render/accessibility before publishing. No public page changes, assets, runtime changes, RTD deployment or official PR.

**Next review:** Configuration & Extensibility.

## AN. User approval — Configuration & Extensibility and Pillar 2 homepage/hierarchy

**Decision (1 January 2027):** User approved the complete Pillar 2 overview and continuation. Retain the Library Overview & Capabilities entry page with one interactive lifecycle map, mode/model preparation choices, core/eligible optional capabilities and contextual detail links; four onward routes: Functional Implementation, Software Architecture, Configuration & Extensibility, API Reference. Related links: software versions/compatibility, calibrated interval semantics and software terminology. No mandatory embedded notebook cells on the entry page. Prediction and explanation are independent public requests; inspection/refinement and output handling are optional as applicable. Preserve earlier functional and architecture approvals; logical hierarchy does not require separate physical pages for every heading. API Reference detailed grouping remains for the next gate, not implicitly approved as a finalized API inventory.

**Configuration & Extensibility approved:** Configuration overview; configuration interfaces and precedence; runtime/performance controls; plugin architecture/categories; plugin selection, compatibility and trust; configuration diagnostics. Explain public method arguments, ExplainerConfig/ExplainerBuilder, environment variables, pyproject.toml and versioned defaults in their applicable scopes, validation, effective configuration and snapshot timing. The general call-site > env > pyproject > defaults hierarchy must not be universalized: inspected builder perf_cache/perf_parallel docstrings explicitly specify CE_CACHE/CE_PARALLEL environment overrides through perf factory resolution (ADR-034 §7). Document explicit parallel strategy when enabled (auto only while disabled), opt-in cache/parallel/feature filter; distinguish built-in vectorized perturbations from optional FAST, avoid speed/guarantee claims without evidence. Explain PluginManager/registry, interval/explanation/plot categories, core-provided optional components, official companion and community plugins; distinguish installation, registration, trust and activation, host-process trust boundary, compatibility and fallback observability. No promotion of FAST; reconcile existing guides' inconsistent wording, stale external bundle/install instructions, example metadata and mode-specific claims by release. Configure telemetry only with verified fields/eligibility; keep sensitive data and redaction boundaries clear. Source evidence at official main c0e336558687d81cee6e24237a1248c4fbaddb28 and beta 8570411153100be5f1e7705366a86599c499972a: api/config.py and core/config_manager.py identical across snapshots; configuration, plugin, performance and telemetry docs statically inspected; exact public calls, effective settings, version compatibility and runtime examples still need tests. Select short executable cells only where useful; full workflows belong to Pillar 3 and developing/testing/contributing plugins to Pillar 4. API reference owns exact signatures/contracts. No new public pages, runtime, RTD deployment or official PR.

**Next review:** API Reference, followed by completion of the Pillar 2 design checkpoint.

## AO. User approval — mandatory cross-pillar concept-to-technical writing requirement (DR-13a)

**Decision (1 January 2027):** User requires one shared documentation structure for readers new to CE and experienced professionals; do not create separate audience-specific reading paths, duplicated explanations or beginner/professional tabs. The writing itself must progress from clear conceptual understanding to functional, scientific or technical detail. This is a mandatory refinement of DR-13 (progressive disclosure) across all four pillars, including all suitable entry pages, functional pages and API reference; it does not change approved navigation, audience-oriented practical objectives, or contextual links. The original Stage 1 record remains historical; this approved amendment controls subsequent design, implementation and editorial review.

| Pillar | Writing progression |
|---|---|
| 1 — Scientific Foundations | Concept and motivation → scientific principle/contribution → mathematical formulation → assumptions, scope and limitations |
| 2 — Library Capabilities & Architecture | Capability purpose → scientific connection → software realization → public interface → precise technical details and contracts |
| 3 — Using & Integrating CE | Practical objective → requirements → workflow → execution → results and interpretation |
| 4 — Evolution & Contribution | Motivation → project evolution → current state → open challenges → research/development contribution |

**Editorial acceptance (DR-13a):** For each substantive page, ensure purpose and meaning are clear before unfamiliar CE terminology, formula, class or method; introduce terminology in context using authoritative official CE names; explain the relevant relationship and prerequisite before technical details; retain precise mode/version-specific technical contracts and accessible descriptive headings/anchors for direct professional lookup; avoid second versions of the same explanation or audience toggles. Apply proportionately to concise entry cards, individual API entries and reference tables; do not force a full tutorial or conceptual essay into every field. Use approved selective notebook/illustration pattern (AK), factual output provenance (AL), and canonical cross-links rather than duplicate detailed theory, API contracts or complete workflows. Review old and new content for logical progression, readability for a newcomer, direct retrieval for a professional, correctness, and redundancy. Record evidence and residual issues; do not claim passed until rendered/content reviewed. API Reference layout/card destinations remain under review pending explicit approval; this decision approves the cross-pillar writing rule, not implementation or a finalized API inventory. No public page changes, assets, runtime, RTD deployment or official PR.

## 1. Purpose and design authority

Define the reader-facing information structure and page patterns for CE as both a scientific methodology and an open-source Python library. The aim is to help each audience understand, use, integrate or contribute to CE without navigating duplicate or unnecessarily deep explanations.

| Reference | Authority | Adoption in this design | Adoption boundary |
|---|---|---|---|
| [ISO/IEC/IEEE 26514:2022](https://www.iso.org/standard/77451.html) | External international standard | Identify audience information needs; plan information structure, content, format, review and maintenance. Apply through sections 2–7. | Based on publicly available scope/abstract; no full-text clause assessment or compliance claim. |
| [Diátaxis](https://diataxis.fr/) | External documentation framework | Classify pages by learning, task completion, understanding or lookup; apply distinct page patterns within the CE pillars (section 5). | Adaptation to CE's dual scientific/software identity, not a claim of literal four-folder Diátaxis adoption. |
| [Docs as Code](https://www.writethedocs.org/guide/docs-as-code/) | External development practice | Treat content and navigation as reviewed, versioned sources; record design and reviewer checks alongside implementation. See section 7 and technical architecture. | Workflow practice, not a formal certification. |
| [STD-004](../standards/STD-004-documentation-audience-standard.md) | Active CE engineering standard | Audience-first entry, three tiers, mode-specific semantics, anti-duplication, seven PR checks (sections 3, 5–7). | Mandatory where applicable; beta must demonstrate each requirement, not merely cite it. |
| [ADR-021](../adrs/ADR-021-calibrated-interval-semantics.md) | Accepted CE decision | Canonical mode-specific scientific claims and output interpretation; avoid confusing guarantees with uncertainty or causality. | No alteration to scientific commitments; scope by documented version. |
| [ADR-012](../adrs/ADR-012-documentation-and-gallery-build-policy.md) | Accepted CE decision | Reliable, runnable examples and accurate API guidance with build review. | CI implementation and advisory/blocking distinction in technical specification. |

These documents record how CE's existing authority is applied. External guidance does not override CE standards or accepted ADRs. Any conflict is a review item for maintainers.

## 2. Audience requirements and reader routes

| Audience | Information need | Entry route | Deeper route / observable outcome |
|---|---|---|---|
| Newcomer | Understand value, workflow and what the package offers | Home → Get started | Browser/Python first explanation; identify calibration, uncertainty and explanation without confusing them. |
| Practitioner | Choose a task or objective; use CE on own data | Practitioner Hub or CE in Practice | Runnable tutorial, interpretation, own-data adaptation, evaluation. |
| Researcher | Understand scientific contributions, mathematical methods, limits and reproduce studies | Researcher Hub or scientific pillar | Methods, canonical semantics, publications, replication and future questions. |
| Engineer/integrator | Understand current capabilities and interfaces | Software pillar; API reference | Inspect architecture, configure integration, verify output contract and compatibility. |
| Contributor/maintainer | Understand project history, governance, change and extension workflow | Contributor Hub or Project & Resources | Find contribution instructions, tests, extension contracts and support. |

Routes are independent entry points, not mutually exclusive roles. A researcher may need a practical tutorial; an engineer may need theory. Audience hubs curate links to canonical content rather than duplicate it. A route is complete when a reader can reach the relevant outcome without first completing unrelated pillars.

## 3. Navigation and content ownership

The approved homepage introduction describes calibration, predictive uncertainty quantification and local explanations in one framework. Preserve wording/layout while changing necessary destinations.

| Reader-facing route | Content it owns | Link onward rather than repeat |
|---|---|---|
| Home | Value proposition, search, guided quick start, orientation cards, direct audience/core-reference links, project resources, separate commercial services | Full workflows, theory or API |
| Get started | Introductory value, functional lifecycle, conceptual software capabilities and exploration choices | Mathematical details, internal architecture, complete tutorials |
| Pillar 1 — CE: What & Why; How CE Works | Motivation, gaps, contributions, comparison, foundations, mathematical methods, explanation construction and statistical limitations | Implementation and runnable application steps |
| Pillar 2 — CE Software Architecture & Integration | Supported software/version information, public interfaces, component responsibilities, functional execution, integration, optional configuration/plugins and technical contracts | Foundational mathematics, practical evaluation objectives, contribution history |
| Pillar 3 — CE in Practice | Practical objectives, guided learning, use cases, interpretation, application to own data and evaluation | Theory/guarantees and implementation contracts |
| Pillar 4 — Project & Resources | Scientific and software journeys, publications, reproduction, roadmap, limitations and open questions, participation, governance/support and project resources | Detailed methods, technical contract and repeated workflow instructions |

Current root sidebar at the verified implementation baseline `b682b1a`: Start here (Get started, Practitioner Hub, Research and Reproducibility, Contributor hub) → Learn Calibrated Explanations (What & Why, How CE Works, Software, Practice) → Core references (Shared Foundations, tasks/capabilities, API) → Companion projects (plugins) → Migration and project docs (Project & Resources, migration, upgrade, tier map). The homepage presents four learning cards because the scientific pillar has two entry points; Project is reachable under Project & Resources. Commercial Services is separate. This is the current observed structure, not an instruction to insert redundant pillar cards or force a linear sequence.

### 3.1 Get started: approved layout

1. **What does CE provide?** Calibration, uncertainty and local explanations; distinguish reliability from predictive accuracy. Contextual link to What & Why.
2. **What CE adds to a machine-learning workflow.** User prepares data and holds out labelled calibration/evaluation data; wrap a fitted model or fit a compatible estimator; calibrate, then independently request prediction and/or factual/alternative explanations; introduce eligible optional operations and result inspection only at high level. Retain approved static workflow figure, task/mode distinction and canonical semantics pointer. Link to How CE Works for theory and Pillar 2 functional implementation/capability map for software. CE does not automatically split the data, execute all optional operations or guarantee causality.
3. **Explore and Use CE.** Three concise independent routes: Try CE without installation, Learn to install and use CE, Adopt and integrate CE. Link to canonical Pillar 3 routes, no direct audience hub links. Remove standalone CE Software Overview and redundant Further reading list during implementation; preserve useful contextual links and legacy anchors/URLs (Sections V/W/AA).

### 3.2 Pillar 1 — scientific route

What & Why → motivation and research contributions → supported questions/scope and related methods. How CE Works → supervised-learning prerequisites → CE workflow → calibration by task → explanation construction → advanced scientific methods → mode-specific guarantees/limits. Allow readers to enter either subroute directly. Link research papers and technical implementation only where useful.

### 3.3 Pillar 2 — software route

Library overview and interactive capability/interface map → lifecycle-based functional implementation (model/data preparation, calibration, prediction, explanation, refinement, result access/visualization, output handling/persistence) → software architecture and execution paths → configuration/extensibility → API and output contracts (Section AA). Each implementation page maps the scientific principle to software mechanism, core and optional capabilities, public calls and results. Get Started gives orientation; Pillar 1 owns scientific derivations; Pillar 3 owns practical learning, evaluation and integration; Pillar 4 owns extension development and contribution. Keep ordinary prediction/explanation distinct from optional rejection, plotting and serialization.

### 3.4 Pillar 3 — practical route

Start from an objective (reliability, individual prediction, alternative scenarios, decision support, communication or evaluation), or an exploration route: Expert Hub (interactive examples), Practitioner Hub (Python implementation), Decision Lab (simulated decisions; companion uses CE Enterprise, with non-equivalence qualification under author review). Then task-based tutorials, interpretation, own-data use, evaluation and applied examples. Do not equate illustrative use cases with validated deployments or alternatives with causal interventions.

### 3.5 Pillar 4 — evolution route

Present scientific and software development journeys side by side → limitations/open questions and roadmap → Researcher Hub and Contributor Hub → governance/community/support → Project Resources (citations, glossary, source, release/issues, license). Cite papers for scientific milestones and release history for software milestones. Link the authoritative roadmap and governance; do not imply unapproved commitments. Commercial support remains separately labeled.

## 4. Information hierarchy and progressive disclosure

| STD-004 tier | Reader goal | CE pattern |
|---|---|---|
| Tier 1 | Fast orientation | Home, Get started, pillar and audience landing pages: concise purpose, choices, mode-specific internal semantics pointer, tier label. |
| Tier 2 | Execute a specific task | Runnable tutorials/task pages/playbooks with prerequisites, actions, expected output and scoped semantics note. |
| Tier 3 | Understand or look up details | Foundations/methods, detailed reference and contributor semantics; full semantics only at authoritative semantics source, scoped references link to it. |

Tiers describe depth, not pillar number or Diátaxis type. A deep practical playbook can still be Tier 2 and a scientific landing Tier 1. Each entry point receives its actual tier label; do not multiply long semantics blocks. Narrative routes may link to greater depth without requiring every reader to consume it.

## 5. Diátaxis page types and page patterns

| Type | Reader need / example | Page pattern and boundary |
|---|---|---|
| Tutorial | Learn by doing; first Python explanation or classification walkthrough | Learning goal, preparation, ordered working steps, observable outputs, interpretation/checkpoint, next action; no digression into full mathematical derivations. |
| How-to | Achieve a real objective; conditional calibration, pipeline integration | Task and eligibility, prerequisites, steps or commands, completion check, pitfalls, linked reference. Not a complete introductory course. |
| Explanation | Understand why/how; calibration methods, factual/alternative construction or architecture | Question, context, conceptual or mathematical development, assumptions and limits, connections and sources. |
| Reference | Look up facts; API signatures, schema, supported modes, parameters | Consistent factual structure, inputs/outputs/options, exceptions, contracts, version applicability; source-linked, avoids tutorial narrative. |

Orientation landing pages are navigation devices, not a fifth Diátaxis content genre. Scientific and software pillars mainly contain explanation/reference; practical pillar has tutorial/how-to plus interpretation; evolution mixes explanation, reference and contribution instructions. Classify individual pages by primary user need; do not force the entire site into four Diátaxis folders.

## 6. Content quality, scientific precision and reviewer handling

- Use clear academic language, descriptive headings and links, consistent terminology, meaningful diagrams with accessible alternatives, scannable layouts, no redundant badges/headings or filler. Check keyboard navigation, contrast, mobile and reader comprehension in rendered output; these are beta quality objectives, not a certified accessibility claim.
- Canonical scientific semantics: `docs/foundations/concepts/calibrated_interval_semantics.md`. Distinguish Venn–Abers classification probability intervals, CPS percentile/interval regression, CPS + Venn–Abers threshold event probabilities. Never flatten guarantees or imply feature-level formal coverage, causal effects, validity under drift or cross-event coherence. Consult ADR-021 and the version-specific implementation.
- Tier 1 uses a short internal semantics pointer. Tier 2 specifies applicable mode, calibration prerequisites, guarantees, assumptions, explicit non-guarantees, feature-level/explanation-envelope limits, and internal pointer. Tier 3 semantics source covers all three modes; other scoped Tier 3 pages link to it. Preserve reviewer qualifications and outstanding author-review flags.
- Retain the calibrated-prediction wording and current plotting API where verified. Record each reviewer issue with evidence, affected page, disposition and unresolved question; do not infer acceptance from the reviewer branch name. Full reviewer-feedback reconciliation remains open.
- Maintain one canonical detailed source; brief contextual repetition is permitted where necessary for standalone navigation. A reader must not be forced back to Home to move between related topics.

## 7. Acceptance matrix (design adoption, not a pass claim)

| ID | Source | Testable requirement | Evidence / status at baseline |
|---|---|---|---|
| IA-01 | ISO scope; STD-004 §4 | Audience journeys and expected outcomes identified; Start here and hubs ahead of deep architecture | Source sidebar and audience links observed; test with newcomer/researcher/engineer tasks remains open. |
| IA-02 | ISO scope; Diátaxis | Each pillar route independently usable; page goal and relationship to other pillars clear | Entry pages implemented; deeper content review and user validation remain open. |
| IA-03 | Diátaxis | Changed pages have identifiable purpose and follow appropriate tutorial/how-to/explanation/reference pattern | Pattern defined; per-page classification and full content review pending. |
| IA-04 | STD-004 §7.1–2 | Explicit tier label; correct semantics depth for each changed entry point | Tier labels and pointers observed in sampled landing sources; full changed-page audit pending. |
| IA-05 | STD-004 §7.3–5; ADR-021 | No flattened claims; non-guarantees and internal semantics routes present where required | Canonical page and pointer observed; mode-specific verification and author review pending. |
| IA-06 | STD-004 §7.6–7 | Audience-first order and concise nonduplicative content | 24 navigation tests passed in historical migration; readability/duplicate-content assessment pending. |
| IA-07 | ISO scope; ADR-012; Docs as Code | Usable layout and runnable guidance for target task; preview reviewed; evidence/feedback recorded | Local strict render passed historically; live RTD, accessibility, runnable example/reviewer checks pending. |
| IA-08 | CE scope | Separate commercial services and companion limitations, no unverified applicability/deployment/causal claims | Homepage separation and lab qualifications observed; author confirmation pending. |

For a changed page record audience, pillar, primary content type, tier, canonical owner, local links, reviewer issue/disposition, verification and status. Review all seven STD-004 criteria independently before any PR. Record exceptions and evidence in the migration log; no official compliance or maintainer approval is implied.
