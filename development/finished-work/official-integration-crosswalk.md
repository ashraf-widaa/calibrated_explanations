# Official CE integration crosswalk

**Purpose:** Control the later transfer of the redesigned beta into the official CE documentation. This is an integration-planning record, not an instruction to change upstream.
**Working branch:** `docs/redesigned-beta`
**Rule:** The beta's information architecture is the reference design; official files remain the integration baseline. Do not copy the beta tree wholesale or assume physical folder moves are required.

## Integration principles

1. Map every beta page or substantive change to its official source and proposed official destination.
2. Prefer improving a canonical official page over duplicating it in a new overlay.
3. Use navigation/landing pages to create the four-pillar reading experience where that avoids unnecessary moves.
4. Refactor, split, merge, move or retire official pages only when justified by content ownership and maintainability.
5. Preserve API generation, Sphinx configuration, stable references, useful URLs, tested examples and official conventions.
6. Keep official integration deferred until the beta is complete and validated. No upstream PRs are authorized by this file.

## Disposition vocabulary

- **Reuse/link:** retain the official canonical page and link to it from the pillar.
- **Enhance:** improve the existing official page in place.
- **Consolidate:** merge overlapping official content into a canonical destination, with a source mapping.
- **Split:** separate genuinely different reader purposes (for example scientific explanation versus API usage).
- **New:** create content where no suitable official source exists.
- **Move:** change an official path only when there is a clear benefit and link/redirect plan.
- **Retire:** remove an obsolete page only after content preservation, incoming-link audit and maintainer review.

## Current beta-to-official mapping (working; update incrementally)

| Pillar | Canonical beta location | Official structure used | Disposition |
|---|---|---|---|
| Understanding CE | `docs/foundations/index.md`, `docs/foundations/concepts/`, supporting `docs/get-started/why-ce.md` and `docs/compare.md` | `foundations/`, supporting `get-started/` and comparison pages | Enhance and cross-link canonical pages; preserve URLs |
| CE Library Lifecycle | `docs/software/index.md`, `docs/tasks/`, `docs/api/`, `docs/foundations/how-to/` | `software/`, `tasks/`, `api/`, `foundations/` | Curate lifecycle in software hub; maintain one technical source per topic |
| CE in Practice | `docs/practitioner/index.md`, `docs/get-started/`, `docs/tutorials/` | `practitioner/`, `get-started/`, `tutorials/` | Preserve browser/Python routes and shared interpretation guide |
| Project & Contribute | `docs/researcher/index.md`, `docs/contributor/`, `docs/foundations/governance/`, `docs/ROADMAP.md` | `researcher/`, `contributor/`, `foundations/governance/` | Improve existing project/research/contributor hubs; avoid duplicate project pages |

**Current canonical homepage targets:** `foundations/index.md`, `software/index.md`, `practitioner/index.md`, and `researcher/index.md`. These are existing official-aligned paths in the beta fork. Contributor guidance remains canonical under `contributor/` and is linked from Project & Contribute.

**Legacy beta URLs:** `docs/sections/*.md` are being converted to orphaned redirects into canonical pages. They are not a permanent pillar content area and do not imply that official CE should create a `sections/` directory. Preserve established official URLs and anchors in their original canonical pages.

## Initial crosswalk (provisional; complete during beta implementation)

**Current beta entry points:** `docs/sections/understand-ce.md`, `docs/sections/library-lifecycle.md`, `docs/sections/in-practice.md`, and `docs/sections/project-contribute.md`. These curated landing pages currently link to existing canonical content under the original directories. The homepage at `docs/index.md` points to these four entry points. This is a navigation-level integration pattern; it does not require the official repository to adopt the same physical layout.

| Reader-facing pillar / beta area | Existing official source candidates | Preferred integration treatment | Status |
|---|---|---|---|
| Homepage and four-pillar entry points | `docs/index.md`, official root toctrees | Enhance homepage/navigation; preserve official build and theme | Proposed |
| Understanding CE — What & Why | `docs/foundations/index.md`, `docs/get-started/why-ce.md`, `docs/get-started/ce-tasks-and-modes.md`, `docs/compare.md` | Curated entry point; enhance canonical science/comparison pages; avoid duplicate theory | Proposed |
| Understanding CE — How CE Works | `docs/foundations/concepts/ce_workflow.md`, `calibration_methods.md`, `calibrated_interval_semantics.md`, `alternatives.md`, `probabilistic_regression.md` | Preserve canonical scientific pages; enhance and link in a coherent sequence | Proposed |
| CE Library Lifecycle — overview/capabilities | `docs/software/index.md`, `docs/tasks/index.md`, `docs/tasks/capabilities.md` | Consolidate entry point; retain detailed task/capability source as appropriate | Proposed |
| CE Library Lifecycle — implementation/architecture | `docs/software/architecture/`, `docs/foundations/concepts/architecture.md`, `docs/foundations/how-to/` | Map each technical topic to one canonical destination | Proposed |
| CE Library Lifecycle — configuration/extensibility/API | `docs/api/`, `docs/plugins.md`, `docs/api/plugins.md`, `docs/foundations/concepts/parameter-reference.md` | Preserve generated API and contracts; reconcile overlapping plugin/parameter material | Proposed |
| CE in Practice — explore/learn | `docs/get-started/`, `docs/tutorials/`, `docs/practitioner/` | Consolidate onboarding and mode-specific tutorials; test examples | Proposed |
| CE in Practice — integrate/operate | `docs/integrate/`, `docs/foundations/how-to/`, `docs/upgrade/`, `docs/migration/` | Curate task-oriented guides; retain version-specific migration references | Proposed |
| Project & Contribute — evolution/research | `docs/ROADMAP.md`, `docs/researcher/`, `docs/appendices/` | Create clear project entry point; preserve research and release evidence | Proposed |
| Project & Contribute — contributions | `docs/contributor/`, `docs/foundations/governance/` | Retain authoritative contributor and governance instructions | Proposed |
| Project Resources — API/glossary/citation/GitHub | `docs/api/`, `docs/glossary/`, `docs/citing.md`, repository links | Direct shortcuts to canonical references; no duplicated content | Proposed |

## Required row-level evidence

Before an official PR is prepared, each page-level row must include:
- beta path and current beta commit;
- official source path and inspected upstream commit;
- change summary and content disposition;
- reviewer feedback IDs/comments addressed (if applicable);
- links, anchors, assets and code examples affected;
- proposed official path and PR group;
- validation evidence and integration status.

Do not mark a row complete based on filename similarity alone. Inspect the content in both repositories.

## PR group 2 — Understanding CE: approved landing-page design and proposed actions (2027-01-01)

User approved the two-section reader-facing design (CE: What & Why; How CE Works) and requested that proposed actions be retained for future PRs. All paths below are relative to docs/. These are planned dispositions, not completed migrations. Official source existence and target paths must be verified against upstream before PR creation; beta-only sources are not assumed to exist upstream.

| Content | Current beta source | Proposed action | Status |
|---|---|---|---|
| Pillar landing | foundations/index.md | Redesign in place; preserve useful anchors | Approved design; pending implementation |
| Motivation and research gaps | get-started/why-ce.md | Enhance and consolidate; correct legacy sections link and QuickStart terminology | Proposed |
| Scope and applicability | get-started/ce-tasks-and-modes.md | Reuse relevant scientific content; keep technical capability details in Pillar 2 | Proposed |
| Related methods | compare.md | Retain and enhance | Proposed |
| Theoretical foundations | get-started/ml-foundations.md | Reuse; avoid duplicate explanations | Proposed |
| CE methodology | foundations/concepts/ce_workflow.md | Enhance | Proposed |
| Calibration methods | foundations/concepts/calibration_methods.md | Enhance | Proposed |
| Explanation methodology | foundations/concepts/alternatives.md | Review and consolidate factual/alternative theory | Proposed |
| Advanced scientific methods | Existing scientific concept pages | Organize after individual source review | Proposed |
| Statistical properties | foundations/concepts/calibrated_interval_semantics.md | Retain as canonical reference; preserve author-review qualifications | Proposed |

Relocate content responsibility, not necessarily physical files: practical how-to and detailed interpretation → Pillar 3; architecture and API → Pillar 2; governance, publications and replication → Pillar 4. Retain contextual links where useful. Reviewer 1 and 3 acceptance criteria remain in reviewer-feedback-traceability.md. Record exact source/destination, implementation commit, preserved URLs/anchors, tests and reviewer evidence as each action is implemented. No official PRs until beta validation.

### PR group 2 — Section 1: CE: What & Why (approved 2027-01-01)

Approved four-card navigation: (1) Motivation and Research Gaps, (2) Scientific Contributions, (3) Scope and Applicability, (4) Comparison with Related Methods. Reuse existing canonical content rather than automatically creating four files; cards 1 and 2 can link to separate anchors in the same page.

| Current beta source | Proposed action | Reason / destination |
|---|---|---|
| foundations/index.md | Enhance | Introduce approved navigation |
| get-started/why-ce.md | Consolidate | Motivation and scientific contributions; calibration versus accuracy, uncertainty, factual and alternative explanations |
| get-started/ce-tasks-and-modes.md | Reorganize | Conceptual scope and applicability in Pillar 1; technical capability map, API calls and configuration in Pillar 2 |
| compare.md | Retain and enhance | Consolidate overlapping tables; organize calibration, uncertainty quantification and XAI comparisons; proposed Platt/isotonic additions require source verification and author review |
| Existing annotated figures, including _static/figures/ce-reading-an-output.svg | Reuse and verify | Preserve reviewer improvements; rerun examples and verify figures against target release |
| get-started/index.md | Cross-link | Concise onboarding without duplicated scientific detail |
| Legacy sections/ references and QuickStart terminology | Correct | Link to canonical destinations and approved Get started label |

Keep the educational breast-tumour case as a conceptual illustration, not clinical advice; executable walkthrough belongs in Pillar 3. Preserve mode-specific uncertainty qualifications, distinction between calibration and accuracy, non-causality, data assumptions and author-review caveats. No superiority or stability claims without evidence. Preserve useful URLs and anchors, verify upstream versus beta-only origins, and record actual implementation commits and validation evidence incrementally. Status: design approved; all content changes pending. No official PR created.

### Controlling layout correction — Pillar 1 (approved 2027-01-01)

The user confirmed that the previously approved Information Architecture (IA), Sections X–Z, controls implementation. This correction supersedes the four-navigation-card interpretation in the preceding Section 1 entry and any six-navigation-card interpretation of How CE Works. Content dispositions remain proposed where compatible; do not treat content topics as separate navigation cards or automatically create pages.

- **CE: What & Why (IA Y):** one continuous entry page, brief definition, four content sections. Motivation uses three compact conceptual cards (prediction reliability, predictive uncertainty, explainability); scientific contributions use contribution-to-observable-output mapping including conceptual library realization; scope uses concise four-mode question table; related methods uses brief positioning and canonical comparison link. Finish with contextual links to How CE Works and CE Library Lifecycle and concise internal mode-specific semantics pointer.
- **How CE Works (IA Z):** one continuous entry page with six progressively ordered content sections: theoretical foundations (ML and statistics); methodology/workflow; calibration methods; factual and alternative explanation methodology; advanced scientific methods; statistical properties and limitations. Link deeper canonical pages, then Pillars 2 and 3. No six-card navigation grid.
- **Figure allocation:** Get started: ce-adds-to-workflow; scientific methodology: ce-in-ml-workflow; semantics: ce-output-types; interactive capability explorer: Pillar 2; output-reading/plot examples: Pillar 3. Recent chat schematics are not replacement assets. Preserve existing accessible figures and verify against target release.
- **Future PR actions:** retain/enhance foundations/index.md, consolidate motivation and contributions from get-started/why-ce.md, reuse conceptual scope from get-started/ce-tasks-and-modes.md, retain compare.md as canonical comparison, reuse ml-foundations.md, enhance ce_workflow.md and calibration_methods.md, reconcile alternatives.md and advanced scientific concept pages, preserve calibrated_interval_semantics.md as canonical semantics. Integrate concepts/index.md without parallel primary navigation. Separate scientific content from implementation and practical instructions; preserve useful URLs/anchors and author-review qualifications. Verify upstream origins, exact destinations and target-release behavior before migration.
- **Process rule:** retrieve exact approved IA layout before reviewing each subsequent page; compare current beta and official sources against it; log only genuine gaps, proposed dispositions, actual implementation and validation. Request new approval only for deviations. Previously approved layout is not reopened by default.

Status: correction approved; no public Pillar 1 files changed, no official PR or rendered validation. Next: retrieve approved Pillar 2 layout from IA AA/AB and subsequent controlling refinements before reviewing current pages.

### Approved action taxonomy and Pillar 2 preparation dispositions (2027-01-01)

Use explicit page-level actions in all subsequent reviews and retrospectively normalize earlier crosswalk entries as they are revisited. Retain = unchanged; Enhance = improve in place; Replace = rewrite existing page while preserving useful URL; Merge = consolidate into canonical destination and assess redundant source retirement; Split = redistribute by purpose; Relocate = change navigation or physical location (prefer navigation-only); Create = genuine gap, preferably within existing official directory; Backup = preserve obsolete official source in excluded docs backup after content/dependency review; Remove = delete agreed unnecessary beta-only page after content/dependency review. Actions may be combined. Distinguish page disposition from content transfer. Official removals require a later separate PR; no unnecessary legacy links required. Record source path, origin, current purpose, action, destination, content changes, justification, reviewer feedback, PR group, and verification status. Earlier entries remain historical; normalize without silently changing approved decisions.

#### PR group 3 — Model and Data Preparation (approved action plan)

| Source | Origin | Current purpose | Action | Destination / content changes | Justification / reviewer |
|---|---|---|---|---|---|
| docs/get-started/quick_api.md | Official | Compact method map | Enhance + Relocate | API Reference navigation; retain concise calls; transfer detailed preparation explanations to functional page | Avoid duplication; R1/R3 |
| docs/foundations/how-to/integrate_with_pipelines.md | Official | Practical preprocessing integration | Enhance + Relocate | Pillar 3 navigation; preserve beta array compatibility, positional selectors and proper-training preprocessing corrections | R3 named-column compatibility |
| docs/get-started/apply-to-your-data.md | Beta-only | Own-data tutorial | Enhance + Relocate | Pillar 3; retain runnable workflow; consolidate general technical preparation explanation in Pillar 2 | R1/R3 |
| docs/software/architecture/index.md | Beta-only | Architecture and public lifecycle | Split + Enhance | Retain architectural views; transfer general functional preparation detail to functional page | Distinct responsibilities |
| docs/api/calibrated_explainer.md | Official | Public class/method reference | Retain | Canonical API reference | Avoid duplicated signatures |
| docs/tasks/classification.md | Official | Classification-specific guidance | Retain | Task-specific content; link general preparation rather than expand repetition | Preserve task scope |
| docs/foundations/concepts/parameter-reference.md | Official | Parameter definitions | Retain | Canonical parameter reference | Avoid duplicated definitions |
| Proposed model_and_data_preparation.md | New | Missing coherent technical learning sequence | Create through consolidation | Candidate docs/foundations/concepts/model_and_data_preparation.md; approved IA AC layout | Reuse existing official/beta material; R1/R3 |

All dispositions are approved planning actions, not implemented changes. Exact physical destination remains subject to final mapping and dependency review; no new directory approved. No complete page removal justified at this stage. Verify model compatibility, preprocessing state, named-column limitations, fit/calibration separation and target-release examples; retain reviewer traceability. Next: Calibration. Pillar 2 landing design remains IA AB (one interactive explorer, four onward cards); reconcile official tasks/capabilities manifest with beta-only software landing and architecture content without assuming beta folders must be introduced upstream.

### Calibration layout refinement — 2027-01-01

Calibration review approved layout refinement. Proposed dispositions: official conditional_calibration.md Retain + Relocate (technical guide linked from P2); beta calibration_methods.md Split + Enhance (science P1, implementation P2); beta ce_workflow.md Enhance (science P1); official tasks/classification.md, regression.md, probabilistic_regression.md and foundations/concepts/calibrated_interval_semantics.md Retain; official get-started/quick_api.md Enhance + Relocate as previously agreed. Create through consolidation candidate docs/foundations/concepts/calibration.md, final physical mapping pending. No retirement proposed. Verify initialization, threshold timing, optional compatibility, recalibration, persistence, OOB #272 and reviewer data/preprocessing/semantics requirements.

### Approved Prediction content mapping — 2027-01-01

User approved Prediction content mapping under IA AH and the official-base implementation principle. Preserve approved five-section layout: purpose/prerequisites, public interfaces, generation, results/dimensions, optional capabilities. Official tasks/classification.md, regression.md, probabilistic_regression.md: Split + Merge; consolidate scientific semantics in P1, prediction interfaces/results/settings in P2 Prediction, explanation interfaces and multiclass explanation support in P2 Explanation, full examples in P3 mode tutorials, detailed parameters in API Reference. Retain minimal representative output examples in P2. Original task pages are retirement candidates only; decide after Explanation and P3 audits, verify content/dependencies, backup official unused pages before future retirement PR. tasks/capabilities.md Enhance; get-started/quick_api.md Enhance + Relocate; contributor/reject_policy_usage.md Enhance or Replace + Relocate subject to contract verification; beta software/architecture/index.md Split + Enhance; calibrated_interval_semantics.md Retain. Physical mapping pending; no automatic creation of prediction.md. Verify binary/multiclass endpoint dimensions, interval summary, threshold event semantics, reject payload/source_indices and target release behavior. No public page changes, runtime tests or retirement. Next review Explanation under IA AI. This supersedes earlier provisional Prediction dispositions.

## Implemented source-to-target map — 1 January 2027 (`docs/approved-architecture-beta`)

Origin: **O** exists in `Moffran/calibrated_explanations` at `c0e33655`; **B** exists only in the beta.

| Reader-facing target | Sources consolidated | PR group |
|---|---|---|
| `index.md` (O) | `index.md` | 1 |
| `get-started/index.md` (O) | `get-started/index.md` | 1 |
| `foundations/index.md` (O) | `foundations/index.md`, `sections/understand-ce.md` (B) | 2 |
| `foundations/what-and-why.md` (B) | `sections/understand-ce.md` (B), `get-started/why-ce.md` (B), `compare.md` (O) | 2 |
| `foundations/how-ce-works.md` (B) | `sections/how-ce-works.md` (B), `concepts/ce_workflow.md` (B), `concepts/calibration_methods.md` (B), `concepts/calibrated_interval_semantics.md` (O) | 2 |
| `software/index.md` (B) | `software/index.md`, `tasks/capabilities.md` (O), `get-started/ce-tasks-and-modes.md` (B) | 3 |
| `functional-implementation/model-and-data-preparation.md` (B) | `quick_api.md` (O), `integrate_with_pipelines.md` (O), `apply-to-your-data.md` (B) | 3 |
| `functional-implementation/calibration.md` (B) | `conditional_calibration.md` (O), `out_of_bag_calibration.md` (O), `normalization-guide.md` (O), v1.1.3 changelog | 3 |
| `functional-implementation/prediction.md` (B) | `tasks/*.md` (O), `api/calibrated_explainer.md` (O) | 3 |
| `functional-implementation/explanation.md` (B) | `explanation_structures.md` (O), `alternatives.md` (O), `ce_workflow.md` (B) | 3 |
| `functional-implementation/result-inspection-and-refinement.md` (B) | `explanation_structures.md` (O), `ensured-explanations.md` (O) | 3 |
| `functional-implementation/output-handling-and-integration.md` (B) | `export_explanations.md` (O), `schema_v1.md` (O), `consume-output.md` (B) | 3 |
| `software/architecture/index.md` (B) | Same page, plus v1.1.2 source for the calibration view | 3 |
| `software/configuration-extensibility.md` (B) | `configure_runtime.md` (O), `safe-defaults.md` (O), `use_plugins.md` (O), `plugins.md` (O) | 3 |
| `api/index.md` (O) | `api/index.md` | 3 |
| `practitioner/index.md` (O) | `practitioner/index.md`, `sections/in-practice.md` (B) | 4 |
| `tutorials/index.md` (B), `tutorials/optional-capabilities.md` (B) | Quickstart and optional-capability pages (O and B) | 4 |
| `practitioner/integrate-ce.md` (B) | `apply-overview.md` (B), `apply-to-your-data.md` (B), `integrate_with_pipelines.md` (O) | 4 |
| `practitioner/operate-and-maintain.md` (B) | `safe-defaults.md` (O), `troubleshooting.md` (O), `upgrade/` (O) | 4 |
| `practitioner/adoption-guides.md` (B) | `foundations/how-to/` (O), `practitioner/playbooks/` (O), `evaluate_ce.md` (B) | 4 |
| `practitioner/use-case-examples.md` (B) | `examples/use_cases/*.py` (O) | 4 |
| `researcher/index.md` (O) | `researcher/index.md`, `sections/project-evolution.md` (B) | 5 |
| `researcher/scientific-evolution.md` (B) | `theory_and_literature.md` (O), `citing.md` (O) | 5 |
| `researcher/software-evolution.md` (B) | `CHANGELOG.md` (O), release tags | 5 |
| `researcher/current-state.md` (B) | `future_work.md` (O), capability inventory, CE 1.1.2 checks | 5 |
| `contributor/index.md` (O), `contributor/extending/index.md` (B), `contributor/community.md` (B) | Contributor pages (O), `SUPPORT.md` (O), `GOVERNANCE.md` (O) | 5 |

Every detailed source page listed above remains in place as the canonical detail page.
