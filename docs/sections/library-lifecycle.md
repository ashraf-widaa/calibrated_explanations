# CE Library Lifecycle

<span id="ce-library-lifecycle"></span>

What does the CE library provide, how is CE implemented, and how do its components interact? This section explains the software capabilities and the lifecycle through which the library prepares a model, calibrates it, produces predictions and explanations, and makes results available to applications.

This is the software view of CE. For the scientific reasoning behind calibration and explanations, see {doc}`Understanding CE <understand-ce>`. For runnable workflows, see {doc}`CE in Practice <in-practice>`.

## Explore the library

### 1. Library overview and capabilities

Understand the supported prediction tasks, modes and optional capabilities before selecting a workflow.

- {doc}`Tasks and capabilities <../tasks/index>`: task-specific capabilities and supported operations.
- {doc}`Software overview and versions <../software/overview-versions>`: package scope and compatibility.
- {doc}`Task API comparison <../practitioner/task_api_comparison>`: compare task interfaces.

### 2. Functional implementation

Follow how the library operates across the CE lifecycle.

| Lifecycle stage | What to understand | Canonical documentation |
|---|---|---|
| Model and data preparation | Model interface, feature data and calibration data requirements | {doc}`Installation and first explanation <../get-started/installation>`; {doc}`Tasks and capabilities <../tasks/index>` |
| Calibration | Calibration setup and task-dependent methods | {doc}`Calibration methods <../foundations/concepts/calibration_methods>`; {doc}`Conditional calibration <../foundations/how-to/conditional_calibration>` |
| Prediction | Prediction requests and calibrated outputs | {doc}`Task documentation <../tasks/index>`; {doc}`Calibrated interval semantics <../foundations/concepts/calibrated_interval_semantics>` |
| Explanation | Factual and alternative explanation objects | {doc}`Explanation structures <../foundations/concepts/explanation_structures>`; {doc}`Interpret explanations <../foundations/how-to/interpret_explanations>` |
| Inspect and refine | Visualization, retrieval and optional operations | {doc}`Plot explanations <../foundations/how-to/plot_with_plotspec>`; {doc}`Explanation retrieval <../practitioner/advanced/explanation_retrieval>` |
| Use and integrate outputs | Serialization, pipelines and application integration | {doc}`API reference <../api/index>`; {doc}`Consume CE output <../integrate/consume-output>` |

The lifecycle is a conceptual organization of the library's capabilities, not a requirement that every application call every stage in a fixed sequence.

### 3. Software architecture

Understand the main components, their responsibilities and how they interact.

- {doc}`Software architecture <../software/architecture/index>`: component structure and execution paths.
- {doc}`Explanation structures <../foundations/concepts/explanation_structures>`: result and explanation objects.
- {doc}`Error handling and validation <../foundations/concepts/error_handling>`: validation and exception behavior.

### 4. Configuration and extensibility

Learn how to configure runtime behavior and extend the library.

- {doc}`Runtime configuration <../foundations/how-to/configure_runtime>`
- {doc}`Safe defaults <../foundations/how-to/safe-defaults>`
- {doc}`Plugin architecture and usage <../plugins>`
- {doc}`Plugin contracts <../contributor/plugin-contract>`
- {doc}`Extending guides <../contributor/extending/guides/index>`

### 5. API reference

Use the API documentation when you need exact classes, methods, parameters, return values and contracts.

- {doc}`Python API reference <../api/index>`
- {doc}`CLI reference <../api/cli>`
- {doc}`Serialization reference <../api/serialization>`
- {doc}`Visualization reference <../api/visualization>`
- {doc}`Parameter reference <../foundations/concepts/parameter-reference>`

## Continue your work

- To run CE, follow {doc}`CE in Practice <in-practice>`.
- To understand the scientific method, continue with {doc}`How CE Works <how-ce-works>`.
- To develop or contribute to the software, see {doc}`Project & Contribute <project-contribute>`.

```{toctree}
:hidden:
:maxdepth: 2

Tasks and capabilities <../tasks/index>
Software overview and versions <../software/overview-versions>
Software architecture <../software/architecture/index>
API reference <../api/index>
Configuration and how-to guides <../foundations/how-to/index>
Plugins <../plugins>
```
