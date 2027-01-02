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

## Pillar 2 — source comparison and technical-content reconciliation (28 December 2026)

Scope: next incremental enhancement following IA-03, IA-05, TA-01–TA-08. Verified against official main `c0e336558687d81cee6e24237a1248c4fbaddb28` and beta `2180b6d672be8bdd1d3392df53b2290dd9b51880` before this change. Both recursive trees returned `truncated=false`. The selected software, interface, task, and extension-related inventory below comprises **44 beta files: seven identical, 27 changed and ten beta-only**, by same-path blob identity. Beta-only does not imply a new topic; e.g., the moved architecture page has an official counterpart. This is a scoped inventory, not all docs, nor a complete semantic diff of each changed file. Audit the remaining dependencies per slice. Candidate paths do not authorize a move, delete, or change in policy.

### File-by-file ownership and disposition

Paths relative to `docs/`. Comparison status is at the pre-change baseline.

| Current beta path | Compared with official | Recommendation / destination |
|---|---|---|
| `api/calibrated_explainer.md` | changed | Retain API contracts; verify beta/official signature differences. |
| `api/cli.md` | identical | Retain public CLI reference. |
| `api/exceptions.md` | beta-only | Retain beta public exceptions reference; distinguish from validation concepts. |
| `api/index.md` | changed | Retain API root; review generated-reference hierarchy. |
| `api/plugins.md` | changed | Retain registry interface reference. |
| `api/serialization.md` | identical | Retain serialization reference. |
| `api/visualization.md` | changed | Retain visualization contracts; link from practice. |
| `contributor/extending/advanced.md` | changed | Retain contributor path pending governance review; cross-link extensibility. |
| `contributor/extending/guides/index.md` | changed | Retain contributor guides; review overlaps without merging contracts. |
| `contributor/extending/plugin-advanced-contract.md` | changed | Retain advanced contract, cross-link extensibility; policy/path review before move. |
| `contributor/plugin-contract.md` | changed | Retain canonical contributor plugin contract; cross-link extensibility. |
| `foundations/concepts/architecture.md` | changed | Legacy route; canonical software/architecture/index.md already exists. |
| `foundations/concepts/error_handling.md` | identical | Candidate api/errors-validation.md; reconcile with api/exceptions.md without losing validation how-to/concepts. |
| `foundations/concepts/explanation_structures.md` | changed | Candidate software/architecture/explanation-structures.md; internal implementation, not public API. |
| `foundations/concepts/parameter-reference.md` | changed | Candidate api/parameters.md; preserve semantic distinctions, anchors and aliases. |
| `foundations/concepts/telemetry.md` | identical | Existing orphan pointer to foundations/governance/optional_telemetry; retain legacy route. |
| `foundations/how-to/configure_runtime.md` | changed | Candidate software/configuration/runtime.md; content reconciliation in this stage before move. |
| `foundations/how-to/configure_telemetry.md` | changed | Candidate software/configuration/telemetry.md; link governance provenance and version-specific plugin dependencies. |
| `foundations/how-to/integrate_with_pipelines.md` | changed | Candidate software/integration/pipelines.md; retain fitted-array compatibility and data-split corrections. |
| `foundations/how-to/safe-defaults.md` | identical | Candidate software/configuration/production-defaults.md; check security/trust and version assumptions. |
| `foundations/how-to/tune_runtime_performance.md` | changed | Candidate software/configuration/runtime-performance.md; content reconciliation in this stage. |
| `foundations/reference/api.md` | changed | Retain generated toctree; review consolidation under api/ without duplicating generated stubs. |
| `foundations/reference/index.md` | changed | Retain for now; reference router, coordinate any consolidation with api/. |
| `integrate/consume-output.md` | beta-only | Candidate software/integration/consume-output.md; retain schema guidance, verify example and older pinned data dependency. |
| `plugins.md` | changed | Retain companion package catalog and root navigation; cross-link extensibility. |
| `practitioner/advanced/modality-plugins.md` | changed | Candidate software/extensibility/modality-plugins.md; preserve audience route and external plugin version notes. |
| `practitioner/advanced/parallel_execution_playbook.md` | identical | Candidate software/configuration/parallel-execution.md; distinguish playbook from configuration reference. |
| `practitioner/advanced/use_plugins.md` | changed | Candidate software/extensibility/use-plugins.md; preserve practitioner links and trust model. |
| `practitioner/performance-tuning.md` | changed | Candidate software/configuration/performance-tuning.md; reconcile scope with runtime enablement guide; no promotion of experimental features. |
| `practitioner/task_api_comparison.md` | identical | Candidate software/integration/choosing-an-interface.md; compare public wrapper/direct lifecycle, verify example and avoid duplicating API reference. |
| `schema_v1.md` | changed | Retain canonical serialized output contract and versioned URL; no parallel copy. |
| `sections/development-integration.md` | beta-only | Retain orphan routing page; update links when destinations move. |
| `sections/maintenance-support.md` | beta-only | Retain orphan route; link troubleshooting, upgrade, migration rather than duplicate. |
| `sections/software-foundations.md` | beta-only | Retain orphan routing page; links to canonical software pages. |
| `sections/software-integration.md` | beta-only | Retain legacy redirect to software/index.md. |
| `sections/software-overview-versions.md` | beta-only | Retain legacy redirect to software/overview-versions.md. |
| `software/architecture/index.md` | beta-only | Implemented canonical architecture; official counterpart at foundations/concepts/architecture.md. |
| `software/index.md` | beta-only | Implemented canonical software landing. |
| `software/overview-versions.md` | beta-only | Implemented canonical software version overview. |
| `tasks/capabilities.md` | changed | Retain shared capability reference and current root route; verify version-specific capabilities. |
| `tasks/classification.md` | changed | Retain shared task reference/workflow; link from practice, review Tier 2 vs reference purpose before moving. |
| `tasks/index.md` | changed | Retain task/capability navigation. |
| `tasks/probabilistic_regression.md` | changed | Retain shared task reference/workflow and event semantics. |
| `tasks/regression.md` | changed | Retain shared task reference/workflow and percentile semantics. |

### Findings requiring content reconciliation before further moves

- Runtime config and runtime performance guides contained contradictory descriptions of invalid tokens as both ignored and errors, and the redaction description understated its key-based limits. Official main provides more explicit detail. Source comparison confirms **identical blobs** for `api/config.py`, `cache/cache.py`, `parallel/parallel.py`, `core/config_manager.py`, and `utils/redaction.py` under `src/calibrated_explanations/`; config manager and redaction unit tests also have identical blobs, while `tests/unit/core/test_perf_env_tokens.py` differs. Do not infer full test parity.
- Corrected the two beta how-to pages in place: since v1.1.0 malformed cache/parallel tokens raise `ConfigurationError`, unlike earlier behavior; distinguish unknown variable names; added four checked examples, clarified nested key and schema-marked redaction and ordinary-key/free-text limitations. Preserved beta-specific singleton and cross-link guidance. No source code or configuration changed. Remaining official details (including additional token/entry point examples, auto strategy and diagnostics detail) require a scoped review rather than blanket copying.
- The beta pipeline guide improves fitted-model array compatibility, positional preprocessing, and separation of training/calibration/test data relative to official. Preserve these improvements. The beta-only JSON consumer guide uses a dataset pinned in the older `ashraf-widaa/ce_doc_beta` repository and a version-captured output; verify availability, data license/provenance, schema and reproducibility before migration; do not silently repoint data or change captured results.
- Both integration guides lack explicit STD-004 entry-point tier labels and a full applicable workflow semantics note. The integration move should add the scoped Tier 2 pattern (including prerequisites/assumptions/guarantees/non-guarantees/feature-level limits and canonical internal links) and validate the runnable example, not treat file relocation as compliance.
- Explanation-structures beta text appropriately distinguishes private implementation from public use. Parameter reference has refined guard versus reject distinctions and threshold boundaries. Preserve verified beta corrections. The performance guide retains experimental feature-filtering scope; do not promote optional FAST behavior.
- Plugin catalog lacks the original official Tier 1 label in the beta. Review with STD-004 and the trust/companion package boundary. Contributor contract and generated API reference are separate authority concerns: link them instead of duplicate text.

### Recommended next bounded slice (proposal, not implemented)

Create `software/integration/` with a concise Tier 1 index and three independent task-oriented topics over time: choosing an interface, integrating pipelines, and consuming structured outputs. First migrate the **two** integration guides only, preserving old paths/anchors and beta changes. Inventory existing links from software landing, tutorials, onboarding, practitioner playbooks, contributor extending guides, API and how-to routes; update relevant tests and check the whole repository for references missed by the partial snapshot. Keep interface comparison in place pending its separate content review. Then tackle architecture internals, API reference ownership, configuration/performance and extensibility slices. Confirm this more detailed mapping before moving additional sources.

### Verification for this reconciliation

- Local partial snapshot with `PYTHONPATH=src`: direct `CacheConfig.from_env`/`ParallelConfig.from_env` probes on four invalid settings verified `ConfigurationError` and the variable/token fields; nested redaction probe verified case-insensitive key matching, ordinary-key value retention and original object unchanged. Static inspected matching config export/sensitive schema code. No real secrets used.
- Strict local incremental HTML (`CE_DOCS_BETA=true python -m sphinx -W --keep-going -b html docs <build-html>`): passed; 169 rendered pages, zero broken internal links and zero removed baseline pages via repository checker.
- Targeted software migration and pillar navigation tests: 28 passed. Partial docs test subset (excluding the unavailable-helper navigation module): 302 passed, 42 failed; same failing case IDs as the previous 298/42 run, four added compatibility tests now included. No claim of full CI or unit suite pass.
- Source paths remain unchanged in this stage. Live RTD, external linkcheck, full STD-004 review, clean full-checkout tests and future migration remain pending. Upstream, site and PR preparation unchanged. The commit for this entry is in Git history.

## Controlled design restart — Stage 1 requirements checkpoint (31 December 2026)

User requested restarting systematically, saving each stage and explicitly considering Reviewer 1 and Reviewer 3. Preserved all previous commits and the actual beta homepage/source implementation. Read the original 11-page Reviewer 1 and five-page Reviewer 3 reports from the user's saved files; grouped findings with original page references, including blocking plot-style and named-DataFrame pipeline cases, and version-specific execution limitations. Added Section 0 to [information architecture](ce-doc-information-architecture.md) v0.2: scope, audience needs, DR-01–DR-15 design requirements and reviewer traceability R1-A–J/R3-A–E, stage gates and explicit draft status. Earlier design remains visible for re-review. No reviewer item declared closed, no personal correspondence copied, no new official requirement catalogue or policy. Stage 1 saved for user review; Stage 2 begins only after approval. Public source files, runtime, site, upstream and RTD settings unchanged. Existing technical architecture and historical evidence retained. Verification: read original reports and compared the current beta head and design records; no fresh Sphinx build required for internal records-only change. Exact commit/diff in Git history.

## Stage 1 — user approval (31 December 2026)

- **Decision:** User explicitly approved Stage 1 and requested that the decision be retained in the log for later review.
- **Approved baseline:** [commit e67bdaa](https://github.com/ashraf-widaa/calibrated_explanations/commit/e67bdaa2dc19543c16fa8ca9a80e4cc626139b62), [Information Architecture, section 0](ce-doc-information-architecture.md#0-controlled-redesign-restart--stage-1-documentation-requirements), version 0.2, including scope, audience requirements, DR-01–DR-15 and original Reviewer 1 and Reviewer 3 traceability (R1-A–J/R3-A–E).
- **Decision boundary:** Approval of documentation requirements and their use as beta design inputs; it is not acceptance of current page layouts, closure of reviewer findings, full standards compliance, or official maintainer/PR approval. Reviewer items remain pending verification against current beta. The approved homepage preservation constraint remains in force.
- **Next gate:** Stage 2 — overall user-facing navigation architecture, then review and save individual page-group designs. Physical migration remains paused pending design review.
- **Change scope:** Internal design status and this audit log only; no public documentation sources, source code, upstream, site or RTD settings changed. Historical draft checkpoint remains preserved in Git history. No new build/test results claimed for an approval-only change.

## Stage 2.1 — overall navigation architecture checkpoint (31 December 2026)

- **Status:** Proposed, awaiting user review. Stage 1 approval preserved at [0c88b57](https://github.com/ashraf-widaa/calibrated_explanations/commit/0c88b579032c68df0a59c63cc3d964d4d2b71879).
- **Decision proposal:** Preserve homepage visual design, source wording and card order; maintain audience-first independent entry points, scientific two-card identity, and direct shared references. Candidate sidebar refinement brings Project & Resources forward rather than burying the evolution pillar in migration; preserve migration/upgrade access and consider moving documentation maintenance into Contributor Hub. No additional primary commercial group proposed. Alternative: keep existing sidebar grouping exactly. The sidebar proposal is not approved or implemented.
- **Saved design:** [Information Architecture v0.3](ce-doc-information-architecture.md#stage-21--overall-user-facing-navigation-architecture-draft-checkpoint), with observed source hierarchy, logical page routes, candidate sidebar structure, DR-01–DR-15 mapping and R1/R3 navigation needs. Relevant acceptance tests remain pending.
- **Evidence and limits:** Inspected current GitHub homepage toctrees, seven entry routes, audience hubs, core references, browser/installation and maintenance sources. No live RTD render/UI review; no fresh build for design-only change. No public page, folder, upstream, site, runtime or settings changes. User review of map required before next checkpoint 2.2 homepage; physical migrations remain paused.

## Stage 2.1 review amendment — Get Started and four pillar identity (31 December 2026)

- **User decision:** Remove Quick Start as a separate homepage entry; retain Get Started. DR-01 has a narrow explicitly requested exception, not authorization for a broader homepage redesign. Preserve browser/Python learning material, legacy pages and URLs. Detailed Get Started content/layout still requires review.
- **Proposed direction (not yet final titles):** Pillar 1 theoretical foundations behind CE; Pillar 2 CE library capabilities map and architectural realization; Pillar 3 how CE library can be used, by whom and for which objectives; Pillar 4 scientific/software development journey and participation. User questioned direct audience links; recommended retaining STD-004 audience-first sidebar and contextual hubs while reviewing whether homepage direct-link row is necessary. No removal of hub navigation is approved.
- Recorded in [Information Architecture v0.3.1, Stage 2.1 amendment](ce-doc-information-architecture.md#stage-21--overall-user-facing-navigation-architecture-draft-checkpoint). Overall navigation and proposed sidebar still await approval; next page review will lock exact homepage and Get Started content separately. Internal record-only change; no public sources, runtime, site, upstream or RTD changed; no new build claimed.

## Stage 2.1 review amendment — practical integration and contribution (31 December 2026)

- **User-directed refinement:** Pillar 3 focuses on using CE and integrating it into the reader's own workflow. Pillar 4 focuses on how CE evolved, its current state and how to contribute to the research/software project.
- **Design consequence:** Practical integration how-to content belongs to Pillar 3; Pillar 2 retains the capabilities map, architecture and technical interface contracts. Pillar 4 owns research and software contribution instructions and links to canonical details elsewhere. Physical files and existing URLs remain unchanged pending the technical architecture review.
- **Saved design:** [Information Architecture v0.3.2, Stage 2.1 amendment](ce-doc-information-architecture.md#h-user-review-amendment--practical-integration-versus-project-contribution-31-december-2026). Candidate names and navigation routes remain proposals; overall Stage 2.1, homepage audience-link presentation and exact layouts are not yet approved.
- **Scope:** Internal records only. No public page change, upstream PR, runtime or site change, RTD deployment or new build/test claim.

## Stage 2.1 — Pillars 2, 3 and 4 approval (31 December 2026)

- **Decision:** User requested saving the agreed working design of Pillars 2, 3 and 4. Approved scope: CE Library Capabilities & Architecture (what the library provides and how it works as software); Using & Integrating CE (practical adoption and integration); CE Evolution & Contribution (history, current state and research/software contribution).
- **Saved design:** [Information Architecture v0.3.3, Section I](ce-doc-information-architecture.md#i-user-approval--pillars-2-3-and-4-31-december-2026), superseding the provisional scope status in [cd34e18](https://github.com/ashraf-widaa/calibrated_explanations/commit/cd34e186ac249b1c5df93c4b8409d3dce1f69af4). Content directions and canonical ownership rules retained; exact public labels, detailed page trees and homepage/sidebars remain for review.
- **Next gate:** Review Pillar 1; complete overall navigation then review homepage and Get Started. No approval inferred for Pillar 1.
- **Scope:** Internal records only. No public page changes, folder moves, runtime or site changes, official PR, RTD deployment or new build/test claims.

## Stage 2.1 — Pillar 1 approval and scientific-to-software connection (31 December 2026)

- **Decision:** User explicitly approved Pillar 1 and requested that its scientific contributions explain how CE's theory is implemented in the library. All four pillars' working identities/content scopes are approved.
- **Saved design:** [Information Architecture v0.3.4, Section J](ce-doc-information-architecture.md#j-user-approval--pillar-1-and-scientific-to-software-connection-31-december-2026). Retain What & Why and How CE Works as complementary conceptual/scientific routes. Explain research contributions through their conceptual realization and observable outputs, linking deeper software architecture/API detail to Pillar 2. Preserve reviewer qualifications and canonical mode-specific semantics.
- **Next gate:** Finalize remaining Stage 2.1 navigation decisions; review homepage layout and Get Started separately. Exact public labels and detailed page layouts remain pending.
- **Scope:** Internal records only. No public documentation, folders, runtime, official PR, site or RTD changed; no new tests or reviewer closure claimed.

## Stage 2.1 refinement — shared capability framework

- **User requirement:** Pillars 1 and 2 must clearly cover scientific/core contributions, optional capabilities, data splits, wrapper-based fitting or pretrained use, and calibration by mode.
- **Design:** [Information Architecture v0.3.5, Section K](ce-doc-information-architecture.md#k-user-directed-refinement--capability-framework-shared-across-pillars-1-and-2). Distinguish conventional ML prerequisites, preparation, core CE methodology, optional scientific methods and supporting software capabilities; separate scientific explanation from technical contract and practical use. Reconcile existing capability manifest and tasks/modes material rather than duplicate them.
- **Evidence and limits:** Inspected current beta documentation sources; no fresh runtime verification, public source changes, technical migration, upstream PR, RTD deployment or reviewer closure. Four pillar identities remain approved; exact page layouts and mapping pending.

## Stage 2.1 — shared capability framework confirmation

- **Decision:** User confirmed saving the content requirement in [Information Architecture v0.3.5, Section K](https://github.com/ashraf-widaa/calibrated_explanations/blob/ee53d8a5790d4bd28f9e700062f2440d4aca6c8f/development/finished-work/ce-doc-information-architecture.md#k-user-directed-refinement--capability-framework-shared-across-pillars-1-and-2). Recorded approval in v0.3.6, Section L.
- **Scope:** Content design agreement only; retain all four approved pillar identities. Detailed navigation and layouts, version-specific capability verification and technical mapping remain pending. No public page changes, repository source migration, runtime change, RTD deployment or upstream PR.

## Stage 2.1 — figure review agreement and interactive map proposal

- **User decision:** Agreed with figure placement recommendations; remove visual redundancy and organize figures by type. Consider interactive software capability and workflow diagrams alongside static conceptual/scientific diagrams.
- **Evidence:** Original static assets audited at [e7d1628](https://github.com/ashraf-widaa/calibrated_explanations/commit/e7d16282c0ce692678939d6ae7559e39857b4249); preview [CE_Beta_Figure_Review.pdf](https://chatgpt.com/library?file_id=libfile_d9d346fa1d748191b2dd97e58bb0c846&account_id=personal), including 28 original non-decorative static images. Checked existing Sphinx extensions/templates/static JS/CSS for possible future interaction.
- **Saved design:** [Information Architecture v0.3.7, Section M](ce-doc-information-architecture.md#m-figure-design-checkpoint--approved-placement-and-interactive-capability-map-proposal). Placement/consolidation direction agreed; interactive capability explorer and future figure-type physical organization proposed, exact layout/implementation pending review.
- **Scope:** Internal records only. No figure deletion, relocation, public documentation or runtime changes, upstream PR, live RTD render or new runtime validation.

## Stage 2.1 — figure design and interactive capability explorer approval

- **Decision:** User approved the figure design and demonstrated interactive capability explorer as the working design, explicitly open to adjustment later.
- **Saved design:** [Information Architecture v0.3.8, Section N](ce-doc-information-architecture.md#n-user-approval--figure-design-and-interactive-capability-explorer). Records the complete map, mode/model preparation selection, selectable capability nodes, detail panel, static accessibility fallback, figure ownership and logical organization direction. Earlier figure audit and proposed placement retained in Section M.
- **Scope:** Approval of working design only. Exact public layout, version-specific capability eligibility/API verification, physical figure organization and implementation remain to be reviewed. No public page changes, assets deleted/moved, runtime changes, RTD deployment or official PR.
- **Next gate:** Complete remaining overall navigation/homepage design and Get Started review before physical migration.

## Stage 2.1/2.2 — partial homepage approval; project resources pending

- **User decision:** Approved proposed homepage sections except Project & Resources; requested removal of the prominent standalone calibrated interval semantics sentence. Preserve homepage visual arrangement, existing introduction, Get Started only, four learning cards, separate Commercial Services. Separate direct audience row not part of approved proposed homepage; retain hubs via navigation/context.
- **Compliance review:** Read STD-004 §5.2; Tier 1 requires a mode-specific short internal semantics pointer, so retain less intrusive contextual pointer or explicitly resolve exception before implementation; neither complete pointer removal nor standard exception is approved. Scientific canonical semantics and applicable scoped notes remain.
- **Saved design:** [Information Architecture v0.3.9, Section O](ce-doc-information-architecture.md#o-homepage-review--partial-approval-and-project--resources-discussion). Proposed Project & Resources content (including possible Citing CE card replacing Contribute shortcut) remains unapproved. Sidebar details and pointer placement pending.
- **Scope:** Internal records only. No public homepage/source changes, RTD deployment, file moves, runtime or upstream PR; no reviewer closure or compliance pass claimed.

## Stage 2.1/2.2 — beta-only semantics pointer decision and contextual resource navigation

- **User decision:** Approved beta removal of prominent homepage standalone semantics pointer and asked to retain the standards issue for future official PR. If omitted entirely, this is a beta-only deviation from STD-004 §5.2 and applicable acceptance checks, not official approval or compliance. Before official PR, restore a compliant short internal RTD mode-specific pointer or obtain explicit maintainer-approved exception/standard change. Retain canonical Pillar 1 semantics and relevant Tier 1/2/3 notes everywhere else.
- **Design:** [Information Architecture v0.3.10, Section P](ce-doc-information-architecture.md#p-beta-only-homepage-semantics-exception-and-contextual-resource-navigation). Reviewed the existing dual scientific/software glossary and combined A–Z; propose shared Core References placement, contextual first-use term links and a home shortcut, not Pillar 4 content ownership. Four-card Project & Resources inventory remains proposed for review.
- **Scope:** Beta design record only. No official PR, STD-004 alteration, public homepage changes, file movement, runtime changes or RTD deployment. Future PR action item remains open until resolved and validated.

## Stage 2.2 — homepage working design approved

- **Decision:** User agreed to homepage including Project & Resources arrangement and shared-reference glossary placement; requested sidebar-only review. Approved four card slots for Project & Resources: CE Evolution & Contribution, Citing CE, Glossary, GitHub Repository; compact license/release references. Retain all other previously agreed homepage sections and existing visual layout.
- **Saved design:** [Information Architecture v0.3.11, Section Q](ce-doc-information-architecture.md#q-user-approval--homepage-design-and-contextual-references). Sidebar proposal remains under review. Retain beta-only semantics pointer decision and unresolved future PR task in Section P.
- **Scope:** Working design approval only; no public homepage edit, folder migration, RTD deployment or official PR. Exact implementation and verification pending.

## Future PR confirmation register — STD-004 design deviations and open checks

This register records beta design decisions requiring confirmation before a future upstream documentation PR. It is not a PR preparation/submission or an official standards exception. Resolve each item with evidence and maintainer disposition before claiming compliance.

| ID | Requirement | Beta decision / open risk | Required action before official integration | Status |
|---|---|---|---|---|
| PR-CONF-01 | STD-004 §5.2, §7.2 and §7.5: Tier 1 mode-specific internal semantics pointer | User approves removing the prominent homepage sentence, including beta-only permission to omit pointer entirely; contextual semantics remain elsewhere. | Verify actual homepage and restore compliant unobtrusive pointer, or obtain explicit maintainer-approved exception/standard revision. Record evidence and decision. | OPEN |
| PR-CONF-02 | STD-004 §4.1 and §7.6: getting-started and audience hubs ahead of deep architecture | Independent audience grouping proposed for removal. Hubs retain contextual Get Started shortcuts and primary roles in Pillars 3/4. The standard does not mandate a specific heading, but contextual access alone may not satisfy navigation order. | Review implemented sidebar, accessible navigation and reader routes with maintainer; show early discovery of all three hubs, adjust ordering if required, or obtain explicit approved exception/standard revision. Record confirmation and evidence. | OPEN |

- **Design context:** [Information Architecture v0.3.12, Section R](ce-doc-information-architecture.md#r-sidebar-review--audience-order-and-api-reference-ownership). STD-004 wording inspected directly. No claim that proposed navigation already passes. Exact sidebar remains pending.
- **Reference proposal:** API Reference belongs to Pillar 2 as technical lookup, links from other routes, retain physical `docs/api/`. Glossary remains a shared reference and homepage shortcut. Do not create a separate primary reference group merely to classify reference content; user review pending.
- **Scope:** Internal records only. No official PR, STD-004 alteration, public documentation edit, runtime change, source movement or RTD deployment.

## Stage 2.1/2.2 — sidebar approval and homepage correspondence

- **Decision:** User approved sidebar that resembles homepage. Root structure: Home; Get Started; Learn Calibrated Explanations (four learning cards); Project & Resources (CE Evolution & Contribution, Citing CE, Glossary & Terminology, GitHub Repository); Commercial Services (Contact Grejna AB). Match homepage labels/order, including Glossary & Terminology. Remove independent audience and Reference group in proposed beta; API Reference under Pillar 2; retain direct Get Started audience shortcuts and contextual links to hubs in Pillars 3/4. Commercial Services is external and separate.
- **Saved design:** [Information Architecture v0.3.13, Section S](ce-doc-information-architecture.md#s-user-approval--sidebar-mirrors-homepage). Overall root navigation/homepage working design approved, deeper page maps/layouts still pending.
- **Open future PR gates:** PR-CONF-01 and PR-CONF-02 remain OPEN. Approval is beta design only, not STD-004 compliance or official maintainer approval.
- **Next gate:** Get Started layout and content. No public page changes, assets or source-folder moves, runtime changes, RTD deployment or official PR.

## Stage 2.3 — Get Started objective-based exploration and PR-CONF-02 update

- **User direction:** No direct audience-hub links in Get Started exploration section; present distinct practical options for exploring/using CE. Supersedes earlier planned direct Get Started hub shortcuts; keep audience hubs within their respective pillars and relevant contextual links there.
- **PR-CONF-02 update (OPEN):** Given the additional decision not to present direct audience-hub links in Get Started, the planned removal of early audience navigation cannot be treated as meeting STD-004 §4.1/§7.6. Before official PR, confirm rendered reader routes and obtain maintainer decision: restore early audience order/access or obtain explicit exception/standard revision. PR-CONF-01 remains OPEN. No official standards change or verification claim.
- **Draft design:** [Information Architecture v0.3.14, Section T](ce-doc-information-architecture.md#t-get-started-review--software-overview-and-objective-based-exploration). Section 3 five functional software areas, Section 4 four objective-oriented practical options, proposals for user review. No public page changes, assets or source-folder moves, runtime changes, RTD deployment or official PR.

## Stage 2.3 — Section 3 design approval and transition to Pillar 2

- **Decision:** User confirms Get Started Section 3 completed and requests onward progression to the related pillar for clear detailed explanation. Keep Section 3 a concise conceptual software overview with contextual Pillar 2 link, rather than duplicate the detailed capability and architecture documentation.
- **Saved design:** [Information Architecture v0.3.15, Section U](ce-doc-information-architecture.md#u-user-approval--get-started-section-3-and-transition-to-software-pillar). Pillar 2 entry-page sequence is a working proposal; Section 4 remains pending approval. Existing no-direct-audience-links decision and PR-CONF-01/02 remain unchanged.
- **Scope:** Design approval only; no public documentation edits, asset changes, official PR, standards changes, runtime changes or RTD deployment.

## Stage 2.3 — Correction: remove standalone software overview from Get Started

- **User correction:** Remove Section 3 entirely, rather than keep a brief software overview. All five functional areas and associated software details belong in Pillar 2. Supersedes the preceding Section 3 approval interpretation; retain the workflow introduction and contextual Pillar 2 link within Section 2. Former Section 4 becomes Section 3, Explore and Use CE, still under review. No direct audience-hub links.
- **Saved design:** [Information Architecture v0.3.16, Section V](ce-doc-information-architecture.md#v-user-correction--remove-get-started-section-3-and-consolidate-in-pillar-2). Maintain legacy anchor compatibility when implementing. PR-CONF-01/02 remain open.
- **Scope:** design only; no public source changes, RTD deployment or official PR.

## Stage 2.3 — Get Started design approval: three high-level exploration routes

- **Decision:** User approved three independent choices: Try CE without installation; Learn to install and use CE; Adopt and integrate CE (including readers coming from SHAP/LIME, calibration or conformal prediction). Keep only concise high-level card content on Get Started. Deeper tutorials, implementation and transition guidance belong in Pillar 3, with contextual links to the other pillars when necessary. New transition content remains subject to audit and later page design. No direct audience links.
- **Saved design:** [Information Architecture v0.3.17, Section W](ce-doc-information-architecture.md#w-user-approval--three-high-level-get-started-exploration-routes). Three-section Get Started design approved. Preserve legacy anchors/URLs, mode-specific semantics and companion qualifications during implementation. Earlier software overview removal remains controlling; PR-CONF-01/02 remain open.
- **Next gate:** Detailed pillar user-facing layouts and page maps, then underlying technical structure and implementation. No public page changes, repository source moves, official PR, standards changes, runtime changes or RTD deployment.

## Stage 2.4 — Pillar 1 scientific navigation hierarchy approved

- **Decision:** User approved logical scientific hierarchy: CE: What & Why and How CE Works, with progressive conceptual-to-mathematical depth. Retain canonical scientific claims and author-review qualifications, distinct software/practical/project ownership, existing assets and URL compatibility. Consolidate redundant scientific entry content and classify the mixed Shared Foundations pages by purpose rather than preserve a parallel primary route.
- **Saved design:** [Information Architecture v0.3.18, Section X](ce-doc-information-architecture.md#x-user-approval--pillar-1-scientific-navigation-hierarchy). Exact entry page layout/content, per-file mapping and verification remain pending.
- **Next gate:** CE: What & Why entry layout, then How CE Works. No public source edits, RTD deployment or official PR.

## Stage 2.4.1 — CE: What & Why entry-page design approved

- **Decision:** User approved four sections (motivation and gaps; contributions; scope and applicability; related methods), conceptual card/table layout and onward links. Retain mode-specific semantics pointer, academic concision and canonical ownership; no repeated Get Started workflow or software capability map.
- **Saved design:** [Information Architecture v0.3.19, Section Y](ce-doc-information-architecture.md#y-user-approval--ce-what--why-entry-page-layout). Final wording, evidence, render and migration verification are pending.
- **Next gate:** How CE Works entry-page layout. No public source edits, RTD deployment or official PR.

## Stage 2.4.2 — How CE Works and Pillar 1 entry-page design approved

- **Decision:** User approved the six-section methodology entry page, progressive scientific depth, canonical semantics link and figure allocation. Both scientific entry-page layouts now approved; detailed scientific content verification and physical source mapping remain pending.
- **Saved design:** [Information Architecture v0.3.20, Section Z](ce-doc-information-architecture.md#z-user-approval--how-ce-works-entry-page-layout). Preserve distinction between theory, software interfaces and practical tasks; maintain author-review qualifications and legacy anchors/URLs.
- **Next gate:** Pillar 2 CE Library Capabilities & Architecture user-facing entry hierarchy and layout. No public source edits, RTD deployment or official PR.

## Stage 2.5 — Pillar 2 lifecycle direction and cross-pillar reconciliation

- **Decision:** User requested applying the proposed lifecycle-based refinements across all four pillars and checking Get Started. Adopt theory-to-implementation-to-public-interface-to-output pattern, with functional stages and eligible optional capabilities, separate architecture/configuration/reference routes and distinct practical and contribution ownership. Keep approved root navigation and layouts; no restart.
- **Get Started check:** Current public source still contains legacy standalone software overview and two-route exploration; previously approved three-section redesign remains controlling. No additional section needed. Align high-level workflow terminology and static figure; link scientific method and software realization contextually from Section 2. Keep three practical entry cards and no direct audience links. Preserve pointer, companion qualification, legacy anchors/URLs. Update active IA summaries §3.1 and §3.3 to remove conflicting historical software-overview and pre-lifecycle wording.
- **Saved design:** [Information Architecture v0.3.21, Section AA](ce-doc-information-architecture.md#aa-user-approval--lifecycle-based-functional-implementation-and-cross-pillar-reconciliation). Detailed layout, component verification, and technical folder mapping remain pending; PR-CONF-01/02 open. No public page edits, assets, runtime changes, RTD deployment or official PR.

## Stage 2.5 — Pillar 2 entry and lifecycle depth confirmed

- **Decision:** User requested saving the recalled lifecycle-based approach. Interactive capability map is only the entry/navigation level, not a substitute for detailed functional implementation. Maintain three levels (entry map, detailed implementation, architecture/configuration/API reference), shared explanation mechanism before factual/alternative detail, consistent conceptual-to-code page template and relevant illustrative figures. Preserve cross-pillar boundaries and existing layout style.
- **Saved design:** [Information Architecture v0.3.22, Section AB](ce-doc-information-architecture.md#ab-user-approval--pillar-2-entry-map-and-deeper-lifecycle-documentation). Verify actual methods, optional behavior, asset/accessibility and source mapping later. No public source edits, assets, runtime changes, RTD deployment or official PR.
- **Next gate:** Model and Data Preparation functional implementation page.

## Stage 2.5.1 — Model and Data Preparation approved with correctness and terminology review

- **Decision:** User approved the design and requested correctness/consistent terminology. Checked actual beta wrapper, calibrated explainer, validation and config modules, API/pipeline/own-data/architecture docs and glossaries. Standardize proper training set, calibration set, independent test set, query instances, predictive model, fitted model vs calibrated runtime and actual API identifiers. Query instances are not a mandatory fourth independent dataset. Direct lower-level constructor belongs at calibration boundary.
- **Open technical finding:** Source has a calibration-time fit branch for an unfitted configured preprocessor. Do not overstate enforced training-only preprocessing; retain recommended proper-training route and review/test this branch before final guidance. OOB is a separate advanced calibration path requiring version/semantics/known-issue review. Static verification only, not runtime or release-tag validation.
- **Saved design:** [Information Architecture v0.3.23, Section AC](ce-doc-information-architecture.md#ac-user-approval--model-and-data-preparation-page-and-terminology-corrections). Next gate: Calibration. No public page edits, assets, runtime changes, RTD deployment or official PR.

## Stage 2.5.1 — Official CE terminology policy and query-instance correction

- **Decision:** User requires use of official CE documentation terminology across all four pillars, homepage, onboarding, figures, navigation, glossary and examples. Prefer authoritative official nomenclature and accepted ADRs; exact API identifiers must match the applicable version. Flag disagreements rather than introduce new formal terms.
- **Evidence:** Official main c0e336558687d81cee6e24237a1248c4fbaddb28, all 121 Markdown/RST files under docs/ scanned. No exact "query instance(s)" occurrence; "test instance(s)" and "new instance(s)" occur and X_query appears in Quick API/Alternatives. Supersede Section AC preferred “query instances” with existing official wording or plain descriptive "instances to predict or explain". Explicit official terminology guides establish probabilistic regression as user-facing term and thresholded regression as mechanism term, not separate modes. Live RTD version not verified.
- **Saved design:** [Information Architecture v0.3.24, Section AD](ce-doc-information-architecture.md#ad-user-requirement--adopt-authoritative-official-ce-terminology-across-all-documentation). Add per-page and final terminology audit. No layout change, public source edits, RTD deployment or official PR. Next gate: Calibration.

## Stage 2.5.2 — Calibration approved; newcomer readability across Pillar 2

- **Decision:** User approved Calibration design and requires Pillar 2 readily understandable to newcomers. Adopt progressive disclosure: plain-language purpose, prerequisites/first-use definitions, illustrative figure and core public interface/result, then optional behavior and implementation detail with canonical links. Keep technical depth accessible; do not assume familiarity with CE internals. Apply to model preparation and remaining functional stages. Record newcomer comprehension check as pending acceptance evidence.
- **Saved design:** [Information Architecture v0.3.25, Section AE](ce-doc-information-architecture.md#ae-user-approval--calibration-page-and-newcomer-readable-pillar-2). Core classes/source call inspected statically; remaining optional/threshold/OOB/preprocessing/guarantee verification open. Official terminology policy remains controlling. No public source edits, assets, runtime changes, RTD deployment or official PR. Next gate: Prediction.

## Stage 2.5 — Result generation and brief interpretation requirement

- **Decision:** User requires Pillar 2 to explain how CE generates results with brief theory links but software focus, and briefly interpret outputs. For each stage show input/public call, computation steps, returned object/state/type/shape/fields and a small explained result where meaningful; explain optional changes to generation/output. Detailed mathematical semantics belong in Pillar 1; full interpretation, examples, evaluation and practical use belong in Pillar 3. Preserve official terminology and newcomer readability. No navigation change.
- **Saved design:** [Information Architecture v0.3.26, Section AF](ce-doc-information-architecture.md#af-user-refinement--explain-result-generation-and-brief-output-interpretation-in-pillar-2). Apply to previous and upcoming functional stages. No public source edits, assets, runtime changes, RTD deployment or official PR. Next gate: Prediction.

## Stage 2.5 — General capability organization approval and quality gates

- **Decision:** User generally approved complete lifecycle-based capability organization and canonical inventory/interactive map, with explicit logical flow, readability, correctness and clarity for newcomers. Category/feature list is a working organization, not exhaustive verification. Record per-capability official name, mode/version/status, public interface, implementation, output, prerequisites/limits and canonical links. Cross-cutting services are not workflow steps.
- **Quality controls:** Apply newcomer-first progressive page sequence, clear figure semantics, exact official terminology, source/test/contract checks, scoped scientific meaning, short result interpretation and standalone contextual links to all lifecycle pages. Verify newcomer comprehension and inventory coverage before implementation acceptance; no pass claim.
- **Saved design:** [Information Architecture v0.3.27, Section AG](ce-doc-information-architecture.md#ag-user-general-approval--complete-capability-inventory-and-newcomer-quality-controls). Next gate: Prediction. No public edits, assets, runtime changes, RTD deployment or official PR.

## Stage 2.5.3 — Prediction design approved and quality requirements reaffirmed

- **Decision:** User requested proceeding with the same requirements. Retain mode-specific public calls, ordinary generation path, result dimensions and brief interpretation, followed by optional prediction/rejection behavior. Explicitly distinguish uncalibrated fallback from valid calibrated uncertainty, and reject decision vs returned payload. Preserve official terminology and newcomer quality gates AD–AG.
- **Saved design:** [Information Architecture v0.3.28, Section AH](ce-doc-information-architecture.md#ah-user-approval--prediction-functional-implementation-and-continued-quality-requirements). Source inspected statically; runtime, optional combination and exact release verification remain pending. Next gate: Explanation. No public page changes, assets, runtime changes, RTD deployment or official PR.

## Stage 2.5.4 — Explanation approved and cross-checked against official CE

- **Decision:** User approved shared mechanism → factual and alternative construction → output interpretation → eligible optional capabilities. Official main c0e336558687d81cee6e24237a1248c4fbaddb28 API, explanation structures, alternatives, guarded, classification quickstart, plugin, reject and semantics sources cross-checked. Preserve official alternative explanation terminology; distinguish model-response scenarios from causal/actionable or optimized counterfactual claims. Beta worked example is not claimed to be official live RTD content.
- **Saved design:** [Information Architecture v0.3.29, Section AI](ce-doc-information-architecture.md#ai-user-approval--explanation-functional-implementation-and-official-ce-cross-check). Detailed source/test checks, version eligibility, categorical alternatives and reviewer qualifications remain open. No public page edits, assets, runtime changes, RTD deployment or official PR. Next gate: Result Inspection and Refinement.

## Stage 2.5.5 — Result inspection and cross-pillar notebook-style examples

- **Decision:** User requested proceeding with existing requirements and specifically liked notebook-cell execution linked to the latest CE library version across all pillars. Adopt cross-pillar executable-example pattern where educationally useful, with distinct scientific, software, practical and contribution purposes. Maintain approved inspection/refinement layout and source checks, not an assertion of complete capability verification.
- **Evidence:** Verified branch parent 72ba885f714b1bfe6d0a71b034d039b0bd61e205; official main c0e336558687d81cee6e24237a1248c4fbaddb28. Official and beta notebook policy, notebook tree, driver and Sphinx configuration support reproducible offline execution/rendering; beta walkthrough generator produces real executed outputs, paired code-free page and notebook. RTD execution disabled by current Sphinx config; live interactive execution not established. Latest official GitHub release v1.1.3, main 1.1.4-dev, beta 1.1.2. No live RTD or PyPI check. Preserve version matching and test before any release update.
- **Saved design:** [Information Architecture v0.3.30, §AJ](ce-doc-information-architecture.md#aj-user-approval--result-inspection-and-refinement-cross-pillar-notebook-style-examples) and [Technical Architecture v0.1.1, §9](ce-doc-technical-architecture.md#9-cross-pillar-executable-examples--approved-presentation-proposed-delivery-architecture). Align with ADR-012/ADR-010 and notebook policy; open provider feasibility, environment/version alignment, runtime verification and inspection discrepancies. No public page changes, assets, runtime changes, RTD deployment or official PR. Next gate: Output Handling and Integration Interfaces.

## Stage 2.5 — Targeted notebook placement approved (1 January 2027)

- **Decision:** User approved refined distribution: no embedded notebook cells on Home/Get Started; selective scientific illustrations/experiments in Pillar 1; capability-oriented short cells in Pillar 2; full tutorials/notebooks/labs in Pillar 3; selective reproduction/testing/extensions in Pillar 4. Preserve version matching, actual output provenance, canonical ownership and fallback; label synthetic illustrations. No navigation change.
- **Saved design:** [IA v0.3.31, §AK](ce-doc-information-architecture.md#ak-user-approval--targeted-placement-of-notebook-style-examples-and-scientific-illustrations) and [TA v0.1.2, §9.1](ce-doc-technical-architecture.md#91-approved-placement-refinement-ia-ak). No public page changes, assets, runtime changes, RTD deployment or official PR. Next gate: Output Handling and Integration Interfaces.

## Stage 2.5.6 — Output handling design and latest stable output requirement (1 January 2027)

- **Decision:** User agreed to output handling stage and reiterated latest stable release code and outputs. Preserve distinct export/validation, visualization/narrative, state persistence and optional streaming/telemetry surfaces, with complete workflows in Pillar 3. Record official/beta static source evidence and remaining runtime/schema/precision checks. Latest stable GitHub and PyPI v1.1.3 verified (12 December 2026); beta 1.1.2 remains unchanged. Proposed cadence pending approval, based on existing weekly advisory notebook CI and blocking release gate.
- **Saved design:** [IA v0.3.32, §AL](ce-doc-information-architecture.md#al-user-approval--output-handling-and-stable-release-execution-requirement) and [TA v0.1.3, §9.2](ce-doc-technical-architecture.md#92-stable-release-output-provenance-and-proposed-automation-cadence). No implementation, release upgrade, RTD deployment or upstream PR. Next gate: freshness policy review, then software architecture.

## Future PR recommendation — PR-REC-01: RTD release synchronization mechanism (1 January 2027)

- **Decision:** User requested retaining release-driven RTD synchronization as a future PR recommendation, additional technical architecture decision, not a current beta implementation requirement. Status: **OPEN — proposed for official maintainer review**, not accepted upstream.
- **Recommendation:** On stable CE release, validate matching released package/source, execute examples, regenerate outputs/figures/API reference, apply release quality gates, then publish version-matched RTD; retain historical docs and distinguish development builds. Use native RTD Git integration/automation where suitable, weekly freshness checks and changed-example validation; ensure safe promotion/failure behavior. A beta fork would need separate upstream synchronization if desired later. Human review required for changed scientific/architecture claims.
- **Saved design:** [Technical Architecture v0.1.4, §9.3](ce-doc-technical-architecture.md#93-future-pr-recommendation--rtd-release-synchronization-mechanism-pr-rec-01). No change to public docs, package, CI workflows, RTD settings or deployments; no official PR. Independent of PR-CONF-01 and PR-CONF-02. Continue beta redesign without implementing this recommendation.

## Stage 2.6.1 — Software architecture page approved (1 January 2027)

- **Decision:** Preserve existing six architecture views and invariants, add conceptual overview, interactive component explorer/static fallback, dedicated calibration initialization view and source map, with progressive detail and contextual links, not duplicated functional tutorials. Selective code only for supported public interfaces. Official/beta static architecture and five core source files compared; version-specific tests and exact initialization mapping pending.
- **Saved design:** [IA v0.3.33, §AM](ce-doc-information-architecture.md#am-user-approval--pillar-2-software-architecture-layout). No public page changes, assets, runtime changes, RTD deployment or official PR. Next gate: Configuration & Extensibility.

## Stage 2.6.2 — Configuration & Extensibility and Pillar 2 overview approved (1 January 2027)

- **Decision:** Preserve approved Pillar 2 homepage/interactive lifecycle map and four onward routes. Approve Configuration & Extensibility six-topic design, separating exact reference, practical workflows and plugin contribution. Note scoped precedence exception for CE_CACHE/CE_PARALLEL, immutable process configuration snapshot, explicit enabled parallel strategy, opt-in performance and trusted compatible plugins; validate against released version. Logical hierarchy does not mandate file-per-heading. API Reference detailed grouping still pending.
- **Saved design:** [IA v0.3.34, §AN](ce-doc-information-architecture.md#an-user-approval--configuration--extensibility-and-pillar-2-homepagehierarchy). No public documentation, runtime, RTD deployment or official PR. Next gate: API Reference.

## Cross-pillar writing requirement DR-13a approved (1 January 2027)

- **Decision:** One canonical documentation structure, no separate beginner/professional paths or tabs. Mandatory conceptual-first prose progressing to functional, scientific and technical detail in every pillar, proportionate to page type. Explain meaning and prerequisites, introduce official terminology in context, preserve precise contracts and direct anchor navigation for professionals. No change to approved navigation or the distinct practical/contribution objectives. Review clarity, technical accuracy and duplication during implementation.
- **Saved design:** [IA v0.3.35, §AO](ce-doc-information-architecture.md#ao-user-approval--mandatory-cross-pillar-concept-to-technical-writing-requirement-dr-13a). API Reference layout still subject to explicit approval. No public documentation, runtime changes, RTD deployment or official PR.

## Stage 2.6.3 — Pillar 2 API Reference working design checkpoint (1 January 2027)

- **Decision:** User requested continuation following mandatory DR-13a approval. Record reviewed API homepage (two principal classes, six reference cards, shortcuts) and navigation as working design, with concept-first single reading structure; not infer explicit approval of every API detail or tested implementation. Reuse Sphinx-generated reference and retain docs/api/, consolidate logical ownership with legacy URLs intact. Verification of public surface, optional/mode/return contracts and release matching remains open.
- **Saved design:** [IA v0.3.36, §AP](ce-doc-information-architecture.md#ap-pillar-2-api-reference-working-design-checkpoint-and-transition-to-pillar-3). Pillar 2 working layout review complete, subject to further user adjustments and technical acceptance. No public changes, runtime, RTD deployment or official PR. Next gate: Pillar 3 entry page.

## Stage 2.6.3 — Final API Reference approval and Pillar 2 design completion (1 January 2027)

- **Decision:** User explicitly approved final API Reference homepage, logical navigation, content ownership and concept-first writing. Close Pillar 2 user-facing design review: overview/capability map, six functional lifecycle stages, architecture, configuration/extensibility and API reference approved. Exact physical mapping, released-version/API/execution checks, implementation, reviewer and STD-004 acceptance, RTD publication remain pending. Earlier working design AP now explicitly approved; PR-CONF-01/02 and PR-REC-01 open.
- **Saved design:** [IA v0.3.37, §AQ](ce-doc-information-architecture.md#aq-user-final-approval--api-reference-and-pillar-2-user-facing-design-completion). No public page changes, assets, runtime, CI, RTD deployment or official PR. Next gate: Pillar 3 entry page.

## Future PR recommendation — PR-REC-02: Audience hub consolidation (1 January 2027)

- **Decision:** User requested retaining consolidation of all three existing audience hubs into their respective pillars as a future official documentation PR recommendation. Status: **OPEN — proposed for official maintainer review**, not current beta implementation or upstream approval.
- **Recommendation:** Practitioner Hub into Pillar 3 (CE in Practice: Using & Integrating CE); Researcher Hub and Contributor Hub into Pillar 4 (research/reproducibility and contribution respectively). Preserve identities, discoverability, canonical content and legacy URLs/anchors; link to other pillars as needed. Expert Hub and Decision Lab remain interactive learning resources, distinct from audience hubs. Do not duplicate content or impose role-specific reading paths.
- **PR review:** Verify STD-004 and resolve PR-CONF-02 (navigation order and early audience hub access), review compatibility, reader journeys and strict build. PR-CONF-01 and PR-REC-01 remain open separately.
- **Saved design:** [IA v0.3.38, §AR](ce-doc-information-architecture.md#ar-future-pr-recommendation--audience-hub-consolidation-pr-rec-02). No changes to public documentation, navigation, hub folders, runtime, CI, RTD deployment or official repository. Pillar 3/4 detailed design reviews remain pending; no further approval inferred.

## Stage 2.7 — Pillar 3 four-section entry structure approved (1 January 2027)

- **Decision:** User explicitly approved exact labels Explore CE Without Coding; Learn to Install and Use CE in Python; Integrate CE into Your Workflow; Guides to Using CE in Practical Cases (Use Case Adoption Guides and Use Case Examples). Preserve three Get Started routes and concept-first writing; fourth route combines objective-led how-to/playbooks with curated existing examples. Detailed page layouts remain in review; audience hub consolidation is future-only PR-REC-02.
- **Evidence:** Official main c0e3365 vs beta 55f9331 complete recursive trees, official get-started/practitioner/tasks/how-to/playbooks/terminology/notebook learning-path source checks, beta route sources. Six use-case scripts identical by blob SHA; shared docs differ and require reconciliation. Preserve probabilistic regression canonical naming and mode distinction, internal semantics links and legacy URLs. No live app, execution, complete per-page audit or reviewer closure claimed.
- **Saved design:** [IA v0.3.39, §AS](ce-doc-information-architecture.md#as-user-approval--pillar-3-entry-structure-and-official-source-alignment). Next gate: detailed page design for Explore CE Without Coding and subsequent routes. No public page changes, assets, runtime, CI, RTD deployment or official PR. PR-CONF-01/02 and PR-REC-01/02 open.

## Cross-pillar content consolidation requirement DR-13b approved (1 January 2027)

- **Decision:** User approved systematic consolidation of official CE documentation and beta content in all pillars and Home/Get Started, not a Git branch merge. Inventory and compare sources, classify preserve/merge/enhance/correct/relocate/consolidate/add, maintain canonical content ownership, review conflicts against authority/released implementation, present unified readable content, save approval and verify implementation separately.
- **Saved design:** [IA v0.3.40, §AT](ce-doc-information-architecture.md#at-user-approval--cross-pillar-officialbeta-content-consolidation-requirement-dr-13b). Prior approved structures and user-facing/technical separation preserved. No public page changes, runtime, release, RTD deployment or official PR. Next gate: detailed Explore CE Without Coding source consolidation.

## Stage 2.7.1 — Explore CE Without Coding layout approved and future release refresh deferred (1 January 2027)

- **Decision:** User approved consolidated first Pillar 3 section with code-free example, Expert Hub and Decision Lab learning routes and contextual guidance. User subsequently requested a future PR to update all codes, results, figures and screenshots once the final targeted CE version is ready, superseding immediate regeneration request.
- **PR-REC-03:** **OPEN — future PR recommendation for official maintainer review.** Comprehensive one-time release readiness refresh, distinct from PR-REC-01 ongoing synchronization. Select/verify exact target release; execute all applicable code/examples/notebooks, refresh outputs, figures, screenshots and provenance; verify companion app versions independently and preserve qualifications; test build/links/semantics and retain version history. Latest stable GitHub observed v1.1.3, not an approved final target. No public page/asset changes, code result regeneration, release upgrade, RTD deployment or official PR.
- **Saved design:** [IA v0.3.41, §AU](ce-doc-information-architecture.md#au-user-approval--explore-ce-without-coding-layout-and-deferred-release-refresh-pr-rec-03) and [TA v0.1.5, §9.4](ce-doc-technical-architecture.md#94-future-pr-recommendation--comprehensive-target-release-documentation-evidence-refresh-pr-rec-03). Next gate: Learn to Install and Use CE in Python.

## Current stable and MLOSS target alignment (1 January 2027)

- **Decision:** User requested current CE version-based documentation updates with final alignment to the MLOSS journal target version. GitHub latest stable v1.1.3, official main 1.1.4-dev, beta pyproject 1.1.2 checked. Prior MLOSS planned v1.2.0; official GitHub release lookup returned 404, final target pending confirmation. Current stable is reference for reconciliation; beta version/output labels remain unchanged until migration/verification. PR-REC-03 comprehensive refresh at agreed MLOSS target remains OPEN; no immediate regeneration, manuscript or package changes, RTD deployment or official PR.
- **Saved design:** [IA v0.3.42, §AV](ce-doc-information-architecture.md#av-version-alignment--current-stable-baseline-and-mloss-target) and [TA v0.1.6, §9.5](ce-doc-technical-architecture.md#95-current-stable-baseline-and-mloss-target-alignment-pr-rec-03-refinement).

## Explicit approval — current stable and MLOSS version alignment (1 January 2027)

- User explicitly approved IA v0.3.42 §AV and TA v0.1.6 §9.5, recorded in commit `032979c32c57bb8959258e945cdf899cebc0b1cf`: current v1.1.3 stable reference and final comprehensive PR-REC-03 refresh against the confirmed MLOSS target (previously planned v1.2.0, not yet a verified release). Current beta version and historical outputs remain unchanged pending controlled migration and verification. No package upgrade, regenerated artifacts, manuscript changes, RTD deployment or official PR authorized by this approval. Continue detailed Pillar 3 review.

## DR-13b refinement — agreed retirement of redundant beta-only pages (1 January 2027)

- **Decision:** User approved removing beta-only pages absent from official CE documentation when both agree that the page lacks distinct useful purpose in the new beta. Preserve useful knowledge and reviewer improvements, not redundant historical structure/navigation. Confirm official comparison, content disposition, dependencies and necessary URL/anchor compatibility; propose and agree specific retirements before implementation; log intentional URL changes and verify build/links. No blanket requirement to keep legacy pages or unnecessary navigation, no blanket deletion authorization and no upstream changes.
- **Saved design:** [IA v0.3.43, §AW](ce-doc-information-architecture.md#aw-user-approval--retire-redundant-beta-only-pages-by-agreement-dr-13b-refinement). No public page changes or deletions in this checkpoint.

## Official-origin legacy documentation backup rule (1 January 2027)

- **Decision:** User requested preserving legacy/unused pages originating from official docs in backup folders inside beta docs/, distinct from agreed beta-only retirement policy. Archive only after content/links/approval review; preserve useful canonical material, record original source and reason, keep archived pages out of user navigation and builds. Proposed docs/_backup/official/<original relative path> and excluded manifest. Verified current conf.py does not exclude _backup; explicit exclusion and rendered build checks required at implementation.
- **Saved design:** [IA v0.3.44, §AX](ce-doc-information-architecture.md#ax-user-direction--retain-retired-official-documentation-in-a-beta-backup-area), [TA v0.1.7, §10](ce-doc-technical-architecture.md#10-official-origin-legacy-documentation-backup-area-ia-ax). No public pages moved, no folder or config changes, no upstream PR. Exact proposed convention/page inventory subject to review.

## Future PR recommendation — PR-REC-04: Retire unused official documentation pages (1 January 2027)

- **Decision:** User requested a separate PR later (not now) proposing removal of agreed unused official-origin pages backed up in beta. Status **OPEN — future official maintainer review**. Individual dispositions, consolidation evidence, original and current upstream paths, canonical replacements, compatibility/standards and strict build checks required. Do not automatically merge beta backup folder upstream or delete existing material merely because archived. No PR submitted, no pages moved/deleted.
- **Saved design:** [IA v0.3.45, §AY](ce-doc-information-architecture.md#ay-future-pr-recommendation--retire-unused-official-documentation-pages-pr-rec-04), [TA v0.1.8, §10.1](ce-doc-technical-architecture.md#101-future-pr-recommendation-pr-rec-04--reviewed-upstream-retirement-of-archived-official-pages). Other PR recommendations remain open.

## Stage 2.7.2 — Python tutorial consolidation checkpoint and PR-REC-04 confirmation (1 January 2027)

- **Decision:** User explicitly confirmed future PR-REC-04 and requested continuation. Record user-directed merger of first workflow with mode tutorials as working high-level Section 2 design (installation/setup, four mode tutorials with notebook-style execution, optional capability links); primary example mapping and individual source disposition remain proposed rather than deletion approval. No public page changes, assets, runtime, RTD deployment or official PR.
- **Saved design:** [IA v0.3.46, §AZ](ce-doc-information-architecture.md#az-pillar-3-python-tutorial-consolidation-checkpoint-and-pr-rec-04-approval). Next: Integrate CE into Your Workflow.

## Stage 2.7.3 — Integration route three-card design approved (1 January 2027)

- **Decision:** User approved Coming from Other Methods; Integrate CE with Your Models, Data and Applications (merged own-data and application/pipeline routes); Operate and Maintain CE. Preserve one coherent integration storyline, reuse official/beta implementation sources and link to Pillar 2 for canonical contracts and to practical guidance for interpretation/evaluation. No automatic monitoring or operational guarantee claims. Individual source dispositions and physical mapping remain open.
- **Saved design:** [IA v0.3.47, §BA](ce-doc-information-architecture.md#ba-user-approval--pillar-3-integration-route-consolidation). No public page changes, assets, runtime, RTD deployment or official PR. Next gate: Guides to Using CE in Practical Cases.

## Stage 2.7.4 — Practical cases and Pillar 3 user-facing design approved (1 January 2027)

- **Decision:** User approved two cards: Use Case Adoption Guides and Use Case Examples, including objective-driven guidance, scenario-driven examples and canonical ownership boundaries. Four-section Pillar 3 layout review complete; implementation and individual page dispositions remain pending. Preserve scientific qualifications and distinguish illustrative cases from validated deployments. Regulatory consolidation subject to author/legal review.
- **Saved design:** [IA v0.3.48, §BB](ce-doc-information-architecture.md#bb-user-approval--pillar-3-practical-cases-and-design-completion), commit `17d065f6bb3384043ef7e05b7ec209bd1f776726`. No public pages, runtime, assets, RTD deployment or official PR changed. Next gate: Pillar 4 Project & Contribute entry structure.

## Stage 2.8 — Pillar 4 entry structure approved (1 January 2027)

- **Decision:** User approved CE Project Evolution; Research & Reproducibility; Current State & Future Directions; Contribute to CE. Detailed layouts and source reconciliation pending. PR-REC-02 remains future-only upstream recommendation.
- **Saved design:** [IA v0.3.49, §BC](ce-doc-information-architecture.md#bc-user-approval--pillar-4-entry-structure), commit `48162639b75fed0390ebd5aa563a939e62878971`. No public pages, runtime, RTD deployment or official PR changed. Next gate: CE Project Evolution.

## Stage 2.8.1 — CE Project Evolution approved and official sources cross-checked (1 January 2027)

- **Decision:** User approved Scientific Evolution and Software Evolution cards. Official main c0e3365 and beta b711c4a trees and relevant source pages inspected. Enhance existing theory/literature and changelog reference content; keep full citations and replication in Section 2, roadmap in Section 3. Original-paper and full release chronology verification, exact physical mapping and implementation pending.
- **Saved design:** [IA v0.3.50, §BD](ce-doc-information-architecture.md#bd-user-approval--ce-project-evolution-and-official-source-cross-check), commit `a10982fb361bb8afa8417bdc9238903582116838`. No public pages, runtime, RTD deployment or official PR changed. Next gate: Research & Reproducibility.

## Cross-pillar official CE terminology preference (1 January 2027)

- **Decision:** Prefer official CE terminology wherever possible; avoid unnecessary renaming, preserve approved labels unless reviewed, verify scientific and API terms against canonical target-version sources. [IA v0.3.51, §BE](ce-doc-information-architecture.md#be-user-direction--official-ce-terminology-preference), commit `6d864b0461b12f3ea7ec15ea39f4815ebe69f726`. No public documentation changes. Next gate: Research & Reproducibility.

## Stage 2.8.2 — Research & Reproducibility approved (1 January 2027)

- **Decision:** Three cards approved: Theory & Literature, Replication Workflow, Citing Calibrated Explanations. Explicit cross-pillar non-duplication rule: canonical topic ownership and contextual links. Historical study environments remain authoritative in Studies repository. Source mapping and caveats recorded in [IA §BF](ce-doc-information-architecture.md#bf-user-approval--research--reproducibility-and-cross-pillar-non-duplication), commit `56cb4fb2ad9ebc5aea3db6397e4814adb0562422`. No public pages, runtime, RTD deployment or official PR changed. Next gate: Current State & Future Directions.

## Stage 2.8.3 — Current State & Future Directions approved (1 January 2027)

- **Decision:** Current State, Research Directions and Roadmap approved. Preserve distinction between research and release commitments; avoid cross-pillar duplication and parallel roadmap. Official/beta source cross-check and proposed consolidation recorded in [IA §BG](ce-doc-information-architecture.md#bg-user-approval--current-state--future-directions), commit `2e03521f56e13db87e86eabadf071897835d1026`. No public pages, runtime, RTD deployment or official PR changed. Next gate: Contribute to CE.

## Stage 2.8.4 — Contribute to CE approved (1 January 2027)

- **Decision:** Four cards approved; official contributor and governance sources cross-checked. Preserve generated catalogue, canonical policies, verification levels and documentation tests. Performance Harness relocation is proposed refinement, not separately approved. [IA §BH](ce-doc-information-architecture.md#bh-user-approval--contribute-to-ce-and-official-source-reconciliation), commit `920c359f22fcb035338b06d62c9e0003acb2cde1`. Pillar 4 section-level design complete. No public pages, runtime, RTD deployment or official PR changed. Next gate: whole-IA review and implementation planning.

## Stage 2.9 — Homepage Project Resources approved (1 January 2027)

- Four reference cards and lightweight release/changelog/license links approved; commercial services separate; canonical destinations, no fifth pillar. [IA §BI](ce-doc-information-architecture.md#bi-user-approval--homepage-project-resources-entry-points), commit `3ce289b123c76d3740d1bec36f91631b9cd86a96`. No public pages changed. Next: integrated architecture review and page-level mapping.

## Stage 3.2 — Cross-pillar ownership approved (1 January 2027)

- Representative official source audit and canonical ownership rules approved; IA §BJ commit `5e1cb97a0c5987fa9420ef9145d3b78a992a4f7d`. Next: complete official/beta inventory. No public pages changed.

## Stage 3.3 — Documentation inventory approved (1 January 2027)

- Official snapshot `c0e336558687d81cee6e24237a1248c4fbaddb28`: 121 Markdown/RST/notebook files; beta snapshot `24a555dc54baa2fac6b088c2c4b74f44e3024159`: 157, including 35 identical, 86 modified and 36 beta-only paths; no official source paths missing. Both trees untruncated. User approved inventory baseline. Content-level dispositions pending. Hosting recommendation: existing fork and existing RTD project; separate implementation branch proposed, not authorized or created. No public pages or RTD settings changed.

## Stage 3.3a — Independent RTD beta publication strategy approved

- Update existing GitHub beta fork; create new RTD project before official PRs; preserve existing reviewer RTD preview. Include reviewer feedback traceability in integrated validation. Supersedes prior RTD reuse recommendation. IA §BK commit `0f1dc7de1c0e5e229d79358836a6b72809032ceb`. No RTD project created yet. Next: Stage 3.4 page mapping.

## Stage 3.3b — Redesigned beta implementation branch created

- User approved new branch `docs/redesigned-beta`, created and verified from `RTD_ReviwersFeedback_Integrtaion` at `92c978fe295766524521b3def912b2a848b284bd`. Continue migration mapping and implementation on new branch only. Preserve previous branch. New independent RTD project pending; no public documentation or RTD settings changed.

## Stage 3.4 — Homepage wording refinement approved (1 January 2027)

- User approved four homepage card descriptions emphasizing what/why/how, software capabilities and component interaction, practical adoption, and project evolution/contribution. Exact wording in IA §BL, commit `a7ba8cc7c4c484061350c97aa220816f78b8b577`. Existing beta software landing page inspected. No public page changes; remaining Batch 1 mapping dispositions and implementation pending.

## Stage 3.4 Batch 2 — Approved; initial implementation

- Homepage four cards and root navigation updated in `2a36576`; Understanding CE landing in `cfd46e7`; How CE Works sequence in `b0e0bcf`. Source readback verified. Existing content retained, no deletions. Remaining deep consolidation, orphan/link audit, sidebar customization checks, example tests, Sphinx build and independent RTD deployment pending. No upstream changes.

## Stage 3.4 — Beta-first completion and later official integration

- User confirmed that the redesigned beta should be completed first; official integration and PRs happen later. The beta is the reference design, not a folder tree to copy wholesale. Future changes will be mapped onto the official structure and submitted as focused PRs with source mapping, reviewer traceability and validation evidence. IA §BN commit `14733cf624548ef8fe2d46f941197ab93f4f226a`.
- Added control records: [official integration crosswalk](official-integration-crosswalk.md) (`a099614`), [official PR plan](official-pr-plan.md) (`7fb374e`), [reviewer feedback traceability](reviewer-feedback-traceability.md) (`08c47e8`), and [integration validation plan](official-integration-validation.md) (`a089ebb`). These are planning frameworks, not completed audits. No official repository or RTD project changed; no PR submitted.

## Pillar entry points — implemented on redesigned beta branch

- Added `docs/sections/library-lifecycle.md` as the curated Pillar 2 landing page, linking to existing canonical software, task, API, configuration and architecture documentation (commit `4189b93`).
- Added `docs/sections/project-contribute.md` as the curated Pillar 4 landing page, linking to existing research, reproducibility, roadmap, contributor and governance content (commit `cecbcdaf`).
- Updated homepage cards and hidden root toctree to route Pillars 2 and 4 to the new entry pages (commit `5717f0f`). Pillar 1 and Pillar 3 entry points remain `sections/understand-ce.md` and `sections/in-practice.md`.
- Updated integration crosswalk with the implemented entry-point pattern (commit `be51a69`) and IA status/version (commit `6750e1c`).
- Checked 79 MyST `{doc}` references across the four pillar entry pages: no missing local document targets detected by path-level check. This is not a Sphinx build or a full linkcheck. Sphinx build, external links, sidebar rendering, figure and notebook execution remain pending.
- No official repository changes, PRs or RTD deployment were made.

## Correct physical structure — canonical official-aligned directories (1 January 2027)

User clarified that the four-pillar redesign must be implemented within the existing official CE documentation structure, not in a new permanent `docs/sections/` content area. Corrected the beta accordingly:

- Homepage cards now target existing canonical paths: `foundations/index.md`, `software/index.md`, `practitioner/index.md`, `researcher/index.md` (commit `01cb18c`).
- Enhanced those four official-aligned landing pages as the four reader-facing pillars (commits `5375465`, `eab1d0c`, `77a818c`, `48f7343`). Contributor instructions remain canonical in `contributor/` and are linked from Project & Contribute.
- Updated `foundations/concepts/index.md` to remove its dependency on the non-official sections route (commit `48317df`).
- Updated pipeline integration guidance for named-column DataFrame pipelines and the configured `ExplainerConfig` path (commit `962c4bc`); Quick API now explicitly distinguishes labelled fit/calibration data from unlabelled prediction/explanation inputs (commit `bdb6bd0`).
- Converted the 12 files under `docs/sections/` into orphaned legacy redirects to canonical official-aligned pages, rather than retaining them as a parallel content structure. This preserves current beta entry URLs; canonical official-origin paths remain unchanged (redirect commits recorded in branch history).
- Updated future PR plan and integration crosswalk (commits `a962eae`, `fa68ae0`) and expanded Reviewer 1/Reviewer 3 traceability (commit `b9fa371`).
- Path-level check: 97 local MyST document references across the changed canonical landing pages and selected technical/onboarding pages resolved; no missing local document targets found. This is not a Sphinx build, external link check, anchor check or runtime verification.
- Reviewer 1 and Reviewer 3 findings are mapped to canonical pages and evidence requirements. Existing beta content is not labelled target-release verified without new execution. Reviewer 1's full regression walkthrough remains independently unverified; Reviewer 3's named-column pipeline blocker requires a fresh run against the selected target release.
- No official repository changes, PRs or RTD configuration changes were made.

## Homepage introduction — approved and implemented (1 January 2027)

- User approved improving the homepage introduction while retaining the four cards, Project Resources, and overall layout.
- Updated only the introductory copy and the sentence beneath the Get started button in `docs/index.md` (commit `c0d44a462d335c2c8e1dba87867d0f56c5ed4f07`). The new introduction starts with the questions CE helps answer, then describes the open-source Python library, compatible supervised models, labelled calibration data, calibrated predictions, task-specific uncertainty and local explanations.
- Four pillar cards, destinations, Project Resources, Commercial Services, CSS, search and hidden toctree were left unchanged.
- Re-fetched the committed homepage and confirmed the expected copy and retained navigation are present. Full rendered-site/Sphinx validation remains pending.

## Approved IA layout reconciliation (2027-01-01)

User approved restoring the controlling IA Sections X–Z for Pillar 1. What & Why has four continuous content sections (three compact motivation cards only); How CE Works has six continuous content sections, not a navigation-card grid. Preserve approved figure allocation and canonical semantics. Corrective PR crosswalk entry committed as `f7f46e558fe636a11088e4c6c4d90a9cef0c9063`; it supersedes conflicting recent card-layout proposals. Future page reviews must retrieve the exact approved IA and identify genuine gaps before proposing changes. No public page changes or RTD validation in this step. Next review Pillar 2 against its approved IA.

## Migration action taxonomy and preparation review (2027-01-01)

User approved explicit retain/enhance/replace/merge/split/relocate/create/backup/remove classifications and structured crosswalk fields. Model and Data Preparation dispositions recorded in crosswalk commit `e3022b33363e8504d27b11d8fbc5c8bb9c2fadb7`. Existing official pages retained or enhanced; no removal justified; new consolidated page candidate within foundations/concepts subject to final mapping. Retrospective normalization of earlier entries remains pending. No public page changes, runtime tests or official PR. Next: Calibration.

### Calibration layout refinement — 2027-01-01

Calibration five-section layout approved; IA refinement and proposed crosswalk dispositions recorded. No public page changes or runtime validation. Next Prediction, preserve IA AH.

### Approved implementation principle — 2027-01-01

Official CE documentation is the underlying repository and technical structure; approved IA controls user-facing layout, navigation, content sequence and figures. Implement approved designs using existing official and beta content; enhance, replace, merge, split, relocate or create as justified. Avoid redundant pages, not new pages categorically. Preserve reviewer corrections and verify against target release. Do not reopen approved designs without a genuine issue. Resume Prediction content mapping; physical destinations and retirement decisions remain provisional. No public page changes in this decision.

### Approved Prediction content mapping — 2027-01-01

User approved Prediction content mapping under IA AH and the official-base implementation principle. Preserve approved five-section layout: purpose/prerequisites, public interfaces, generation, results/dimensions, optional capabilities. Official tasks/classification.md, regression.md, probabilistic_regression.md: Split + Merge; consolidate scientific semantics in P1, prediction interfaces/results/settings in P2 Prediction, explanation interfaces and multiclass explanation support in P2 Explanation, full examples in P3 mode tutorials, detailed parameters in API Reference. Retain minimal representative output examples in P2. Original task pages are retirement candidates only; decide after Explanation and P3 audits, verify content/dependencies, backup official unused pages before future retirement PR. tasks/capabilities.md Enhance; get-started/quick_api.md Enhance + Relocate; contributor/reject_policy_usage.md Enhance or Replace + Relocate subject to contract verification; beta software/architecture/index.md Split + Enhance; calibrated_interval_semantics.md Retain. Physical mapping pending; no automatic creation of prediction.md. Verify binary/multiclass endpoint dimensions, interval summary, threshold event semantics, reject payload/source_indices and target release behavior. No public page changes, runtime tests or retirement. Next review Explanation under IA AI. This supersedes earlier provisional Prediction dispositions.

## Approved architecture implemented on a clean baseline — 1 January 2027

**Branch:** `docs/approved-architecture-beta` from `92c978fe`. **Documented CE version:** 1.1.2 (unchanged). **Official baseline inspected:** `upstream/main` at `c0e33655`, latest stable v1.1.3.

| Stage | Completed work | Main files |
|---|---|---|
| 1 Homepage and sidebar | Four approved cards, one Get started action, four resource cards, mirrored sidebar | `docs/index.md`, `docs/_templates/` |
| 2 Get started | Three approved sections; refined `ce-adds-to-workflow` in both sizes | `docs/get-started/index.md`, `docs/_static/figures/ce-adds-to-workflow*.svg` |
| 3 Understanding CE | Landing page, *CE: What & Why* (four sections), *How CE Works* (six sections) | `docs/foundations/` |
| 4 CE Library Lifecycle | Explorer, six stage pages, architecture with calibration view and component explorer, configuration, API landing page | `docs/software/`, `docs/api/index.md` |
| 5 CE in Practice | Four sections; tutorials by mode; optional capabilities; integration, operation, adoption and use-case pages | `docs/practitioner/`, `docs/tutorials/` |
| 6 Project & Contribute | Four sections; scientific and software evolution, current state, extending, community, governance | `docs/researcher/`, `docs/contributor/`, `docs/foundations/governance/index.md` |
| 7 Shared references | Glossary and citation unchanged and linked; one canonical API reference | |
| 8 Navigation cleanup | One sidebar parent per page; stale *QuickStart* and journey labels replaced | several |

### Baseline comparison

| | Official `c0e33655` | Reviewer beta `92c978fe` | Approved target | Redesigned preview `69accc5b` (reference only) |
|---|---|---|---|---|
| Entry | Audience hubs | Quick Start plus four topic cards | One Get started action and four pillars | Four pillars |
| Sidebar | By audience and topic | Five caption groups, 16 entries | Mirrors the homepage | Mirrors the homepage, without the GitHub entry |
| Functional detail | Spread over tasks and how-to pages | Architecture page and task tables | Six lifecycle stages | One overview page |
| Capability map | Table | Static SVG | Interactive explorer with a static version | Initial explorer |
| Newcomer material | Limited | Browser guide, CE by Example, walkthrough | Retained and routed | Retained |
| Version | 1.1.4-dev; 1.1.3 stable | 1.1.2 | Labelled 1.1.2 until PR-REC-03 | 1.1.2 |

### Page dispositions

| Action | Pages |
|---|---|
| Create | `foundations/what-and-why`, `foundations/how-ce-works`, `software/functional-implementation/*` (7), `software/configuration-extensibility`, `tutorials/optional-capabilities`, `practitioner/{integrate-ce,operate-and-maintain,adoption-guides,use-case-examples}`, `researcher/{scientific-evolution,software-evolution,current-state}`, `contributor/{community,extending/index}` |
| Replace in place | `index`, `get-started/index`, `foundations/index`, `software/index`, `api/index`, `practitioner/index`, `tutorials/index`, `researcher/index`, `foundations/governance/index` |
| Enhance | `software/architecture/index` (six views retained, one added), `get-started/coming-from-shap-lime`, `contributor/index` |
| Redirect | `sections/{understand-ce,how-ce-works,in-practice,project-evolution}` forward to canonical pages and keep the URL fragment |
| Relocate (navigation only) | How-to, tutorial, configuration and contributor pages. No file moved. |
| Backup, Remove | None |

### Findings for maintainers

Observed while running CE 1.1.2. None was changed in the library.

1. `filter_features()` raises `TypeError` in all four modes, for factual and alternative explanations. `explanation.py` is unchanged in v1.1.3.
2. `examples/use_cases/financial_risk_assessment.py` prints the probability of exceeding a threshold (column 0) beside the bounds for *not* exceeding it. The estimate (0.083) then lies outside the printed range (0.909 to 1.0).
3. All-class narratives in `iris_multiclass_all_classes.py` name another class ("Class 0" is described as *versicolor*).
4. Column names of a DataFrame are not adopted by `calibrate()`.
5. Multiclass bounds above 1 with default normalization were reproduced (SR-13, still open).

Unresolved: public preview, CE-author confirmation of the open scientific statements, and the release refresh (PR-REC-03).

## User review of the public preview (1 January 2027)

- **User feedback:** The interactive figures in CE Library Lifecycle are not wanted. The left and right bars are not wanted in their current form. Browsing must be easy on every device. Cross-check the content with the current beta (`docs/two-path-fixes-20261127`, commit `cad1c79`).
- **Decision:** This supersedes the explorer approval (Stage 2.1, IA sections M and N). Both explorers are replaced by a static figure and tables.
- **Navigation (assistant proposal, open to review):** main sections in one top bar; left column lists the current section only; no right column, "On this page" stays under the top bar; one menu drawer below 63em.
- **Content restored from the current beta:** task-to-page table, reading order for Understanding CE, guides by goal, and the call for each prediction mode.
- **Not restored:** `build_narrative_spec` and related text. That API is in the current beta's development source but not in CE 1.1.2.

## Reconciliation with the design conversation (1 January 2027)

The user supplied the full design conversation (Pillar 1 to Pillar 3, Section 3) and asked for it to be followed. Later approvals in this record (names and card wording in BL, BI) still take precedence.

- **Get started:** calls removed again. The page stays conceptual, as approved.
- **CE Library Lifecycle:** each stage now states what it does, the call, the result and the options. Prediction calls by mode are listed once, here.
- **CE in Practice:** the extra goal table was removed. Use Case Adoption Guides is the single home of goal-based guidance.
- **Tutorials:** the Diabetes example is the recommended first tutorial. The two breast-cancer examples are complementary.
- **API Reference:** concept first, then the two explainer classes side by side in code (run with CE 1.1.2).
- **Glossary:** links to the terminology guide.
- **Top bar and menu:** a Resources menu mirrors the homepage's Project Resources and Commercial Services.
- **Superseded:** the interactive explorers approved in M, N and AM, by the user's review of the public preview.

## CE 1.1.3 and visible position in both sidebars (2 January 2027)

- **User direction:** use the latest CE version, 1.1.3, and show both sidebars. The left one marks the current page among the homepage entries. The right one shows the page title and all sections, and marks the section being read.
- **Version:** the branch now holds the released 1.1.3 source and release files, taken unchanged from the official tag `v1.1.3`.
- **Evidence:** the Python blocks of 69 pages and six use-case scripts ran against both tags. The printed output was identical. Blocks that are fragments and need context from the reader were not executed. The two 1.1.3 corrections (#277 and #281) were confirmed by running them. `filter_features()` still raises `TypeError` in 1.1.3.
- **Not repeated:** Expert Hub and Decision Lab screenshots, and the repository notebooks. They stay under PR-REC-03 for the MLOSS target version.
- **Supersedes:** the section-only left list and the removed right column of 1 January 2027.

## Get started and side trips (2 January 2027)

- **User direction:** open Get started with what CE adds to the workflow, with the former "What does CE provide?" merged into it in short form. A link to an explanation in another pillar is a temporary visit: the left sidebar keeps showing the main page, the right one shows the sections of the visited page and the way back.
- **Get started:** two sections instead of three. This supersedes the three-section layout in the information architecture (section 3.1). Old anchors are kept.
- **Side trips:** `docs/_static/ce-trail.js`. Starts only from a link in the text to another section. Cards, sidebar, top bar, breadcrumb and previous/next links are ordinary navigation. State is kept per browser tab and nothing is sent anywhere. Without JavaScript, links work as usual.
- **Correction:** the right sidebar now also lists subsections.
