# Software Architecture & Integration

<span id="ce-software-integration"></span>

Find the architecture, API reference, output formats, and plugin interfaces.

Use **Integrate CE** to call the library from an application or pipeline. Use **Understand and extend CE** to find the architecture and plugin contracts.

<span id="software-foundations"></span><span id="development-integration"></span><span id="configuration-operations"></span>

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} Integrate CE
:link: integrate-ce
:link-type: ref

Connect CE to a model or pipeline and find the required APIs and output formats.
:::

:::{grid-item-card} Understand and extend CE
:link: extend-ce
:link-type: ref

Explore the components and find the contracts for adding a plugin.
:::
::::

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
| Look up a class, method or exception | {doc}`API Reference <../api/index>` |
| Check every parameter and its default | {doc}`Parameter reference <../foundations/concepts/parameter-reference>` |
| Read or validate the JSON output schema | {doc}`Explanation Schema v1 <../schema_v1>` |
| Run CE from the command line | {doc}`CLI reference <../api/cli>` |
 
### Configure and maintain an integration

| Task | Page |
|---|---|
| Configure runtime behaviour | {doc}`Runtime configuration <../foundations/how-to/configure_runtime>` and {doc}`Safe defaults for production <../foundations/how-to/safe-defaults>` |
| Find a plugin | {doc}`Plugins and plugin catalog <../plugins>` |
| Check supported versions and compatibility | {doc}`Compatibility & versions <software-overview-versions>` |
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
| Make your first contribution | {doc}`Contribute in 4 steps <../contributor/index>` |
| Understand the components and execution flow | {doc}`Architecture <../foundations/concepts/architecture>` |
| Write or register a plugin | {doc}`Plugin contract <../contributor/plugin-contract>` and {doc}`extending guides <../contributor/extending/guides/index>` |
| Configure advanced plugin wiring | {doc}`Advanced plugin wiring <../contributor/extending/plugin-advanced-contract>` |
| Follow the pull request and test policy | {doc}`Pull request guide <../foundations/governance/pr_guide>` and {doc}`test policy <../foundations/governance/test_policy>` |
| Understand project governance | {doc}`Governance & support <../foundations/governance/index>` (under *Project*) |

The source (`src/calibrated_explanations`) and tests (`tests/`) are on
[GitHub](https://github.com/Moffran/calibrated_explanations/tree/main).

**Next section:** {doc}`Project <project-evolution>`.

```{toctree}
:hidden:
:maxdepth: 2

Consume Calibrated Explanations Output <../integrate/consume-output>
Quick API <../get-started/quick_api>
API Reference <../api/index>
Parameter Reference <../foundations/concepts/parameter-reference>
Output Schema (v1) <../schema_v1>
Plugins <../plugins>
Compatibility & Versions <software-overview-versions>
Errors & Validation <../foundations/concepts/error_handling>
Troubleshooting <../get-started/troubleshooting>
Upgrade & Migration <../upgrade/index>
Glossary <../glossary/index>
Architecture <../foundations/concepts/architecture>
```
