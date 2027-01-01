---
hide-toc: true
---

(ce-library-lifecycle)=
# CE Library Lifecycle

<span id="software-architecture-integration"></span><span id="ce-software-integration"></span><span id="explore-the-software"></span><span id="software-foundations"></span><span id="development-integration"></span><span id="configuration-operations"></span><span id="install-and-troubleshoot"></span><span id="use-ce-with-your-model-and-calibration-data"></span><span id="integrate-with-pipelines"></span><span id="api-configuration-and-plugins"></span><span id="maintenance-support"></span><span id="set-up-and-connect-ce"></span><span id="look-up-interfaces-and-output-formats"></span><span id="configure-and-maintain-an-integration"></span><span id="understand-and-extend-ce"></span>

:::{div} ce-lead
The CE library turns a compatible model and held-out labelled data into calibrated predictions and explanations. This section shows what the library provides, how it produces each result, and which interface to use.
:::

(library-overview)=
## Library Overview & Capabilities

Every use of CE follows one lifecycle. You prepare a model and data, calibrate, request predictions or explanations, inspect the results and hand them to other software. Choose your prediction mode and how you prepare the model, then select any component to see what it does.

```{ce-explorer} ce_capabilities
```

**Core** capabilities are needed for a calibrated result. **Optional** capabilities change one step and depend on the mode. **Supporting** capabilities help you read, store or integrate results without changing their meaning.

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

| Related information | Page |
|---|---|
| Supported versions and compatibility | {doc}`Software overview and versions <overview-versions>` |
| Statistical meaning of each output | {doc}`Calibrated interval semantics <../foundations/concepts/calibrated_interval_semantics>` |
| Names of objects, methods and parameters | {doc}`Software & Technical Glossary <../glossary/software>` |
| API examples for each task | {doc}`Tasks and capabilities <../tasks/index>` |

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
