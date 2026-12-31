# CE beta documentation information architecture

**Status:** Stage 1 requirements approved by the beta documentation owner on 31 December 2026; Stage 2 design review authorized. Prior working design retained below; implementation partial.  
**Version/date:** 0.2 — 31 December 2026 (requirements approved; prior design v0.1 — 28 December 2026)  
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
| 2 — Information architecture | Revise sections below: navigation map, each entry/child page purpose, audience, type/tier, exact layout, content, cross-pillar links and acceptance checks. Save approved decisions after each page group. | Authorized to begin; prior work retained |
| 3 — Technical architecture | Update companion technical design with approved source ownership, file map, dependencies, URL/version/build rules. | Prior draft retained; restart pending |
| 4 — Gap analysis | Compare official, current beta and approved design; map reviewer disposition and missing content. | Prior audit retained; refresh pending |
| 5 — Implementation | Small verified commits and evidence entries; no uncontrolled moves. | Paused after previous slice |
| 6 — Acceptance | Reader tasks, standards checks, verified RTD preview and clean-checkout evidence, unresolved review list. | Pending |

Stage 1 user review completed on 31 December 2026. Proceed to Stage 2 (information architecture design review), starting with the overall navigation map; save each reviewed page group before continuing. Maintain Git history and append a stage checkpoint to the migration log after every saved design/review or implementation stage. Do not call a draft approved merely because it is committed. Record approval or requested changes separately. No public page change is part of this checkpoint.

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

1. **What does CE provide?** Calibration, uncertainty and local explanations; distinguish reliability from predictive accuracy.
2. **What CE adds to a machine-learning workflow.** User prepares data and holds out labelled calibration/evaluation data; wrap a fitted model or fit a compatible estimator; calibrate, then predict or request factual/alternative explanations; introduce optional operations by supported mode. CE does not automatically split the data or guarantee causality.
3. **CE Software Overview.** Introduce public wrapper/runtime, result access and visualization, integration/serialization, configuration and extensions conceptually; distinguish optional operations from core ones. Actual object signatures, runtime ownership and execution paths belong in Pillar 2.
4. **Explore CE.** Clear browser/no-install and Python routes; reach interpretation, own data and evaluation through the practical pillar. Further reading is contextual, not a prerequisite chain.

### 3.2 Pillar 1 — scientific route

What & Why → motivation and research contributions → supported questions/scope and related methods. How CE Works → supervised-learning prerequisites → CE workflow → calibration by task → explanation construction → advanced scientific methods → mode-specific guarantees/limits. Allow readers to enter either subroute directly. Link research papers and technical implementation only where useful.

### 3.3 Pillar 2 — software route

Overview/version and capabilities → conceptual architecture → component and lifecycle views → API/output/schema contracts → integration tasks → runtime configuration, plugins and extensions. Get started gives orientation; Pillar 2 owns deep technical details. Keep ordinary prediction/explanation distinct from optional rejection, plotting and serialization.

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
