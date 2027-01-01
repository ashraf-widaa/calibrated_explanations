# Official CE documentation PR plan

**Status:** Planning only. Official PRs are deferred until the redesigned beta is complete and validated.
**Reference design:** `docs/redesigned-beta`
**Integration target:** `Moffran/calibrated_explanations` (official default branch and current head must be rechecked at integration time).

## Integration strategy

The beta defines the desired reader experience and content improvements. Official PRs are reconstructed against the current official repository; they are not wholesale copies of the beta tree. Preserve official Sphinx infrastructure and canonical content unless a specific change is justified.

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

