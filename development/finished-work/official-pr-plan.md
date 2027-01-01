# Official CE documentation PR plan

**Status:** Planning only. Official PRs are deferred until the redesigned beta is complete and validated.
**Reference design:** `docs/redesigned-beta`
**Integration target:** `Moffran/calibrated_explanations` (official default branch and current head must be rechecked at integration time).

## Integration strategy

The beta defines the desired reader experience and content improvements. Official PRs are reconstructed against the current official repository; they are not wholesale copies of the beta tree. Preserve official Sphinx infrastructure and canonical content unless a specific change is justified.

## Integration approach — use the official directory structure

The beta uses the official CE directory architecture as its physical baseline. The four homepage pillars route into canonical homes: `foundations/` (Understanding CE), `software/` (CE Library Lifecycle), `practitioner/` (CE in Practice), and `researcher/` plus `contributor/` (Project & Contribute). `sections/` is not a permanent pillar directory; its beta URLs are retained as orphaned redirect stubs to canonical pages. Existing official paths and anchors are preserved wherever possible. Consolidate overlapping content into one canonical page and use cross-links rather than duplicate full explanations.

## Incremental PR plan (update as beta changes)

| Sequence | PR group | Current beta preparation | Future official integration |
|---|---|---|---|
| 1 | Homepage and navigation | Four cards route to existing official-aligned directory indexes | Focused homepage/toctree update; preserve official homepage resources and audience hubs |
| 2 | Understanding CE | `foundations/index.md` and `foundations/concepts/` own motivation, workflow, calibration and semantics | Enhance canonical foundations pages; link supporting `get-started/`, comparison and task pages; do not duplicate |
| 3 | CE Library Lifecycle | `software/index.md`, `tasks/`, `api/`, `foundations/how-to/` and architecture pages own software content | Consolidate genuine overlap; preserve API generation and contracts |
| 4 | CE in Practice | `get-started/`, `practitioner/`, `tutorials/` and how-to pages own runnable workflows | Improve onboarding/tutorials and maintain shared interpretation page |
| 5 | Project & Contribute | `researcher/`, `contributor/`, governance and roadmap own project content | Improve existing hubs without duplicate project overview |
| 6 | Compatibility and cleanup | `sections/` legacy aliases redirect to canonical destinations; unused-page dispositions recorded | Preserve official URLs/anchors; remove only after crosswalk, incoming-link audit and maintainer agreement |

PR groups may be split into smaller independently reviewable changes. Each change must update the crosswalk and reviewer register. The PR plan is incremental: new work is assigned to the relevant group rather than accumulating in one final omnibus PR.

## Proposed PR sequence

| PR group | Scope | Entry condition |
|---|---|---|
| 1. Navigation and entry points | Homepage, four-pillar landing pages, toctree/navigation and resource shortcuts | Architecture approved; destinations exist; Sphinx build and links pass |
| 2. Understanding CE | Scientific motivation, methodology, calibration, explanation semantics, assumptions and limitations | Scientific content cross-checked against official sources and target release |
| 3. CE Library Lifecycle | Capabilities, lifecycle, architecture, configuration, extensibility and API guidance | Code/API contracts checked against selected CE version |
| 4. CE in Practice | Installation, tutorials, notebooks, integration, use cases and maintenance guides | Examples execute in supported environment |
| 5. Project & Contribute | Evolution, research/reproducibility, roadmap and contributor guidance | Research references and contribution instructions verified |
| 6. Cleanup and compatibility | Retire obsolete pages, redirects, stale links, navigation cleanup | Crosswalk complete; content preservation and incoming-link audit complete |

PR groups may be subdivided into smaller independently reviewable PRs. Sequence may change based on upstream maintainer feedback and dependencies.

## PR construction rules

- Keep each PR focused on one coherent reader or maintenance outcome.
- Separate pure moves from substantial rewrites where that improves Git rename detection and review.
- Include a source-to-destination mapping for merged, split, moved and retired pages.
- Do not combine unrelated scientific, software, tutorial and cleanup changes.
- Avoid generated API churn unless required and reproducible.
- Include reviewer-feedback traceability and build/test evidence.
- Rebase or reconstruct against the latest official default branch immediately before submission.
- No PR should be opened merely because the corresponding beta milestone is complete; it must pass the integration readiness gate.

## Readiness gates

### Gate A — Beta complete
- Four pillars and Project Resources implemented.
- Content ownership and non-duplication checked.
- Reviewer feedback disposition recorded.
- New RTD beta build and rendered pages checked.

### Gate B — Integration package complete
- Crosswalk has no unexplained source pages or unassigned substantive beta pages.
- Official current head inspected.
- PR scopes and dependencies agreed.
- Sphinx build, links, API references, notebooks and assets validated.
- Each removal has preservation and incoming-link evidence.

### Gate C — Official review
- PR descriptions include purpose, source mapping, reviewer comments, tests and screenshots where useful.
- Maintainer feedback handled in focused follow-up commits.
- No official changes are assumed merged until GitHub confirms it.


## 2027-01-01 — reviewable redesigned beta checkpoint

User requested autonomous implementation of the agreed reader-facing design, retaining underlying CE documentation and keeping substantive consolidation work as future PRs. The independent RTD project is `ce-redesigned-beta`, configured against fork branch `docs/redesigned-beta`; existing reviewer and official RTD projects are unchanged.

First review candidate: preserve homepage; update the Get Started and four pillar landing pages using the agreed labels; add canonical navigation pages for scientific routes and software functional/configuration routes; use existing detailed pages and existing examples rather than replace them. The lifecycle explorer is an initial interactive preview with task/mode and preparation choices; detailed capability-specific eligibility/API mappings remain future PR work. Existing landing-page wording remains in Git history, and technical source pages, glossary, reviewer notes, code, notebooks, assets and version provenance are retained. No official PRs opened; no pages deleted, archived, relocated, or rewritten in detail.

| Future PR group | Remaining action |
|---|---|
| 1 — Navigation | Render, walk through, audit anchors and support routes, reconcile sidebar and review user feedback. |
| 2 — Understanding CE | Consolidate scientific source content, scientific figures and terminology against the official version; retain reviewer qualifications. |
| 3 — Library lifecycle | Complete functionality by stage, choice-dependent capability mapping, interface contracts and detailed API-reference ownership/contract checks (six navigation cards are previewed); verify all API and version claims. |
| 4 — In Practice | Consolidate mode tutorials, optional capabilities, integration and adoption guides; retain captured outputs until the agreed release refresh; curate examples and verify notebook execution later. |
| 5 — Project & Contribute | Consolidate evolution, research, current state and contribution routes using authoritative sources. |
| 6 — Cleanup | Audit incoming links and anchors; plan retain/merge/split/relocate/backup/remove decisions in the crosswalk. No retirement or upstream removal until review and preservation. |

PR-REC-02, PR-REC-03 and PR-REC-04 remain future recommendations. No official integration or release readiness claim.

## Future PR register — 1 January 2027

No official PR has been opened and nothing upstream was changed. Each entry needs a check against the then-current official branch.

| ID | Scope | State after this implementation | Needed before a PR |
|---|---|---|---|
| PR-CONF-01 | Homepage semantics placement (STD-004 §5.2) | OPEN. The homepage has no semantics pointer, as approved. | Maintainer decision: restore a pointer or grant an exception |
| PR-CONF-02 | Sidebar and audience order (STD-004 §4.1, §7.6) | OPEN. Evidence: official test `test_navigation.py::test_top_level_toctree_targets_exist` now fails, because `contributor/index` is no longer listed on the homepage. The test was not changed. | Maintainer decision: list the contributor page or revise the test and standard |
| PR-REC-01 | Release synchronization | OPEN. Pages document 1.1.2; 1.1.3 is current. Differences are stated in stages 2 and 3. | Agree an update routine |
| PR-REC-02 | Audience hubs into pillars | Previewed: practitioner and researcher hubs are the pillar 3 and 4 landing pages; the contributor hub is under pillar 4 | Maintainer review |
| PR-REC-03 | Refresh of code, outputs, figures and screenshots | DEFERRED. New cells are recorded with 1.1.2. Rerun with `scripts/docs/run_stage_examples.py --write`. | Confirmed MLOSS target release |
| PR-REC-04 | Removal of redundant official pages | No candidate archived or removed | Page-by-page review |
| PR-LIB-01 (new, proposed) | `filter_features()` raises `TypeError` | Documented as a known limitation | Upstream issue with a minimal example |
| PR-LIB-02 (new, proposed) | Financial risk script pairs a probability with the wrong bounds; Iris narratives name another class | Documented on *Use Case Examples* | Upstream issues |

| PR group | Content | Depends on | Tests |
|---|---|---|---|
| 1 Homepage and navigation | `index.md`, `get-started/index.md`, templates, layout CSS | PR-CONF-01, PR-CONF-02 | Strict build, link check, accessibility review |
| 2 Scientific foundations | `foundations/` landing and entry pages | Author confirmation of open statements | Scientific review |
| 3 Library Lifecycle | `software/`, `api/index.md`, `_ext/`, `_data/` | Group 1 | Stage examples, inventory test |
| 4 Practice | `practitioner/`, `tutorials/` | Group 3, PR-REC-03 | Tutorial execution in a clean environment |
| 5 Project and contribution | `researcher/`, `contributor/`, governance index | Group 1, PR-REC-02 | Link check, reference check |
| 6 Compatibility and cleanup | Redirects, PR-REC-04 | Groups 1 to 5 | Inbound link audit |
