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
