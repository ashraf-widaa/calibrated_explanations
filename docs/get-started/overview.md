# Get Started with Calibrated Explanations

## Why calibrate and explain predictions?

When a model assigns a probability of 70% to many cases, a well-calibrated forecast means the event occurs in about 70% of those cases. An explanation answers a different question: which feature conditions contributed to a particular prediction, and how would the model respond if those conditions changed?

CE calibrates model outputs using separate, held-out labelled data and uses the calibrated outputs to quantify predictive uncertainty and explain individual predictions. See {doc}`CE Concepts: The Big Picture <../what-is-ce>` for the workflow figure and a comparison with other methods.

## Choose a learning route

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} Try CE in your browser
:link: qs-path-a
:link-type: ref

Use Expert Hub to explore a calibrated prediction and its explanations without installing CE.
:::

:::{grid-item-card} Run CE in Python
:link: first-explanation-python
:link-type: doc

Install CE or jump to the imports. Follow one Diabetes classification case using separate training, calibration, and test data.
:::

::::

Prefer to read an example? {doc}`Follow one prediction without code <ce-by-example>`.

## See what CE returns

The worked classification case explains the probability of the **benign** class.

| Capability | What to look for |
|---|---|
| **Predict with uncertainty** | CE reports a calibrated probability of **0.286** with class probability bounds of **[0.167, 0.333]**. |
| **Explain the observed case** | One factual rule has a signed weight of **−0.190**, or **−19 percentage points**, with a weight range of **[−0.314, −0.048]**. The weight compares the observed prediction with predictions under substituted feature values. |
| **Explore an alternative** | Under a different feature condition, the model's calibrated probability of benign is **0.476**, with bounds of **[0.333, 0.600]**. |

After trying either route, use {ref}`Read explanation plots <reading-explanation-plots>` to interpret your result.

## Continue by goal

- {doc}`CE in Practice <../sections/in-practice>` for task tutorials, applying CE to your own data, and optional capabilities such as conditional calibration and filtering.
- {ref}`How CE Works <how-ce-works>` for prediction modes, calibration methods, and assumptions.
- {doc}`Software Architecture & Integration <../sections/software-integration>` for pipelines, APIs, and extensions.

```{toctree}
:hidden:
:maxdepth: 2

CE Concepts: The Big Picture <../what-is-ce>
Browser and Python Routes <index>
Quick Start with the CE Library <first-explanation-python>
Installation <installation>
```
