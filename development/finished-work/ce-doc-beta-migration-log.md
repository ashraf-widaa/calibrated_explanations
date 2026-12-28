# CE beta documentation migration log

**Status:** Branch-only, append-only record of completed work and residual verification gaps.  
**Started:** 28 December 2026  
**Branch:** `RTD_ReviwersFeedback_Integrtaion` in [ashraf-widaa/calibrated_explanations](https://github.com/ashraf-widaa/calibrated_explanations/tree/RTD_ReviwersFeedback_Integrtaion).

This record supports a possible future documentation PR to the official CE repository. It is not a release plan, a new policy, a capability claim, an upstream approval, or a PR submission. Keep it outside the Sphinx public documentation tree. Append completed stages with their actual commits, reasons, evidence and unresolved risks; do not mark unverified work complete.

## Baselines

| Reference | Verified commit |
|---|---|
| Official `Moffran/calibrated_explanations` main, historical audit reference | [c0e3365](https://github.com/Moffran/calibrated_explanations/commit/c0e336558687d81cee6e24237a1248c4fbaddb28) |
| Beta, before the audited enhancement series | [665fea7](https://github.com/ashraf-widaa/calibrated_explanations/commit/665fea7823ae6229032f71e973f785077bbcac7f) |
| Strict-build beta baseline, after reconciliation | [6cc2905](https://github.com/ashraf-widaa/calibrated_explanations/commit/6cc2905e4e9843f09d30ed1f16053841bb17a275) |

The two repositories are not assumed to be on the same software version or code baseline. At the audit, the tracked official docs tree contained 123 files (121 Markdown/RST) and the beta tree contained 191 files (152 Markdown/RST). These counts include generated references and compatibility pages, not only visible navigation. Recheck upstream main before any future PR.

## Design decisions agreed for the beta

- Preserve the dual scientific/software identity of CE. Retain four standalone navigation routes: scientific theory and contributions; software architecture and interfaces; usage and applications; project evolution and development.
- The homepage and Get Started are brief entry points; deeper pages progressively introduce conceptual, practical and technical detail. Each pillar can be explored independently, with contextual links rather than repeated full content.
- Retain practitioner, researcher and contributor audience routes. Keep the Expert Hub and Decision Lab accessible for practical exploration. Keep Commercial Services separate from open-source project resources.
- Proposed physical content roots: `get-started/`, `foundations/`, `software/`, `api/`, `user-guide/`, `project/`. This is a target, not a claim that the migration is finished. Retain `api/` and existing build infrastructure. Do not remove historical paths until dependency and compatibility checks justify it.
- Reference [STD-004](../standards/STD-004-documentation-audience-standard.md), ADR-021 (mode-specific calibrated interval semantics) and ADR-012 (documentation build policy). Keep audience-first entry points, tier labels, runnable Tier 2 guidance, canonical Tier 3 semantics and explicit non-guarantees. Actual full STD-004 acceptance remains to be verified; do not treat design intent as compliance.
- Scope is documentation and necessary documentation verification. Do not modify official upstream, submit a PR, change CE runtime behavior, modify `site/` or change RTD project settings as part of this beta enhancement.

## Completed change history

All entries below are dated 28 December 2026. Commit links provide the exact changed-file lists and diffs.

| Stage | Commit | Change and rationale |
|---|---|---|
| Baseline reconciliation | [2432264](https://github.com/ashraf-widaa/calibrated_explanations/commit/243226496f6ee6d70c91e81e3e085dc8f89be50b) | Restored the missing upstream OOB calibration guide (issue #272), with tier and semantics pointers, and linked it in the how-to index. Retain defect remediation guidance without merging unrelated runtime changes. |
| Build baseline | [6cc2905](https://github.com/ashraf-widaa/calibrated_explanations/commit/6cc2905e4e9843f09d30ed1f16053841bb17a275) | Corrected the legacy comparison cross-reference so strict Sphinx rendering succeeds. Baseline: 166 HTML pages and zero broken internal links. |
| Entry-page enhancement | [bc25210](https://github.com/ashraf-widaa/calibrated_explanations/commit/bc252108f24b15b11d75e8ad63a571df9b46fc92) | Implemented agreed homepage, onboarding and four-pillar entry-page navigation. Retained existing paths, anchors and audience hubs. Strict Sphinx and internal-link verification passed; partial docs test run: 101 passed, 39 failed. |
| Navigation ownership | [1c08e5d](https://github.com/ashraf-widaa/calibrated_explanations/commit/1c08e5d29d63138f4ca6d32e3eaee7405d551333) | Defined canonical sidebar ownership for deeper topics without moving sources. Cross-links preserve independent reader routes. 24 targeted navigation tests passed; partial docs test run: 128 passed, 36 failed. HTML remained at 166 pages, no broken internal links or lost baseline anchors. |
| Physical migration, software slice 1 | [b682b1a](https://github.com/ashraf-widaa/calibrated_explanations/commit/b682b1ad14508ae640ce4a3e5fbba6d7a5deddd5) | Created the canonical software landing, overview and architecture files; updated navigation, links and relevant test paths. Preserved approved homepage copy/layout. Legacy source files became orphan compatibility pages rather than duplicate content. |

### Software slice 1: path mapping

| Previous source in `docs/` | Canonical source in `docs/` | Legacy handling |
|---|---|---|
| `sections/software-integration.md` | `software/index.md` | Compatibility page |
| `sections/software-overview-versions.md` | `software/overview-versions.md` | Compatibility page |
| `foundations/concepts/architecture.md` | `software/architecture/index.md` | Compatibility page |

Compatibility pages preserve historical content anchor IDs, provide a plain link to the canonical destination and use client-side redirects carrying query strings and fragments. The new canonical pages retain content anchors. Generated quickstart walkthrough/notebook links deliberately still reach the legacy route; generator synchronization is a remaining task.

### Software slice 1: verification record

Local partial repository snapshot and installed documentation dependencies; results do not constitute a clean full-checkout CI/RTD pass.

| Check | Result |
|---|---|
| `CE_DOCS_BETA=true python -m sphinx -W --keep-going -b html docs <build-html>` | Passed |
| `python scripts/docs/check_internal_links.py <build-html> <baseline-html>` | 169 pages; 0 broken internal links; 0 removed pages; 3 new canonical pages |
| Baseline anchor comparison across rendered pages | No lost baseline IDs (navigation-generated checkbox IDs excluded) |
| Old-to-new canonical software anchors | All 35 content anchors present (20 + 2 + 13) |
| `python -m pytest -q -o addopts='' tests/docs/test_software_migration.py tests/docs/test_pillar_navigation.py` | 28 passed |
| `python -m pytest -q -o addopts='' tests/docs --ignore=tests/docs/test_navigation.py --tb=no` (before/after migration; before adding four targeted compatibility tests) | 298 passed and 42 failed in both runs; same failing cases, with two parameter IDs updated to the new paths |
| Remote branch head / commit diff | Verified; 27 changed paths confined to documentation, template and docs tests |

Earlier partial test runs used smaller subsets; their counts must not be interpreted as comparable full-suite measurements. The excluded navigation module requires helpers absent from the partial snapshot. Live RTD build, real browser redirect behavior, external links, full clean-checkout tests and full repository preflight remain unverified.

## Residual items to carry forward (not an approved release plan)

- Complete the remaining software pages, then scientific foundations, practice and project organization. Audit each move against code/doc generators, notebook sources, tests, Sphinx config, templates and RTD dependencies.
- For each migration ensure no duplicate authoritative content, broken internal links, lost historical URLs/anchors or unintended changes in sidebar ownership.
- Reconcile remaining pre-existing documentation failures rather than simply treating all failures as obsolete. Verify full STD-004 acceptance and ADR-021 semantic alignment, including reviewer feedback and mode-specific limits.
- Validate a clean full-repository build and the relevant official checks, including `make local-checks-pr` when preparing the eventual upstream PR; run a live RTD preview and manually verify previous deep links, including redirects with JavaScript disabled (fallback links).
- Re-audit current official main and separate beta-only records and changes from intended upstream documentation changes. Check for intervening upstream changes, version differences, and relevant governance/index paths. No upstream change or PR has been made.

## Entry format for the next completed stage

Append a dated entry with: scope and goal; commit SHA/link; changed paths and old-to-new map if needed; design decision and reviewer feedback addressed (or explicit pending item); verification commands/results and comparison baseline; known limitations and remaining work. Record only observed results. Do not create a second release plan or claim maintainer approval.

## Documentation design specifications — 28 December 2026

Completed the branch-only design baseline by recording the agreed reader-facing and technical architectures separately:

- [CE information architecture](ce-doc-information-architecture.md): audience requirements; independent pillar routes; page patterns; tier/content ownership; IA-01–IA-08 acceptance mapping.
- [CE technical architecture](ce-doc-technical-architecture.md): current/target source organization; navigation mapping; dependencies; compatibility; verification; TA-01–TA-10 acceptance mapping.

Both specifications explicitly map ISO/IEC/IEEE 26514:2022 (public scope), Diátaxis, Docs as Code, CE STD-004 and ADR-012/ADR-021 to concrete design decisions and evidence. External guidance does not establish formal compliance or override existing CE policy. Checked the current entry-page sources, build configuration, active STD-004 and accepted ADR texts against the design; open/partial verification is identified. No public-docs sources, runtime, site, CI, settings or release plan changed; the existing build results are historical, not a fresh full build. The design record commit is available in this file's Git history (not self-referenced). Future migration entries should cite the applicable IA/TA checks and reviewer disposition. Full conformance review, live RTD preview and clean full-repository checks remain pending.
