# Get Started with Calibrated Explanations

## Why calibrate and explain predictions?

When a machine-learning prediction informs a decision, three questions matter. Do the model’s probabilities match observed outcome frequencies? How uncertain is this prediction? Which feature conditions contribute to it? **Probability calibration** addresses reliability across cases. If a model assigns well-calibrated probabilities near 70% to many cases, the event should occur in about 70% of those cases. A **local explanation** helps readers understand the model's output for one case.

## What CE adds to a machine-learning workflow

A supervised prediction workflow fits a model on labelled training data and uses it to predict outcomes for new cases. Calibrated Explanations (CE) uses a separate, held-out labelled dataset to calibrate the model's outputs. The **wrapper** is the Python interface that connects CE to a scikit-learn-compatible model. You can fit the model through the wrapper or supply an already fitted one. CE uses the calibrated outputs to make predictions with uncertainty and generate local explanations.

```{raw} html
<figure class="ce-figure" id="qs-workflow-figure">
  <a href="../_static/figures/ce-adds-to-workflow.svg" title="Open the figure at full size">
    <picture>
      <source media="(max-width: 600px)" srcset="../_static/figures/ce-adds-to-workflow-narrow.svg">
      <img src="../_static/figures/ce-adds-to-workflow.svg" width="920" height="470" alt="Top row, supervised machine learning: training data is used to train an ML model, which becomes a fitted predictive model; given an instance (test data or a new case, features only) it returns a prediction. Bottom row, Calibrated Explanations: CE uses the same fitted model, without retraining it, together with separate labelled calibration data and the instance being explained. It returns four things: the calibrated prediction, task-specific uncertainty information (probability bounds for classification and threshold events, or a prediction interval in the target's units for interval regression), a factual explanation and alternative explanations.">
    </picture>
  </a>
  <figcaption><strong>Figure 1. What CE adds to supervised machine learning.</strong> The fitted model is used as it is; CE adds a separate labelled calibration set and returns the prediction with task-specific uncertainty, a factual explanation and alternative explanations. Use a separate labelled test set to evaluate the resulting workflow. Notice that the two kinds of uncertainty are drawn differently: probability bounds for binary and event outputs, rescaled bounds for multiclass outputs, or an interval in the target's units.</figcaption>
</figure>
```

CE supports four prediction modes across two tasks. Classification can be binary or multiclass. Regression can return an interval for a numerical outcome or a probability for a defined event. Classification gives class probabilities with bounds. Numerical regression gives a prediction interval in the target’s units. Probabilistic regression gives a probability with bounds for a defined event, such as the target exceeding a threshold. See {ref}`How CE Works <how-ce-works>` for the methods and assumptions.

## How CE relates to other methods

Platt scaling and isotonic regression adjust class probabilities to better match observed outcome frequencies. Conformal prediction provides prediction sets or intervals with coverage guarantees under stated assumptions. Local explanation methods such as LIME and SHAP explain model outputs, including calibrated outputs when supplied with a calibrated prediction function. CE combines calibration, predictive uncertainty, and local rule explanations so readers can examine all three for the same case. See {ref}`Understand CE: What and why <ce-what-why>` for more context.

## Read a first result

In {doc}`CE by Example <ce-by-example>`, the model originally estimates the probability of **benign** at **0.16**. The calibrated probability and both explanations below refer to that class. The predicted label is **malignant**. The browser and Python walkthroughs use the Diabetes dataset. The same reading steps apply.

| Capability | What to look for |
|---|---|
| **Predict with uncertainty** | CE reports a calibrated probability of **0.286** with class probability bounds of **[0.167, 0.333]**. |
| **Explain the observed case** | The observed condition `worst concave points > 0.14` has a signed weight of **−0.190**, or **−19 percentage points**, with a weight range of **[−0.314, −0.048]**. The weight compares the calibrated prediction for the observed case with predictions obtained by substituting other values for that feature. |
| **Explore an alternative** | Under `worst concave points < 0.14`, the model's calibrated probability of benign is **0.476**, with bounds of **[0.333, 0.600]**. |

## Choose how to try CE

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} Try CE in your browser
:link: qs-path-a
:link-type: ref

Explore a prediction in Expert Hub, or follow a worked case without code.
:::

:::{grid-item-card} Quick Start with the CE Library
:link: first-explanation-python
:link-type: doc

Install CE, then run a Diabetes classification example to generate a calibrated prediction and both types of explanation.
:::

::::

After trying either route, use {ref}`Read explanation plots <reading-explanation-plots>` to interpret your result.

## Continue after your first result

- {doc}`CE in Practice <../sections/in-practice>` for task tutorials and applying CE to your own data. Explore {doc}`conditional (Mondrian) calibration <../foundations/how-to/conditional_calibration>` for predefined groups and {doc}`ensured alternatives <../practitioner/playbooks/ensured-explanations>` for filtering alternative rules.
- {ref}`How CE Works <how-ce-works>` for prediction modes, calibration methods, and assumptions.
- {doc}`Integrate CE with scikit-learn pipelines <../foundations/how-to/integrate_with_pipelines>` and use the {doc}`Task API Comparison <../practitioner/task_api_comparison>` to choose an interface.

```{toctree}
:hidden:
:maxdepth: 2

Try CE in your browser <index>
Quick Start with the CE Library <first-explanation-python>
Installation <installation>
```
