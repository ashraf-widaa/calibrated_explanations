(ce-in-practice)=
# CE in Practice

<span id="practitioner-hub"></span><span id="core-path"></span><span id="optional-tools"></span><span id="install"></span><span id="run-the-worked-examples"></span><span id="apply-the-workflow-to-your-own-data"></span><span id="recipes"></span><span id="use-calibrated-explanations-in-practice"></span><span id="choose-your-route"></span><span id="learn-and-explore-ce"></span><span id="what-do-you-want-to-achieve"></span><span id="applications-and-use-cases"></span><span id="apply-ce-to-your-own-problem"></span>

:::{div} ce-lead
See CE at work, learn it in Python, bring it into your own workflow, and apply it to a practical problem. The four sections build on one another, but you can enter at any of them.
:::

(explore-ce-without-coding)=
## Explore CE Without Coding

Start here if you want to see what CE returns before you install anything.

::::{grid} 1 1 2 3
:gutter: 3
:class-container: ce-grid

:::{grid-item-card} CE by Example
:link: ../get-started/ce-by-example
:link-type: doc
:class-card: ce-card ce-ic-book ce-t-blue

Read one real result step by step: the prediction, its uncertainty, a factual rule and an alternative.
:::

:::{grid-item-card} Expert Hub
:link: qs-expert-lab
:link-type: ref
:class-card: ce-card ce-ic-search ce-t-teal

Choose a data set in your browser, then calibrate, predict, explain and interpret.
:::

:::{grid-item-card} Decision Lab
:link: try-decision-lab
:link-type: ref
:class-card: ce-card ce-ic-flag ce-t-amber

Make simulated decisions with uncertain predictions, then reflect on them.
:::

::::

*CE by Example* shows recorded CE output. *Expert Hub* calculates results in a web application. *Decision Lab* is a separate teaching experience based on CE Enterprise, so do not assume that its outputs or guarantees match the open-source library.

(learn-ce-in-python)=
## Learn to Install and Use CE in Python

Work through guided examples that show the code, the real output and how to read it.

::::{grid} 1 1 2 3
:gutter: 3
:class-container: ce-grid

:::{grid-item-card} Install and Set Up CE
:link: ../get-started/installation
:link-type: doc
:class-card: ce-card ce-ic-rocket

Environment, installation, optional dependencies and troubleshooting.
:::

:::{grid-item-card} Tutorials by Prediction Task and Mode
:link: ../tutorials/index
:link-type: doc
:class-card: ce-card ce-ic-code ce-t-blue

Binary classification first, then multiclass, interval regression and probabilistic regression.
:::

:::{grid-item-card} Explore Optional Capabilities
:link: ../tutorials/optional-capabilities
:link-type: doc
:class-card: ce-card ce-ic-leaf ce-t-teal

Conditional calibration, difficulty, guarded explanations, conjunctions, filters and rejection.
:::

::::

(integrate-ce-workflow)=
## Integrate CE into Your Workflow

Move from tutorial data to your own models, data and applications.

::::{grid} 1 1 2 3
:gutter: 3
:class-container: ce-grid

:::{grid-item-card} Coming from Other Methods
:link: ../get-started/coming-from-shap-lime
:link-type: doc
:class-card: ce-card ce-ic-scale ce-t-amber

What changes if you already use SHAP, LIME, probability calibration or conformal prediction.
:::

:::{grid-item-card} Integrate CE with Your Models, Data and Applications
:link: integrate-ce
:link-type: doc
:class-card: ce-card ce-ic-cube

One route from a compatibility check to evaluated results in your application.
:::

:::{grid-item-card} Operate and Maintain CE
:link: operate-and-maintain
:link-type: doc
:class-card: ce-card ce-ic-bars ce-t-teal

Model updates, recalibration, saved state, runtime settings and versions.
:::

::::

(practical-cases)=
## Guides to Using CE in Practical Cases

Choose a guide by your objective, or study a complete example.

::::{grid} 1 1 2 2
:gutter: 3
:class-container: ce-grid

:::{grid-item-card} Use Case Adoption Guides
:link: adoption-guides
:link-type: doc
:class-card: ce-card ce-ic-flag ce-t-pink

Interpret and communicate results, evaluate CE, handle groups, explore alternatives and support decisions.
:::

:::{grid-item-card} Use Case Examples
:link: use-case-examples
:link-type: doc
:class-card: ce-card ce-ic-flask ce-t-teal

Scripts for financial risk, fraud, healthcare, manufacturing and multiclass classification.
:::

::::

### Find a guide by goal

| Goal | Guides |
|---|---|
| Interpret and present | {doc}`Interpret explanations <../foundations/how-to/interpret_explanations>`, {doc}`plots <../foundations/how-to/plot_with_plotspec>`, {doc}`narratives <../foundations/how-to/to_narrative>`, {doc}`export <../foundations/how-to/export_explanations>` |
| Calibrate and evaluate | {doc}`Apply CE to your own data <../get-started/apply-to-your-data>`, {doc}`evaluate CE <evaluate_ce>`, {doc}`calibrate by group <playbooks/mondrian-calibration>`, {doc}`normalization <advanced/normalization-guide>` |
| Support decisions | {doc}`Reject policies <advanced/reject-policy>`, {doc}`ensured explanations <playbooks/ensured-explanations>` |
| Deploy and operate | {doc}`Pipelines <../foundations/how-to/integrate_with_pipelines>`, {doc}`safe defaults <../foundations/how-to/safe-defaults>`, {doc}`performance <../foundations/how-to/tune_runtime_performance>`, {doc}`telemetry <../foundations/how-to/configure_telemetry>` |
| Review regulation | {doc}`EU AI Act context <playbooks/eu-ai-act-compliance>` |

What a range means differs between modes. {doc}`Calibrated interval semantics <../foundations/concepts/calibrated_interval_semantics>` is the reference for every guide in this section.

:::{div} ce-tier
Entry-point tier: Tier 1.
:::

```{toctree}
:hidden:
:maxdepth: 2

CE by Example <../get-started/ce-by-example>
Expert Hub and Decision Lab <../get-started/try-in-browser>
Install and Set Up CE <../get-started/installation>
Troubleshooting <../get-started/troubleshooting>
Tutorials by Prediction Task and Mode <../tutorials/index>
Explore Optional Capabilities <../tutorials/optional-capabilities>
Coming from Other Methods <../get-started/coming-from-shap-lime>
Integrate CE with Your Models, Data and Applications <integrate-ce>
Operate and Maintain CE <operate-and-maintain>
Use Case Adoption Guides <adoption-guides>
Use Case Examples <use-case-examples>
```
