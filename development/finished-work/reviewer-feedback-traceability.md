# Reviewer feedback traceability

**Purpose:** Carry Reviewer 1 (Ghulam) and Reviewer 3 (Sonal Jacob) findings through beta consolidation and later official PRs.
**Rule:** Reviewer comments are acceptance criteria, not proof of implementation. Distinguish content present, independently executed, rendered/linked validation, and target-release verification.

## Reviewer 1 — Ghulam (18 December 2026)

| Finding / requested improvement | Canonical beta destination | Required evidence / current disposition |
|---|---|---|
| Explain CE against conventional ML and calibration vs accuracy in accessible terms | `get-started/index.md`, `get-started/why-ce.md`, `foundations/index.md` | Content exists; check first-use clarity and scientific wording in rendered path |
| Make newcomer, Python practitioner and researcher entry routes explicit | `index.md`, `get-started/index.md`, `practitioner/index.md`, `researcher/index.md` | Homepage cards now point to canonical hubs; walk browser, Python and research routes end-to-end |
| Retain browser/Python separation, workflow diagram, annotated figures, task–mode–capability distinction and complete Python example with expected outputs | `get-started/`, `tasks/`, `foundations/how-to/interpret_explanations.md` | Preserve existing material; validate figure legibility, example outputs and continuity |
| Explain calibration intuitively before technical methods; distinguish it from predictive accuracy | `get-started/index.md`, `foundations/index.md`, `foundations/concepts/calibration_methods.md` | Recheck wording and link to detailed treatment |
| Distinguish binary vs multiclass bounds, predicted vs explained class, numerical prediction intervals, event-probability bounds and feature-weight ranges | `get-started/ce-tasks-and-modes.md`, `foundations/concepts/calibrated_interval_semantics.md`, `foundations/how-to/interpret_explanations.md` | Canonical semantics page remains authoritative; verify every summary agrees, including multiclass normalization caveat |
| Probabilistic regression: pass the same threshold to prediction, factual and alternative explanation calls | `get-started/ce-tasks-and-modes.md`, regression tutorial | Code and prose present; execute against target CE version |
| Explain Venn–Abers, unfamiliar features, ensured alternatives/Pareto frontier, non-causality, sign/colour distinction and percentage-point interpretation | `glossary/`, `foundations/how-to/interpret_explanations.md`, relevant tutorials | Definitions and interpretation content exist; inspect first-use context and rendered figures |
| Explain exchangeability precisely, drift examples, fixed model/preprocessing and mode-specific assumptions | `foundations/concepts/calibrated_interval_semantics.md`, `foundations/concepts/calibration_methods.md` | Preserve author-review qualifications; obtain CE-author confirmation before strengthening guarantees |
| Separate Expert Hub and Decision Lab; clarify Decision Lab is a distinct enterprise-powered teaching experience | `get-started/index.md`, `practitioner/index.md` | Wording present in beta; verify visible at browser choice and not implying equivalent guarantees |
| Preserve one-case continuity, identify dataset changes, explain one-row input shape and pin datasets/environment | `get-started/first-explanation-python.md`, `get-started/quickstart_walkthrough.md`, interpretation guide | Pins and commands require clean-environment execution; distinguish completed classification evidence from unrun regression |
| Add independent test/evaluation data to workflow explanation; retain training/calibration separation | `get-started/` workflow and foundations concepts | Verify figure and text explicitly represent independent evaluation |
| Keep useful public URLs and anchors; one primary home for interpretation | Canonical pages in `foundations/`, `get-started/`, `practitioner/` | Old beta `sections/` aliases redirect; official canonical URLs remain preferred |

## Reviewer 3 — Sonal Jacob (10 December 2026; initial and extended assessment)

| Finding / requested improvement | Canonical beta destination | Required evidence / current disposition |
|---|---|---|
| Named-column DataFrame pipelines can fail when CE passes arrays; scope compatibility claims and show supported preprocessing/configuration or positional selectors with stable column order | `foundations/how-to/integrate_with_pipelines.md`, `software/index.md` | Pipeline guide contains a configured `ExplainerConfig` route and positional selector caveat; re-execute exact example and verify public API against target version |
| Clarify compatible estimator interfaces, preprocessing and input formats | `get-started/quick_api.md`, `get-started/ce-tasks-and-modes.md`, pipeline guide | Text present; verify claims against implementation and tests |
| Do not imply labels are needed for prediction/explaining production cases; labels are for fitting/calibration, and separate labelled test data for evaluation | `get-started/quick_api.md`, `get-started/first-explanation-python.md` | Quick API wording updated; verify all onboarding pages use consistent data-role language |
| Pin dataset URLs to immutable commit and retain expected row counts as integrity checks | `get-started/first-explanation-python.md`, tutorial data setup | Inspect every shared dataset URL; run download and row-count checks |
| Optional version-pinned install command and reproducibility details | `get-started/first-explanation-python.md`, reviewer requirements artifact | Reviewer 1 environment artifact exists; verify pins and clarify direct requirements vs full transitive lock |
| Consolidate API contracts: return types, array dimensions and uncertainty representation across modes | `software/index.md`, `api/`, `schema_v1.md`, `foundations/concepts/calibrated_interval_semantics.md` | Existing API and semantics references are separate; decide canonical contract page and link from hubs; verify signatures/shapes |
| Correct telemetry cross-reference in pipeline integration guide | `foundations/how-to/integrate_with_pipelines.md`, `foundations/how-to/configure_telemetry.md` | Inspect target and rendered link; do not mark complete based only on text |
| Preserve useful CE in Practice handoff and same-case explanation outputs | `practitioner/index.md`, `get-started/first-explanation-python.md`, interpretation guide | Keep the Practitioner Hub as practical next step; walk journey and compare captured outputs |
| Alternative plotting warning on CE 1.0.2 and font warnings | Python tutorial and plot guide | Distinguish version-specific warning from failure; verify current API/renderer before prescribing workaround |

## Evidence status

Reviewer 1 successfully executed the classification path and inspected captured Expert Hub material; regression walkthrough was not fully independently executed. Reviewer 3 reproduced classification outputs and inspected integration behavior, including the named-column pipeline blocker; the extended report states numerical agreement across three core modes in CE 1.0.2 / scikit-learn 1.8.0. Neither report establishes verification for a later release. Record current beta commit, runtime versions, command, expected/observed output and warnings before marking a finding verified.

## Status vocabulary

- **Present in beta:** the relevant content or correction can be located.
- **Needs editorial review:** wording/continuity not yet inspected in rendered site.
- **Needs execution:** code/data/API requires runtime test.
- **Needs author confirmation:** scientific guarantee/qualification awaits CE authors.
- **Verified for target release:** clean environment and target-version evidence recorded.
- **Integrated upstream:** merged into official repository (only after GitHub confirms).

## Status on `docs/approved-architecture-beta` — 1 January 2027

**Executed** means that code on the page ran with CE 1.1.2 in this work. It is not target-release verification, and no item is closed by being moved.

| Finding | Where it is addressed | Status |
|---|---|---|
| Separate training, calibration and evaluation data | Get started (figure now shows independent test data), stage 1 | Present; rendered |
| Labels needed for fitting, calibration and evaluation only | Get started, stage 1, stage 3 | Present; rendered |
| Calibration is not accuracy | Get started, *What & Why*, `why-ce` | Present; rendered |
| Probability bounds versus prediction intervals | Get started, *How CE Works*, stage 3 | Executed; exact validity needs author confirmation |
| Explained class versus predicted class | Stages 3 and 4 (example predicted *malignant*, explaining *benign*) | Executed |
| Factual weights versus alternative predictions | Stage 4, with matching numbers: 0.412 − 0.714 = −0.30 | Executed |
| Same threshold in prediction and explanation calls | Stage 4, integration guide | Present |
| Multiclass bounds above 1 | Stage 3, lifecycle explorer | Executed; needs author confirmation (SR-13) |
| Named-column pipelines | Stage 1, integration guide, pipeline guide | Present; the pipeline example was not re-executed |
| `alternative.plot()` | Stage 5 | Executed without display |
| Output shapes and contracts | Stage 3, API contracts | Executed for the four modes |
| Decision Lab is a CE Enterprise experience | *CE in Practice*, browser guide | Present; needs author confirmation |
| Causality, significance and coverage limits | *How CE Works*, stage 4, adoption guides | Present |
| Example continuity | One case is used in stages 4 and 5 and in *Optional Capabilities*; stages share one data set and split | Executed |
| Dataset provenance and pinned URLs | Existing tutorials, unchanged | Needs execution |
| Browser labs and screenshots | Existing captures, unchanged | Needs refresh (PR-REC-03) |
