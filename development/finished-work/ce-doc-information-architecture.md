# CE beta documentation information architecture

**Status:** Working design baseline, agreed direction; implementation partial and verification open.  
**Version/date:** 0.1 — 28 December 2026  
**Scope:** Reviewer beta branch `RTD_ReviwersFeedback_Integrtaion`; not an official CE standard or approved release plan.  
**Companion:** [Technical architecture](ce-doc-technical-architecture.md) · [Migration log](ce-doc-beta-migration-log.md).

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
