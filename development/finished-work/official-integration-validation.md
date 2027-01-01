# Official integration validation plan

**Status:** Validation framework; no official PR submitted.
**Applies to:** Redesigned beta before reconstructing changes against official CE.

## 1. Content and architecture
- [ ] Every pillar has a clear purpose and canonical page ownership.
- [ ] No duplicated full explanations across pillars.
- [ ] Every beta page has a disposition and official mapping, or is explicitly beta-only.
- [ ] Scientific claims, mode semantics, assumptions and limitations checked against official CE and target release.
- [ ] Terminology consistent with official CE usage.

## 2. Sphinx and navigation
- [ ] Build with the repository's documented dependency set.
- [ ] Run strict build with warnings treated as errors where supported.
- [ ] Every intended page is included in a toctree or deliberately excluded.
- [ ] No orphaned pages unless intentional and documented.
- [ ] Internal doc references, labels, anchors and external links checked.
- [ ] Sidebar, homepage cards, breadcrumbs and search behave as intended.
- [ ] Redirects/legacy URL decisions recorded for retired pages.

## 3. Software and API accuracy
- [ ] API names, signatures, parameters and outputs match the selected CE release.
- [ ] Generated API pages remain generated from source, not manually duplicated.
- [ ] Configuration and plugin instructions verified against implementation.
- [ ] Version-sensitive statements explicitly identify their version.

## 4. Practical examples
- [ ] Installation instructions tested in a clean environment.
- [ ] Classification tutorials executed.
- [ ] Regression tutorials executed.
- [ ] Probabilistic regression semantics and examples verified.
- [ ] Optional capabilities tested or clearly labelled as untested.
- [ ] Notebook outputs and dependencies reviewed.
- [ ] Data provenance and licensing checked.

## 5. Figures and assets
- [ ] Figure terminology matches the surrounding text.
- [ ] Images are legible at rendered size and have useful alt text.
- [ ] Source assets and licences are recorded.
- [ ] No broken or stale image references.

## 6. Reviewer and migration traceability
- [ ] Every reviewer comment has a disposition.
- [ ] Merged/split/moved pages have source-to-destination records.
- [ ] Retired official pages have preservation and incoming-link evidence.
- [ ] No reviewer correction is claimed as complete without evidence.

## 7. Official integration gate
- [ ] Current official default-branch head rechecked.
- [ ] Crosswalk updated against that head.
- [ ] PRs divided into focused, reviewable scopes.
- [ ] Each PR has a purpose, change map, tests and reviewer traceability.
- [ ] Official maintainer approval and merge are tracked separately from beta completion.
