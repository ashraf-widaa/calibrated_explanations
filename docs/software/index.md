# CE Library Lifecycle — Software Architecture & Integration

<span id="software-architecture-integration"></span>

<span id="ce-software-integration"></span>

Understand what the CE library provides, how its components interact, and how to use and integrate them. This is the canonical software home for the CE Library Lifecycle pillar. The lifecycle is a conceptual map of library responsibilities; individual applications need not invoke every stage in a fixed order. For current functionality and supported modes,
start with {doc}`Tasks and capabilities <../tasks/index>`; for versions and
compatibility, see {doc}`Software Overview & Versions <overview-versions>`. For the scientific foundations and statistical meaning of outputs, use {doc}`Understanding CE <../foundations/index>`. For worked application routes, use {doc}`CE in Practice <../practitioner/index>`.

## Library overview and capabilities

The library supports supervised classification and regression workflows. The task describes what the model predicts; the CE mode determines the question and output semantics; a capability is an operation requested from the wrapper. The core operations are prediction, factual explanation and alternative exploration. Optional capabilities are introduced after these core operations in {doc}`Tasks and capabilities <../tasks/index>`.

## CE library lifecycle

Use this lifecycle as a conceptual map, not as a mandatory call sequence for every application:

1. **Prepare the model and data.** Check estimator compatibility and keep training, calibration and test data distinct.
2. **Calibrate.** Fit the calibration component using separate labelled calibration data; see {doc}`Calibration methods <../foundations/concepts/calibration_methods>`.
3. **Predict.** Select the task-appropriate prediction call and mode; see {doc}`Tasks and capabilities <../tasks/index>`.
4. **Explain.** Generate factual explanations or explore alternatives for the same query cases; see {doc}`Explanation structures <../foundations/concepts/explanation_structures>`.
5. **Inspect and refine.** Interpret plots, apply optional filtering or guarding, and evaluate results; see {doc}`Interpret explanations <../foundations/how-to/interpret_explanations>`.
6. **Integrate outputs.** Use public API and serialization contracts to consume results in applications; see {doc}`API Reference <../api/index>` and {doc}`Explanation Schema v1 <../schema_v1>`.

## Explore the software

| Area | Detailed documentation |
|---|---|
| Software overview | {doc}`Software Overview & Versions <overview-versions>` and {doc}`Tasks and capabilities <../tasks/index>` |
| Architecture | {doc}`Architecture <architecture/index>`: public interface, calibrated runtime, component ownership and execution paths |
| Functional implementation | {doc}`Architecture <architecture/index>` and {doc}`Explanation structures <../foundations/concepts/explanation_structures>` |
| API and interfaces | {doc}`API Reference <../api/index>` and {ref}`output contracts <ce-api-output-contracts>` |
| Software integration | {ref}`Integrate CE <integrate-ce>` |
| Configuration and extensibility | {ref}`Understand and extend CE <extend-ce>`, {doc}`runtime configuration <../foundations/how-to/configure_runtime>` |

<span id="software-foundations"></span><span id="development-integration"></span><span id="configuration-operations"></span>

<span id="install-and-troubleshoot"></span><span id="use-ce-with-your-model-and-calibration-data"></span><span id="integrate-with-pipelines"></span><span id="api-configuration-and-plugins"></span><span id="maintenance-support"></span>

(integrate-ce)=
## Integrate Calibrated Explanations

### Set up and connect CE

| Task | Page |
|---|---|
| Install CE in your environment | {doc}`Installation <../get-started/installation>` |
| Run a complete example and inspect the outputs | {doc}`Your first CE explanation in Python <../get-started/first-explanation-python>` |
| Fit, calibrate and evaluate using your data | {doc}`Apply CE to your own data <../get-started/apply-to-your-data>` |
| Fit CE into a scikit-learn pipeline | {doc}`Integrate with pipelines <../foundations/how-to/integrate_with_pipelines>` |
| Pass CE output to another application as JSON | {doc}`Consume CE output from an application <../integrate/consume-output>` |
 
### Look up interfaces and output formats

The API reference describes Python calls and their return values. Explanation Schema v1 describes serialized explanation data exchanged with other applications.

| Task | Page |
|---|---|
| See the main calls on one page | {doc}`Quick API <../get-started/quick_api>` |
| Look up inputs, return types and array dimensions | {ref}`Prediction and explanation contracts <ce-api-output-contracts>` |
| Look up a class, method or exception | {doc}`API Reference <../api/index>` |
| Check every parameter and its default | {doc}`Parameter reference <../foundations/concepts/parameter-reference>` |
| Read or validate the JSON output schema | {doc}`Explanation Schema v1 <../schema_v1>` |
| Run CE from the command line | {doc}`CLI reference <../api/cli>` |
 
### Configure and maintain an integration

| Task | Page |
|---|---|
| Configure runtime behaviour | {doc}`Runtime configuration <../foundations/how-to/configure_runtime>` and {doc}`Safe defaults for production <../foundations/how-to/safe-defaults>` |
| Find a plugin | {doc}`Plugins and plugin catalog <../plugins>` |
| Check supported versions and compatibility | {doc}`Compatibility & versions <overview-versions>` |
| Handle errors and validation | {doc}`Errors and validation <../foundations/concepts/error_handling>` |
| Fix an installation or runtime problem | {doc}`Troubleshooting <../get-started/troubleshooting>` |
| Upgrade from an earlier version | {doc}`Upgrade & migration <../upgrade/index>`: one entry, with version-specific checklists |
| See what changed in a release | {doc}`Changelog and release references <../appendices/changelog_links>` |
| Look up a term | {doc}`Glossary <../glossary/index>` |

(extend-ce)=
## Understand and extend Calibrated Explanations

<span id="understand-and-extend-ce"></span>

Understand how the codebase works, where it can be extended, and how to
contribute a change.

| Task | Page |
|---|---|
| Understand the components and execution flow | {doc}`Architecture <architecture/index>` |
| Write or register a plugin | {doc}`Plugin contract <../contributor/plugin-contract>` and {doc}`extending guides <../contributor/extending/guides/index>` |
| Configure advanced plugin wiring | {doc}`Advanced plugin wiring <../contributor/extending/plugin-advanced-contract>` |
| Make a contribution or review development policies | {doc}`Contribute in 4 steps <../contributor/index>`; {doc}`Project & Contribute <../researcher/index>` |

The statistical meaning of predictions and explanation ranges is mode-specific;
see {doc}`Calibrated interval semantics <../foundations/concepts/calibrated_interval_semantics>`.

The source (`src/calibrated_explanations`) and tests (`tests/`) are on
[GitHub](https://github.com/Moffran/calibrated_explanations/tree/main).


Entry-point tier: Tier 1.

```{toctree}
:hidden:
:maxdepth: 1

Software Overview & Versions <overview-versions>
Architecture <architecture/index>
Explanation structures <../foundations/concepts/explanation_structures>
Task API comparison <../practitioner/task_api_comparison>
Integrate with pipelines <../foundations/how-to/integrate_with_pipelines>
Consume Calibrated Explanations Output <../integrate/consume-output>
Safe defaults for production <../foundations/how-to/safe-defaults>
Runtime configuration <../foundations/how-to/configure_runtime>
Runtime performance <../foundations/how-to/tune_runtime_performance>
Performance tuning <../practitioner/performance-tuning>
Parallel execution <../practitioner/advanced/parallel_execution_playbook>
Configure telemetry <../foundations/how-to/configure_telemetry>
Use plugins <../practitioner/advanced/use_plugins>
Modality plugins <../practitioner/advanced/modality-plugins>
Plugin Contract <../contributor/plugin-contract>
Extending Guides <../contributor/extending/guides/index>
Advanced Plugin Wiring <../contributor/extending/plugin-advanced-contract>
Troubleshooting <../get-started/troubleshooting>
```
