# CE beta documentation technical architecture

**Status:** Working design baseline, implementation partial; proposed destinations are not completed migrations.  
**Version/date:** 0.1.8 — 1 January 2027 (future PR retirement review for archived official pages)  
**Scope:** Reviewer beta branch `RTD_ReviwersFeedback_Integrtaion`; documentation source and delivery system, not CE runtime architecture or a new engineering standard.  
**Companion:** [Information architecture](ce-doc-information-architecture.md) · [Migration log](ce-doc-beta-migration-log.md).

## 1. Purpose, authority and standards adoption

This design realizes the reader-facing architecture in maintainable Git-versioned source. It separates canonical explanatory content, navigation, generated reference material, assets, configuration and verification. The existing official repository policies remain authoritative, including [Contributor instructions](../../CONTRIBUTOR_INSTRUCTIONS.md) and [Development map](../README.md).

| Reference | Authority | Technical adoption | Acceptance evidence |
|---|---|---|---|
| [ISO/IEC/IEEE 26514:2022](https://www.iso.org/standard/77451.html) | External international standard | Link information requirements to maintained source locations, navigation and format; keep lifecycle/revision controls, distinguish planned from delivered. | Source-to-route map, maintainability/review records, rendered output checks (TA-01, TA-02, TA-09). Public scope consulted, not full ISO compliance assessment. |
| [Diátaxis](https://diataxis.fr/) | External framework | Place canonical documentation by CE subject and classify content type per page; route through MyST links/toctrees, not duplicate text or forced four-folder tree. | Content owner/type inventory and duplicate review (TA-01, TA-03). |
| [Docs as Code](https://www.writethedocs.org/guide/docs-as-code/) | External practice | Git commits, Markdown/RST, reviews, dependency checks, automated builds and preview evidence; maintain migration record. | Verifiable commit/diff, builds, tests, preview and future review (TA-04–TA-10). |
| [STD-004](../standards/STD-004-documentation-audience-standard.md) | Active CE engineering standard | Audience hubs remain discoverable; explicit tier labels and canonical semantics links remain resolvable. Technical navigation tests supplement, not replace, scientific/content review. | Navigation and changed-page audit (TA-03, TA-08). |
| [ADR-012](../adrs/ADR-012-documentation-and-gallery-build-policy.md) | Accepted CE decision | Sphinx strict HTML, linkcheck, accurate public API reference, notebook/example rendering, appropriate optional dependencies; advisory on everyday mainline, blocking on release/stable. | Distinct evidence for builds, external linkcheck and examples (TA-04, TA-06, TA-07). Beta chooses local strict HTML as a migration gate without changing official CI policy. |
| [ADR-021](../adrs/ADR-021-calibrated-interval-semantics.md) | Accepted CE decision | Protect semantics labels/anchors, reference stable API outputs and preserve mode-specific descriptions through moves. Queries and percentile limits must remain accurate to the version. | Canonical semantics and API review, unchanged runtime, preserved routes (TA-03, TA-05, TA-08). |

External sources inform design; internal accepted ADRs and active standards have governing authority. No standards amendments, release scope changes or ISO certification are proposed. A conflict goes to maintainers.

## 2. System context (observed architecture)

```text
CE repository (Git)
  docs/ handwritten instructional and reference source
  src/calibrated_explanations/ public Python interfaces and docstrings
  examples/ and notebooks/ reproducible examples and source material
  root metadata, change history, roadmap, citation and license
  scripts/docs/ generators and verification tools
             |
  Sphinx + MyST + autodoc/autosummary + configured extensions
  docs/conf.py, docs/requirements-doc.txt, root .readthedocs.yaml
  templates / assets / toctrees / links
             |
  versioned HTML, generated API references, examples and search
             |
  Read the Docs preview and eventual official publishing
```

Actual configuration at baseline: Sphinx master document `index`, MyST, autodoc/autosummary, numpydoc, nbsphinx, sphinx-design, Mermaid and other configured extensions. `docs/conf.py` adds repository `src/` to the Python path and resolves the installed distribution version, falling back to package version; version labels must be checked, not assumed from the branch name. Root `.readthedocs.yaml` selects `docs/conf.py`, Ubuntu 22.04, Python 3.11 and `docs/requirements-doc.txt`. Do not modify these solely to rearrange content.

## 3. Baselines and proposed content layout

Historical comparison: official main `c0e336558687d81cee6e24237a1248c4fbaddb28`; initial beta `665fea7823ae6229032f71e973f785077bbcac7f`. Official tracked docs inventory 123 blobs (121 Markdown/RST); beta 191 (152 Markdown/RST). Different code/version baselines; not a current upstream inventory. Current software-slice implementation `b682b1ad14508ae640ce4a3e5fbba6d7a5deddd5`. See migration log for changes since the historical baseline.

Target logical content roots (not an exact current tree; no speculative empty directories):
```text
docs/
  index.md
  get-started/              orientation and first-experience routes
  foundations/              scientific foundations; canonical semantics
  software/                 software overview, architecture, integration
    index.md                implemented
    overview-versions.md    implemented
    architecture/index.md   implemented
  api/                      retained technical API reference
  user-guide/               proposed practical content organization
  project/                  proposed research/evolution/contribution content
  _static/                  styles, scripts, media and generated assets
  _templates/               render templates
  _autosummary/             generated/maintained reference stubs per build policy
  conf.py
  requirements-doc.txt
```

Existing substantive/legacy directories remain until reconciled: `sections/`, `practitioner/`, `researcher/`, `contributor/`, `tutorials/`, `tasks/`, `integrate/`, `foundations/how-to/`, `foundations/governance/`, `appendices/`, `glossary/`, `maintenance/`, `migration/`, `upgrade/` and other current files. Retain the audience identities and links even when topic ownership changes. Proposed moves of researcher/contributor roots need explicit reconciliation with repository governance, current instructions, links and generated indexes; do not silently override canonical paths. Shared resources such as glossary, citation, schema and migration pages need a deliberate ownership decision; not all are assigned a new location. `site/` is a distinct existing surface and out of scope. No new root-level repo directory is proposed.

## 4. Source-to-navigation mapping and ownership

Paths relative to `docs/`. One authoritative detailed source per topic; audience hubs and other pillars can link as needed.

| Reader route | Current canonical entry | Intended ownership / future path (proposal unless implemented) |
|---|---|---|
| Home | `index.md` | retain approved layout and wording |
| Get started | `get-started/index.md` | retain orientation root; reconcile legacy aliases |
| Scientific What & Why | `sections/understand-ce.md` | foundations motivation/introductory subroute |
| Scientific How CE Works | `sections/how-ce-works.md` | foundations method route; retain canonical semantics path or preserved equivalent |
| Software | `software/index.md` | implemented; expand only after dependency audit |
| Architecture | `software/architecture/index.md` | implemented; detailed component views |
| API reference | `api/index.md` | retain `api/`, generated object references and explicit output contracts |
| Practice | `sections/in-practice.md` | proposed `user-guide/`; tutorials and objective-focused how-to ownership |
| Project | `sections/project-evolution.md` | proposed `project/`; evolution, research, participation, resources |
| Audience hubs | `practitioner/index.md`, `researcher/index.md`, `contributor/index.md` | retain direct audience navigation; link to canonical topics |
| Core references | `foundations/index.md`, `tasks/index.md`, `api/index.md` | preserve distinct reference roles; avoid second sidebar parent |
| Project resources and commercial services | home/project links | canonical resources, separately labeled commercial external link |

Sphinx `toctree` expresses reading hierarchy independently of physical file depth. Root groups and links implement information architecture. Prefer MyST doc/ref cross-references with durable labels; relative Markdown/HTML and generated links require coordinated checks. A sidebar topic has one intended canonical parent unless an explicitly justified exception exists; ordinary cross-links are not parents. Keep legacy orphan pages out of primary navigation. Never duplicate a detailed page merely to create another route.

### 4.1 Canonical science, software and workflow boundaries

- `foundations/concepts/calibrated_interval_semantics.md`: full statistical semantics, tiered links. Do not copy lengthy blocks into landing pages or move without cross-reference and policy checks.
- `software/architecture/index.md`: conceptual/implementation architecture and runtime execution; `api/` owns public signatures and output contracts, `schema_v1.md` serialized contract. Do not create competing reference tables with different versions.
- Tutorial sources own executable workflows; interpretation and task guides own practical instructions. Get started introduces lifecycle and links to these sources.
- Project pages link to sources of governance, root history, roadmap, citation and licensing. A historical narrative must be sourced, not guessed from planned work.

## 5. Dependencies and source-of-truth management

| Dependency outside/inside docs | Role | Change rule |
|---|---|---|
| `src/calibrated_explanations/` | Python interfaces, implementation and docstrings consumed by API references | Verify import, signatures, methods, result properties and versions; no runtime modifications for this migration. |
| `examples/`, `notebooks/` | Executable examples, captured outputs | Verify provenance and version; keep examples runnable; distinguish illustrative examples from validated deployments. |
| `scripts/docs/build_quickstart_walkthrough.py` | Walkthrough, CE-by-example, notebook and figures | Update source paths, generated links and relevant tests together. Legacy walkthrough links still intentionally reach compatible redirects in software slice 1. |
| `scripts/docs/build_quickstart_figures.py`, `build_try_in_browser_figures.py`, `capture_browser_quickstart.py` | Figure generation and browser captures | Audit source and asset paths, regenerate only when necessary; keep screenshots and captions aligned. |
| `scripts/docs/build_capability_map.py` | Capability figure | Preserve generated asset/reference relationships and source authority; do not invent capability claims. |
| `CHANGELOG.md`, `ROADMAP.md`, `CITATION.cff`, `LICENSE`, `CONTRIBUTING.md`, governance files | Release/history, citation, licenses and participation | Link/include authoritative content. Do not maintain unsynchronized copies or change official plans. |
| `docs/_static/`, `docs/_templates/`, `docs/_autosummary/` | Assets, layout, generated or maintained API stubs | Inspect generation and repository tracking rules; don't hand-edit generated output without appropriate source change. |
| `docs/conf.py`, `docs/requirements-doc.txt`, `.readthedocs.yaml`, workflows | Render/dependency/publish infrastructure | Leave unchanged unless needed; check coordinated build, version and CI impacts. |
| `tests/docs/`, `scripts/docs/check_internal_links.py` | Navigation, source/path expectations and rendered checks | Update nearest tests with new canonical targets and legacy compatibility; baseline pre-existing failures; do not weaken behavior assertions to hide failures. |
| `development/`, `skills/`, generated indexes and contributor policies | Internal CE engineering authority | Audit references to moved paths; canonical standards/ADRs and generated discovery must not be independently rewritten. |

This is a dependency classification, not a fully enumerated audited move list. Earlier selected-text scan found 1,092 resolvable reference occurrences, 1,021 connected to proposed moves across 112 documents. Occurrences are review candidates, not broken links. Re-scan each slice including dynamic generation, notebooks, assets, references outside docs and release differences.

## 6. Migration protocol and compatibility

For every proposed move: identify canonical owner and target, record old URLs and anchors, inspect versioned scientific content and reviewer corrections, identify inbound/outbound links and source/generator/test dependencies, then migrate in one bounded slice. Maintain a plain fallback link plus approved redirect mechanism where a legacy source remains. Preserve fragment semantics (including explicit labels), query string and historical URLs. Verify both old and new rendered destinations; no blind bulk rename or duplicate canonical content. Review redirect behavior with and without JavaScript and on RTD; do not equate static link checking with browser behavior.

Completed slice 1:
| Previous | New canonical | Behavior |
|---|---|---|
| `sections/software-integration.md` | `software/index.md` | orphan legacy compatibility page; content anchors and query/hash redirect |
| `sections/software-overview-versions.md` | `software/overview-versions.md` | same pattern |
| `foundations/concepts/architecture.md` | `software/architecture/index.md` | same pattern |

No historical pages removed in this slice. All 35 migrated content IDs preserved in canonical pages in local rendered check. Keep old generated walkthrough links temporarily; synchronize generator before retiring routes. Live RTD redirect behavior is pending.

## 7. Build, verification and lifecycle

Use Docs as Code for versioned plain-text source, bounded commits, reproducible preview, review and evidence. Follow ADR-012's advisory everyday OSS vs blocking release/stable distinction; the beta local strict build is an additional migration checkpoint, not a new official gate. Use the actual build environment/dependencies, preferably a clean full checkout.

| ID | Requirement / source | Verification and observed status at baseline |
|---|---|---|
| TA-01 | ISO scope; Diátaxis — explicit ownership and traceability from reader routes to source | Mapping above; full semantic duplicate audit and classification pending. |
| TA-02 | ISO scope; Docs as Code — separate content, infrastructure, version labels and upstream/beta baselines | Config/source reviewed; clean build and version-by-example review pending. |
| TA-03 | STD-004; ADR-021 — preserve audience-first order, tier labels, semantics and canonical links; no duplicate parents | Historical 24 navigation tests passed; run current targeted tests plus per-page STD-004 audit. |
| TA-04 | ADR-012; Docs as Code — render HTML without warnings | `CE_DOCS_BETA=true python -m sphinx -W --keep-going -b html docs <build-html>` passed in partial local snapshot. Clean full checkout pending. |
| TA-05 | Docs as Code — preserve old URLs, anchors and local links | `python scripts/docs/check_internal_links.py <build-html> <baseline-html>`: 169 pages, 0 broken, 0 removed, 3 new; baseline anchor comparison no lost content IDs. 28 targeted migration/navigation tests passed. Browser behavior pending. |
| TA-06 | ADR-012 — linkcheck | `python -m sphinx -b linkcheck docs <linkcheck-build>`; external and ignored link review pending. Local internal-link check is not external linkcheck. |
| TA-07 | ADR-012; STD-004 — examples/API accuracy | Verify API signatures and version-specific output, execute appropriate headless seeded examples, render notebooks with configured tooling; suitable datasets/runtime per ADR-012. Full validation pending. |
| TA-08 | STD-004 §7; ADR-021 — content/semantics and reviewer acceptance | Review all seven criteria, mode-specific content, tier labels, non-guarantees and routes; track reviewer disposition. Not fully assessed. |
| TA-09 | ISO scope; Docs as Code — real publication preview | Build correct branch/version in RTD; inspect landing/layout, responsive navigation and old deep URLs with/without JS; pending. No settings changes authorized. |
| TA-10 | Docs as Code; CE contributor rules — regression and traceable review | Historical partial docs test run before/after slice: 298 passed, 42 same existing failures; separate 28 targeted passed. Full checkout tests and `make local-checks-pr` pending; do not claim clean CI. |

Use appropriate repository checks for any edited policy/index surfaces; do not edit those surfaces in this design update. Before a future PR, refresh comparison against current official main, review diff and scope, reconcile baseline failures, perform relevant full repository checks, record rendered preview and reviewer decisions. Separate beta-only design records from intended upstream change when preparing review. No upstream PR or official release-plan modification is authorized now.

## 8. Maintenance contract for subsequent beta stages

Each completed slice updates [migration log](ce-doc-beta-migration-log.md) with commit, affected paths, old-to-new mapping, adopted standards/design IDs, reviewer disposition, evidence and residual issues. Update these design records when an approved design decision changes; use Git history instead of duplicating implementation details. Explicitly label target vs implemented state. Design acceptance depends on verification, not just standard references.


## 9. Cross-pillar executable examples — approved presentation, proposed delivery architecture

User-facing decision: IA §AJ. Use one canonical example source per example, linked or rendered into suitable pages across all pillars. Public page layout remains independent of physical notebook location. Preserve root `notebooks/`, reuse existing notebook driver and policy, and audit the beta walkthrough generator before extending its pattern; exact directories, manifests and generators remain implementation design decisions. Existing generated beta notebook under `docs/_static/notebooks/` is a downloadable artifact, not a second canonical editable source. Avoid manual edits to generated outputs.

Proposed pipeline: canonical notebook/cells + explicit dependency and CE version metadata → clean seeded headless execution → actual output, plot and notebook artifacts → Sphinx page snippets/downloads/static fallback → optional live execution route if separately validated. Check all generated page links, mobile/keyboard access, accessible text output, clean-kernel run order, correct scope of mode/optional APIs and matching output provenance. Browser execution is not provided by static RTD builds; evaluate compatible isolated sandbox or hosted notebook only after feasibility, dependency support, privacy, security, cost and availability review. No execution of arbitrary code on the RTD server, no user data required for demonstrations, no core dependency expansion. Keep download/local execution and static output usable without external provider.

Official `docs/contributor/notebook_policy.md` governs `notebooks/`: headless execution, fixed seeds, light data loading (≤5 s), [notebooks,viz] extras, default 30 s/cell and 300 s/notebook driver ceilings; ADR-012 separately specifies example runtime and advisory mainline vs blocking release gates. Respect both, do not redefine them. Reuse `scripts/docs/run_notebooks.py` structured status/skip report, with separate validation for generated snippets outside its scope; do not count skipped notebooks as passes. RTD and linkcheck disable nbsphinx execution in both checked conf.py files; do not infer real-time execution from rendered cells. Beta walkthrough generator uses nbclient and generates paired page and notebook from executed cells; validate its versions and outputs before reuse.

Version-matched execution: verified GitHub latest official release v1.1.3, official main 1.1.4-dev, beta pyproject 1.1.2 as at 31 December 2026. Preserve historical version builds and pin released dependency/environment per docs release; development content identifies commit and version. Latest-stable route updates only after version alignment, regression/CI execution and published-output verification; separate upgrade review required. No package upgrade, RTD deployment or provider implementation in this amendment. TA-07 remains open; extend its evidence with per-example source/version, run status, generated artifact hashes or equivalent traceability, and rendered fallback/execution check.


### 9.1 Approved placement refinement (IA §AK)

Apply the shared execution pipeline only where the approved page purpose warrants it: no notebook cells on Home/Get Started; optional scientific experiments and interactive illustrations in Pillar 1; short capability cells in Pillar 2; complete notebooks/labs in Pillar 3; selective research reproduction, tests and extension examples in Pillar 4. Distinguish browser illustrations, verified precomputed outputs and actual live execution. Do not duplicate underlying notebook sources or introduce a new navigation group. No provider, dependency, runtime or deployment changes; implementation and validation still pending.


### 9.2 Stable-release output provenance and proposed automation cadence

User required current stable release code/outputs (IA §AL); GitHub release v1.1.3 and PyPI latest v1.1.3 verified 1 January 2027. Do not silently align current beta runtime/package; exact latest-stable version is a separate migration/test step. Proposed for review: detect official stable release (GitHub and PyPI agreement, excluding prerelease/yanked candidates), install exact published package in clean isolated environment with pinned dependencies, verify importlib.metadata version and import location, run all applicable canonical notebooks/cells, regenerate outputs/figures from those runs, validate API/schema/scientific claims and render/compare documentation before promoting. Record package, dependencies, datasets/seeds, source revision, execution date, status and artifact provenance in manifest. Do not present failed/skipped unverified results as current; preserve last verified version-labelled snapshot until passing update. Existing official scheduled workflow runs weekly Monday 03:00 UTC in advisory mode, release notebook gate blocking per ADR-012/notebook policy. Proposed cadence: on new stable release detection, weekly freshness/health check, affected example changes on PR/commit and manual rerun when needed; no scheduling/CI/provider changes authorized by this record. Historical versioned pages stay pinned; no per-page-view server execution; optional user-run cells use matching environment. No claim that official weekly workflow detects new PyPI releases or regenerates beta content today.


### 9.3 Future PR recommendation — RTD release synchronization mechanism (PR-REC-01)

**Disposition:** User approved retaining this as a recommendation for future upstream PR review (1 January 2027), not as a requirement to implement in the current beta. No maintainer approval or current RTD configuration verification is implied.

Recommend release-driven, version-aware continuous documentation deployment: detect a new official stable CE release, confirm released package and matching source/tag, run version-pinned examples and applicable release checks, generate actual outputs/figures and API reference from matching source/runtime, and build/publish corresponding RTD documentation only after successful validation. Preserve earlier release snapshots and keep development previews distinct. Stable visitor entry should follow the most recent validated stable release. Use RTD's native Git integration, release tags, version rules and build triggers where compatible with the upstream release process; verify promotion order and failure behavior so a newer unvalidated tag cannot be presented as a verified release. Retain the last verified, correctly version-labelled snapshot on failures. Human review remains necessary for scientific/architectural changes.

Propose release-event checks, affected-example CI on documentation/example changes, weekly freshness checks (reuse existing official advisory notebook workflow where appropriate), and on-demand reruns. The separate beta fork cannot assume automatic receipt of upstream release tags; if ongoing beta synchronization is later desired, review a controlled upstream sync process independently. No automatic upstream merge, package upgrade, tag, branch, CI, RTD setting, deployment or provider changes authorized now. Do not change the existing beta preview URL/default.

References for future implementation review: [RTD versions](https://docs.readthedocs.com/platform/stable/versions.html), [RTD continuous deployment](https://docs.readthedocs.com/platform/stable/continuous-deployment.html), [RTD automation rules](https://docs.readthedocs.com/platform/stable/automation-rules.html), CE ADR-012 and notebook policy. Review actual official RTD integration, release workflow, permissions, build promotion/rollback, version retention, and example provenance with maintainers before implementation. This recommendation is separate from the STD-004 PR confirmation gates.

### 9.4 Future PR recommendation — comprehensive target-release documentation evidence refresh (PR-REC-03)

**Disposition:** User approved recording a future PR recommendation, to be undertaken only when the final target stable CE release is selected and ready. Do not regenerate or publish assets now against merely the current latest version. This is a one-time comprehensive readiness/acceptance exercise, separate from ongoing synchronization PR-REC-01. No upstream PR has been opened.

- Agree exact target release/tag, matching PyPI package, source revision and dependency constraints with maintainers; distinguish development or companion services. Use isolated reproducible environment, record package version/import location, dependencies, datasets, seeds and date.
- Audit every published code snippet/tutorial, example, notebook, command, API signature, parameter and expected output across relevant docs; reconcile with target source, run applicable code and notebook suites, regenerate numerical tables, results and actual figures from canonical executions, update linked/downloadable notebooks and generated pages together. Label each example/output/figure with version or traceable provenance; differentiate conceptual illustrations from executed results.
- Recheck Expert Hub and Decision Lab live workflows and capture current screenshots only when deployed product/backend version is verifiable and appropriate. CE Enterprise is a distinct companion product; report its own version and date, not the OSS release. If a browser deployment cannot be aligned to or verified against the target, keep an accurately dated and qualified capture or defer the screenshot, never fabricate or relabel. Review annotations, units, mode-specific semantics, alternative/guard/reject behavior and accessibility.
- Validate links, anchors, strict Sphinx build, generated API references, tests, rendered visuals, output consistency, reviewer feedback and STD-004. Produce an evidence manifest of source/asset/version/run status and residual exceptions; do not promote failures or unverified outputs as current. Preserve historic release snapshots, beta URL and official PR review boundary.

No public docs, figure/screenshot, CI, package version, deployment or RTD setting changes authorized by this decision. Latest GitHub stable observed v1.1.3 is not a target-version selection. Initial live Expert Hub About page exposed an installed library version check but did not yet provide a verified deployed version during inspection; no version claim or screenshot refresh is made.

### 9.5 Current stable baseline and MLOSS-target alignment (PR-REC-03 refinement)

For current documentation reconciliation use released v1.1.3 as the current verified stable reference, not official main's 1.1.4-dev or existing beta's 1.1.2. Do not label outputs as 1.1.3 without a matching execution. The existing beta remains pinned until controlled migration. The MLOSS working target discussed previously is v1.2.0; no official GitHub release found at that tag as at 1 January 2027, and final target requires manuscript/maintainer confirmation. When the exact MLOSS release is ready, run the PR-REC-03 comprehensive refresh and compare manuscript version, package release, source commit, documentation version, examples, results, figures, external app provenance and API reference. If documentation must describe development functionality before release, explicitly label it as development and keep it separate from stable guarantees and verified outputs. No runtime, asset, CI, RTD or manuscript change in this amendment.

## 10. Official-origin legacy documentation backup area (IA §AX)

User requires retaining legacy/unused official-origin pages in a backup folder within beta docs/ rather than deleting them. Proposed folder `docs/_backup/official/` mirrors original paths below docs/; one inventory/manifest records original path, official source commit/blob (and beta pre-move commit), destination, rationale, extracted/merged canonical content, links/anchor disposition, approval and restoration instructions. Archive is a source snapshot, not a second active documentation tree; Git history remains the underlying audit record. Do not copy entire official tree or runtime assets without specific need. Beta-only retirement remains governed by AW.

Reviewed beta docs/conf.py at 520cea6: existing exclude_patterns covers _build, _shared/**, improvement paths and conditional improvement/**; no universal _backup exclusion is present. When implementing, explicitly exclude directory and descendants (e.g. _backup and _backup/**) in every Sphinx build configuration, including RTD and maintainer opt-in paths; remove archived entries from active toctrees, generated reference/navigation/search and asset publication paths, check for active include/download references, add narrow compatibility redirects where justified and verify archived pages are absent from HTML/search/sitemap build products. Keep legitimate original official content accessible through Git or recovery manifest, not new public sidebar. Review exact folder convention, asset dependencies, Sphinx exclusion behavior, existing legacy compatibility pages and source mapping; confirm strict build, link/anchor checks, no orphan warnings or duplicate labels. No changes to docs/conf.py or actual archival moves yet; upstream PR disposition subject to maintainer review, with no official source changes.

### 10.1 Future PR recommendation PR-REC-04 — reviewed upstream retirement of archived official pages

The beta archive is a review staging and recovery mechanism, not a proposed permanent upstream backup tree. Following agreed consolidation, prepare a separate future PR proposing removal of individually justified unused official-origin pages; attach the archive manifest, original/upstream source comparison, canonical replacements, redirect/anchor plan, link and strict build results, reviewer traceability and standards review. Recheck upstream head at the actual PR stage; preserve currently required resources and seek maintainer approval before upstream removal. Do not create the PR, delete any official or beta page, or change configuration in this recommendation stage.

## Implementation record — 1 January 2027 (`docs/approved-architecture-beta`)

| Element | Location | Notes |
|---|---|---|
| Capability inventory | `docs/_data/ce_capabilities.json` | Single source for the lifecycle explorer. States the CE version and check date. |
| Component inventory | `docs/_data/ce_components.json` | Single source for the component explorer |
| Directives `ce-flow`, `ce-stages`, `ce-explorer` | `docs/_ext/ce_layout.py` | Write static HTML at build time. An unknown link target is a build warning, so it fails under `-W`. |
| Explorer selection | `docs/_static/ce-explorer.js` | Enhancement only. Without JavaScript all entries are expandable. |
| Shared layout | `docs/_static/ce-layout.css` | Homepage styles remain in `ce-home.css` |
| Breadcrumb, sidebar shortcut | `docs/_templates/` | API Reference has one toctree parent (`software/index`) and a template shortcut under Project Resources |
| Executable cells | `scripts/docs/run_stage_examples.py` | Runs the stage pages and *Explore Optional Capabilities*, and compares or records outputs |
| Archive exclusion | `docs/conf.py` | `_backup/**` is excluded. No page has been archived. |

No dependency was added. Theme, API generation, `.readthedocs.yaml` and the library source are unchanged. The Beta notice appears for any Read the Docs project whose name starts with `ce-`.

Physical structure: new pages were added inside the official directories (`foundations/`, `software/`, `tutorials/`, `practitioner/`, `researcher/`, `contributor/`). No directory tree was created for the pillars.
