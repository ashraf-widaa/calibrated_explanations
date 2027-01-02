(ce-library-lifecycle)=
# CE Library Lifecycle

<span id="software-architecture-integration"></span><span id="ce-software-integration"></span><span id="explore-the-software"></span><span id="software-foundations"></span><span id="development-integration"></span><span id="configuration-operations"></span><span id="install-and-troubleshoot"></span><span id="use-ce-with-your-model-and-calibration-data"></span><span id="integrate-with-pipelines"></span><span id="api-configuration-and-plugins"></span><span id="maintenance-support"></span><span id="set-up-and-connect-ce"></span><span id="look-up-interfaces-and-output-formats"></span><span id="configure-and-maintain-an-integration"></span><span id="understand-and-extend-ce"></span>

:::{div} ce-lead
The CE library turns a compatible model and held-out labelled data into calibrated predictions and explanations. This section shows what the library provides, how it produces each result, and which interface to use.
:::

(library-overview)=
## Library Overview & Capabilities

Every use of CE follows one lifecycle. You prepare a model and data, calibrate, request predictions or explanations, inspect the results and hand them to other software.

```{ce-flow}
:caption: The CE library lifecycle. Prediction and explanation both start from the calibrated model, and neither requires the other.
model: 1 · Prepare | a fitted model inside the CE wrapper
core: 2 · Calibrate | held-out labelled data
core: 3 · Predict | calibrated output and its uncertainty || core: 4 · Explain | factual or alternative rules
support: 5 · Inspect | read, refine and present
output: 6 · Hand over | arrays, JSON or saved state
```

### What each stage does and what you call

| Stage | What it does | You call | You get | Optional |
|---|---|---|---|---|
| {doc}`1 · Model and Data Preparation <functional-implementation/model-and-data-preparation>` | Connects your model to CE | `WrapCalibratedExplainer(model)`, then `fit` if the model is not trained yet | A wrapper around a fitted model | Preprocessing |
| {doc}`2 · Calibration <functional-implementation/calibration>` | Learns how model outputs relate to known outcomes | `calibrate(X_cal, y_cal)` | A calibrated model | Calibration by group, difficulty estimation, out-of-bag calibration |
| {doc}`3 · Prediction <functional-implementation/prediction>` | Returns the calibrated output for new instances | `predict(X)` or `predict_proba(X)` | A value or probability, with its range on request | Rejection |
| {doc}`4 · Explanation <functional-implementation/explanation>` | Shows which conditions drive a prediction, and what would change it | `explain_factual(X)` or `explore_alternatives(X)` | One explanation with rules per instance | Guarded and all-class explanations |
| {doc}`5 · Result Inspection and Refinement <functional-implementation/result-inspection-and-refinement>` | Reads and presents the rules | `list_rules()`, `plot()`, `to_narrative()` | Rules, figures and text | Conjunctive rules, alternative filters |
| {doc}`6 · Output Handling and Integration Interfaces <functional-implementation/output-handling-and-integration>` | Passes results to other software | `to_json()`, `save_state(path)` | A JSON payload or saved state | Streaming export |

Configuration, plugins, caching, parallel execution and telemetry apply at every stage. See {doc}`Configuration & Extensibility <configuration-extensibility>`.

### Which prediction call answers your question

| Your question | Mode | You call | Method behind it |
|---|---|---|---|
| How probable is each class? | Binary or multiclass classification | `predict_proba(X, uq_interval=True)` | Venn–Abers |
| What value should I expect, and in what range? | Interval regression | `predict(X, uq_interval=True)` | Conformal predictive system (CPS) |
| How probable is a value of at most `t`? | Probabilistic regression | `predict_proba(X, threshold=t, uq_interval=True)` | CPS and Venn–Abers |

One calibrated regressor answers both regression questions. {doc}`How CE Works <../foundations/how-ce-works>` explains the methods.

### Capabilities by prediction mode

:::{div} ce-matrix ce-matrix-all
| Capability | Binary | Multiclass | Interval regression | Probabilistic regression |
|---|---|---|---|---|
| Calibrated prediction with a range | ● | ● | ● | ● |
| Factual and alternative explanations | ● | ● | ● | ● |
| Conditional and out-of-bag calibration | ● | ● | ● | ● |
| Guarded explanations | ● | ● | ● | ● |
| Difficulty estimation | – | – | ● | ● |
| Rejection | ● | ● | – | ● |
| Explanations for every class | – | ● | – | – |
:::

The tables on this page describe CE 1.1.3.

<span id="integrate-ce"></span><span id="extend-ce"></span>

## Explore the library in depth

::::{grid} 1 1 2 2
:gutter: 3
:class-container: ce-grid

:::{grid-item-card} Functional Implementation
:link: functional-implementation/index
:link-type: doc
:class-card: ce-card ce-ic-cube ce-t-amber

How each of the six lifecycle stages produces its result, with the interfaces, inputs, outputs and limits.
:::

:::{grid-item-card} Software Architecture
:link: architecture/index
:link-type: doc
:class-card: ce-card ce-ic-sigma ce-t-blue

Components, responsibilities and execution paths, with version-matched source links.
:::

:::{grid-item-card} Configuration & Extensibility
:link: configuration-extensibility
:link-type: doc
:class-card: ce-card ce-ic-leaf ce-t-teal

Settings and their precedence, performance controls, plugins, trust and diagnostics.
:::

:::{grid-item-card} API Reference
:link: ../api/index
:link-type: doc
:class-card: ce-card ce-ic-code

Classes, methods, result objects, data contracts, exceptions and the command line.
:::

::::

## Look something up

| You want to | Page |
|---|---|
| See the common calls on one page | {doc}`Quick API <../get-started/quick_api>` |
| Check a parameter and its default | {doc}`Parameter reference <../foundations/concepts/parameter-reference>` |
| Read or validate the JSON output | {doc}`Explanation Schema v1 <../schema_v1>` |
| Understand an error | {doc}`Errors and validation <../foundations/concepts/error_handling>` |
| Know what a range means | {doc}`Calibrated interval semantics <../foundations/concepts/calibrated_interval_semantics>` |
| Check versions and compatibility | {doc}`Versions and compatibility <overview-versions>` |
| Look up a term | {doc}`Software & Technical Glossary <../glossary/software>` |

To apply these capabilities to your own work, go to {doc}`CE in Practice <../practitioner/index>`.

:::{div} ce-tier
Entry-point tier: Tier 1.
:::

```{toctree}
:hidden:
:maxdepth: 2

Functional Implementation <functional-implementation/index>
Software Architecture <architecture/index>
Configuration & Extensibility <configuration-extensibility>
API Reference <../api/index>
Tasks and Capabilities <../tasks/index>
Versions and Compatibility <overview-versions>
```
