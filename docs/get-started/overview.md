# Get Started with Calibrated Explanations

## What is calibration?

A model can give a confident prediction while leaving readers with two questions. Does its probability reflect how often the outcome occurs? Which features contributed to this prediction? A well-calibrated model that assigns probabilities near 70% should see the outcome occur in about 70% of those cases. Local explanations help readers understand the model’s output for one case.

CE calibrates model outputs using separate, held-out labelled data and uses the calibrated outputs to quantify predictive uncertainty and explain individual predictions. See {doc}`CE Concepts: The Big Picture <../what-is-ce>` for the workflow figure and a comparison with other methods.

## Choose a learning route

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} Try CE in your browser
:link: qs-path-a
:link-type: ref

Open the interactive demo and use Expert Hub to inspect a calibrated prediction and its explanations.
:::

:::{grid-item-card} Run CE in Python
:link: first-explanation-python
:link-type: doc

Install CE with pip or jump to the imports if it is already installed. Walk through one Pima Indians Diabetes classification case using separate training, calibration, and test data.
:::

::::

Prefer to read an example? {doc}`Follow one prediction without code <ce-by-example>`.

## Three core capabilities

The {doc}`Python walkthrough <first-explanation-python>` shows how to call these capabilities. For a preview without code, the worked classification case below explains the probability of the **benign** class.

| Capability | What to look for |
|---|---|
| **Predict with uncertainty** | CE reports a calibrated probability of **0.286** with class probability bounds of **[0.167, 0.333]**. |
| **Explain the observed case** | One factual rule has a signed weight of **−0.190**, or **−19 percentage points**, with a weight range of **[−0.314, −0.048]**. The weight compares the observed prediction with predictions under substituted feature values. |
| **Explore an alternative** | Under a different feature condition, the model's calibrated probability of benign is **0.476**, with bounds of **[0.333, 0.600]**. |

After trying either route, use {ref}`Read explanation plots <reading-explanation-plots>` to interpret your result.

## Next steps and playbooks

- {doc}`CE in Practice <../sections/in-practice>` for task tutorials and applying CE to your own data. Explore {doc}`conditional (Mondrian) calibration <../foundations/how-to/conditional_calibration>` for predefined groups and {doc}`ensured alternatives <../practitioner/playbooks/ensured-explanations>` for filtering alternative rules.
- {ref}`How CE Works <how-ce-works>` for prediction modes, calibration methods, and assumptions.
- {doc}`Integrate CE with scikit-learn pipelines <../foundations/how-to/integrate_with_pipelines>` and use the {doc}`Task API Comparison <../practitioner/task_api_comparison>` to choose an interface.

```{toctree}
:hidden:
:maxdepth: 2

CE Concepts: The Big Picture <../what-is-ce>
Browser and Python Routes <index>
Quick Start with the CE Library <first-explanation-python>
Installation <installation>
```
