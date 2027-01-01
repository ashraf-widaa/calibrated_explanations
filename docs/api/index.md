# API Reference

This section contains the API reference for the public classes and methods of the `calibrated_explanations` package.

**Start here:** almost all code uses
{doc}`WrapCalibratedExplainer <calibrated_explainer>`: wrap a model, `fit`,
`calibrate`, then predict or explain. The {doc}`Quickstart <../get-started/quickstart>`
runs the whole lifecycle with real output, and the
{doc}`Quick API <../get-started/quick_api>` lists the calls by task.
For inputs, return types and array dimensions across prediction modes, see
{ref}`Prediction and explanation contracts <ce-api-output-contracts>`.
When a call fails, {doc}`exceptions` lists what CE raises and why.
Choose the question in {doc}`../get-started/ce-tasks-and-modes`, then use
this reference for signatures, parameters and return types.

For short definitions of CE objects, methods and parameters, see the {doc}`Software & Technical Glossary <../glossary/software>`.

## Public explainer classes

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} WrapCalibratedExplainer
:link: ../_autosummary/calibrated_explanations.core.WrapCalibratedExplainer
:link-type: doc

Recommended wrapper for fit, calibration, prediction and explanations.
:::

:::{grid-item-card} CalibratedExplainer
:link: ../_autosummary/calibrated_explanations.core.CalibratedExplainer
:link-type: doc

Lower-level calibrated runtime for direct use.
:::

::::
## API interfaces and result contracts

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} Configuration & Parameters
:link: ../foundations/concepts/parameter-reference
:link-type: doc

Typed configuration and supported parameter reference.
:::

:::{grid-item-card} Explanation & Result Objects
:link: ../foundations/reference/api
:link-type: doc

Explanation collections and returned objects.
:::

:::{grid-item-card} Data & Serialization Contracts
:link: serialization
:link-type: doc

Structured output and data interchange interfaces.
:::

:::{grid-item-card} Visualization Interfaces
:link: visualization
:link-type: doc

Plotting and visualization contracts.
:::

:::{grid-item-card} Plugin Interfaces
:link: plugins
:link-type: doc

Plugin and extension interfaces.
:::

:::{grid-item-card} Exceptions & CLI
:link: exceptions
:link-type: doc

Look up errors and validation; the CLI has a separate reference.
:::

::::
See also {doc}`CLI reference <cli>`, {doc}`Explanation Schema v1 <../schema_v1>` and {ref}`Prediction and explanation contracts <ce-api-output-contracts>`.

```{toctree}
:hidden:
:maxdepth: 2

calibrated_explainer
exceptions
cli
plugins
serialization
visualization
../foundations/reference/index
Quick API <../get-started/quick_api>
Parameter Reference <../foundations/concepts/parameter-reference>
Output Schema (v1) <../schema_v1>
Errors & Validation <../foundations/concepts/error_handling>
```
