(ce-api-reference)=
# API Reference

:::{div} ce-lead
An API (application programming interface) is the set of classes and methods that your Python code calls. This reference gives the exact names, parameters and results of the CE library. Signatures are generated from the source code.
:::

## Two principal classes

| Class | Role | Use it when |
|---|---|---|
| {doc}`WrapCalibratedExplainer <calibrated_explainer>` | Lifecycle interface. Wraps a model, then offers `fit`, `calibrate`, prediction, explanation and persistence. | Almost always. This is the recommended entry point. |
| {doc}`CalibratedExplainer <calibrated_explainer>` | Calibrated runtime. Needs a fitted model and calibration data when it is created. | You need lower-level control over the runtime. |

The wrapper creates and owns a `CalibratedExplainer` when you call `calibrate()`, and delegates to it from then on. The same runtime is therefore behind both classes, available as `explainer.explainer`.

```python
from calibrated_explanations import CalibratedExplainer, WrapCalibratedExplainer

# Lifecycle interface: wrap, calibrate, then predict or explain
explainer = WrapCalibratedExplainer(fitted_model)
explainer.calibrate(X_cal, y_cal)

# Direct interface: calibration happens when the object is created
explainer = CalibratedExplainer(fitted_model, X_cal, y_cal, mode="classification")
```

You need only one of them. {doc}`Explainer classes and contracts <calibrated_explainer>` documents both classes, their {ref}`input and return contracts <ce-api-output-contracts>` and the array shapes for each mode.

## Reference sections

::::{grid} 1 1 2 3
:gutter: 3
:class-container: ce-grid

:::{grid-item-card} Configuration & Parameters
:link: ../foundations/concepts/parameter-reference
:link-type: doc
:class-card: ce-card ce-ic-scale ce-t-blue

How do I control CE? Every parameter, its default and where it applies.
:::

:::{grid-item-card} Explanation & Result Objects
:link: ../foundations/reference/api
:link-type: doc
:class-card: ce-card ce-ic-bars ce-t-teal

What do I get back? Collections, factual and alternative explanations, and their methods.
:::

:::{grid-item-card} Data & Serialization Contracts
:link: serialization
:link-type: doc
:class-card: ce-card ce-ic-cube ce-t-amber

How do I exchange or store results? JSON export and import, and Explanation Schema v1.
:::

:::{grid-item-card} Visualization Interfaces
:link: visualization
:link-type: doc
:class-card: ce-card ce-ic-sigma

How do I display results? Plot calls, `PlotSpec` and renderers.
:::

:::{grid-item-card} Plugin Interfaces
:link: plugins
:link-type: doc
:class-card: ce-card ce-ic-leaf ce-t-pink

How can CE be extended? Registry, plugin protocols and trust.
:::

:::{grid-item-card} Exceptions & CLI
:class-card: ce-card ce-ic-code ce-t-slate

What went wrong? {doc}`Exceptions <exceptions>` raised by CE, and the {doc}`command line <cli>` for plugin management.
:::

::::

## Shortcuts

| You want to | Page |
|---|---|
| See the common calls on one page | {doc}`Quick API <../get-started/quick_api>` |
| Compare the wrapper with the direct interface | {doc}`Task API comparison <../practitioner/task_api_comparison>` |
| Look up the name of an object or parameter | {doc}`Software & Technical Glossary <../glossary/software>` |
| Check version compatibility | {doc}`Versions and compatibility <../software/overview-versions>` |
| Learn how a result is produced | {doc}`Functional Implementation <../software/functional-implementation/index>` |
| Follow a complete example | {doc}`Tutorials by Prediction Task and Mode <../tutorials/index>` |

```{toctree}
:hidden:
:maxdepth: 2

Explainer Classes and Contracts <calibrated_explainer>
Parameter Reference <../foundations/concepts/parameter-reference>
Generated Class Reference <../foundations/reference/index>
Explanation Structures <../foundations/concepts/explanation_structures>
Serialization <serialization>
Explanation Schema v1 <../schema_v1>
Visualization <visualization>
Plugin Interfaces <plugins>
Exceptions <exceptions>
Errors and Validation <../foundations/concepts/error_handling>
Command Line <cli>
Quick API <../get-started/quick_api>
Task API Comparison <../practitioner/task_api_comparison>
```
