# CE in Practice

Explore, learn, integrate and apply CE. Start at the route that matches your objective. New to CE? See {doc}`Get started <../get-started/index>`.

<span id="explore-in-the-browser"></span><span id="ce-in-practice-explore-apply"></span><span id="use-ce-ce-in-practice"></span><span id="use-calibrated-explanations-in-practice"></span>

## Explore CE Without Coding

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} CE by Example
:link: ../get-started/ce-by-example
:link-type: doc

Read a worked example and interpret the outputs.
:::

:::{grid-item-card} Expert Hub
:link: ../get-started/try-in-browser.html#expert-hub-guided-examples
:link-type: url

Explore guided browser examples by prediction mode.
:::

:::{grid-item-card} Decision Lab
:link: ../get-started/try-in-browser.html#decision-lab-guided-examples
:link-type: url

Explore simulated decisions. Uses CE Enterprise; do not assume the same guarantees as the open-source library.
:::

::::
<span id="run-ce-in-python"></span><span id="core-path"></span>

## Learn to Install and Use CE in Python

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} Install and Set Up CE
:link: ../get-started/installation
:link-type: doc

Prepare a supported Python environment and install CE.
:::

:::{grid-item-card} Tutorials by Prediction Task and Mode
:link: ../tutorials/index
:link-type: doc

Follow a worked Python tutorial for your prediction task and mode.
:::

:::{grid-item-card} Explore Optional Capabilities
:link: ../tasks/capabilities
:link-type: doc

Find optional operations and capability-specific examples.
:::

::::
**Tutorials by prediction task and mode:** {doc}`Binary classification <../get-started/quickstart_walkthrough>` (recommended first) · {doc}`Multiclass classification <../get-started/quickstart_classification>` · {doc}`Interval regression <../get-started/quickstart_regression>` · {doc}`Probabilistic regression <../get-started/quickstart_regression>`. Captured outputs retain their original version and verification notes.

<span id="apply-and-evaluate"></span>

## Integrate CE into Your Workflow

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} Coming from Other Methods
:link: ../get-started/coming-from-shap-lime
:link-type: doc

Understand what changes when adopting CE.
:::

:::{grid-item-card} Integrate CE with Your Models, Data and Applications
:link: ../get-started/apply-to-your-data
:link-type: doc

Wrap, calibrate, evaluate and connect CE to an existing workflow.
:::

:::{grid-item-card} Operate and Maintain CE
:link: ../software/configuration-extensibility
:link-type: doc

Manage settings, performance, upgrades and troubleshooting.
:::

::::
Related guides: {doc}`Apply CE: workflow planning <../get-started/apply-overview>` · {doc}`Integrate with pipelines <../foundations/how-to/integrate_with_pipelines>` · {doc}`Consume CE output <../integrate/consume-output>` · {doc}`Upgrade & migration <../upgrade/index>` · {doc}`Troubleshooting <../get-started/troubleshooting>`.

<span id="optional-tools"></span>

## Guides to Using CE in Practical Cases

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} Use Case Adoption Guides
:link: playbooks/index
:link-type: doc

Choose objective-oriented guides for evaluation, conditional calibration, alternatives and decisions.
:::

:::{grid-item-card} Use Case Examples
:link: https://github.com/ashraf-widaa/calibrated_explanations/tree/docs/redesigned-beta/examples/use_cases
:link-type: url

Browse existing example scripts, including risk, fraud, healthcare, manufacturing and multiclass examples. These are illustrative, not validated deployments.
:::

::::
Use {doc}`Interpret calibrated explanations <../foundations/how-to/interpret_explanations>` and {doc}`Evaluate CE on your own data <evaluate_ce>` alongside the examples. {doc}`How-to guides <../foundations/how-to/index>` covers further tasks. Guarantees are mode-specific; see {doc}`Calibrated interval semantics <../foundations/concepts/calibrated_interval_semantics>`.

Entry-point tier: Tier 1.

```{toctree}
:hidden:
:maxdepth: 1

CE by Example <../get-started/ce-by-example>
Python tutorials <../tutorials/index>
Apply CE to your own data <../get-started/apply-to-your-data>
How-to guides <../foundations/how-to/index>
Playbooks <playbooks/index>
Evaluate CE <evaluate_ce>
Advanced topics <advanced/index>
```
