# QuickStart

<span id="get-started-with-calibrated-explanations"></span>

Use this page to see what CE adds to a prediction, choose the output you need, and find your first example.

**Ready to try CE?** {ref}`Explore in your browser <qs-path-a>` or {doc}`install CE <installation>`.

**CE and the `viz` extra already installed?** {ref}`Skip to the Python tutorial imports <first-python-imports>`.

## Why calibrate and explain predictions?

When a machine-learning prediction informs a decision, three questions matter. Do the model’s probabilities match observed outcome frequencies? How uncertain is this prediction? Which feature conditions contribute to it? **Probability calibration** addresses reliability across cases. If a model assigns well-calibrated probabilities near 70% to many cases, the event should occur in about 70% of those cases. A **local explanation** helps readers understand the model's output for one case.

Two models can report the same probability for a case and provide different uncertainty information. For example, an estimate of 0.70 with bounds of 0.68–0.72 is easier to distinguish from a decision threshold of 0.60 than an estimate of 0.70 with bounds of 0.40–0.90. These numbers illustrate how to read bounds.

```{dropdown} New to training, calibration, or test data?
See {doc}`Machine-Learning Essentials <ml-foundations>` for features, labels, and data splits. The {doc}`calibration methods guide <../foundations/concepts/calibration_methods>` explains how CE calibrates outputs for each task.
```

## What CE adds to a machine-learning workflow

A supervised prediction workflow fits a model on labelled training data and uses it to predict outcomes for new cases. Calibrated Explanations (CE) uses a separate, held-out labelled dataset to calibrate the model's outputs. The **wrapper** is the Python interface that connects CE to a scikit-learn-compatible model. You can fit the model through the wrapper or supply an already fitted one. CE uses the calibrated outputs to make predictions with uncertainty and generate local explanations.

```{raw} html
<figure class="ce-figure" id="qs-workflow-figure">
  <a href="../_static/figures/ce-adds-to-workflow.svg" title="Open the figure at full size">
    <picture>
      <source media="(max-width: 767px)" srcset="../_static/figures/ce-adds-to-workflow-narrow.svg" width="360" height="860">
      <img src="../_static/figures/ce-adds-to-workflow.svg" width="920" height="470" alt="Top row, supervised machine learning: training data is used to train an ML model, which becomes a fitted predictive model; given an instance (test data or a new case, features only) it returns a prediction. Bottom row, Calibrated Explanations: CE uses the same fitted model, without retraining it, together with separate labelled calibration data and the instance being explained. It returns four things: the calibrated prediction, task-specific uncertainty information (probability bounds for classification and threshold events, or a prediction interval in the target's units for interval regression), a factual explanation and alternative explanations.">
    </picture>
  </a>
  <figcaption><strong>Figure 1. What CE adds to supervised machine learning.</strong> The fitted model is used as it is; CE adds a separate labelled calibration set and returns the prediction with task-specific uncertainty, a factual explanation and alternative explanations. Use a separate labelled test set to evaluate the resulting workflow. Notice that the two kinds of uncertainty are drawn differently: probability bounds for binary and event outputs, rescaled bounds for multiclass outputs, or an interval in the target's units.</figcaption>
</figure>
```

## Supported tasks and prediction modes

The **task** is what your model predicts: a class or a numerical value. The **mode** determines the question CE answers and how to read the uncertainty it returns. A single fitted regressor can answer either regression question.

| Task | Mode | Example question | CE output |
|---|---|---|---|
| Classification | Binary | How probable is the positive class? | A calibrated class probability with bounds |
| Classification | Multiclass | How probable is each class of an Iris flower? | Calibrated class probabilities with mode-specific bounds |
| Regression | Interval | What is the predicted house value, and what range goes with it? | A numerical prediction with a conformal prediction interval in the target’s units |
| Regression | Probabilistic | How likely is the house value to be at most $300,000? | A calibrated event probability with bounds |

The same fitted regressor can answer both housing questions. For interval regression, read the prediction and its interval in units of house value. For a threshold question, read the probability of the event and its bounds. See {ref}`How CE Works <how-ce-works>` for calibration methods and assumptions.

## Key capabilities

A **capability** is an operation you use once the model has been calibrated.

- **Predict with uncertainty.** Use the calibrated output and its mode-specific bounds or interval.
- **Explain the observed case.** Factual rules show how observed feature conditions contribute to an individual prediction through signed weights with uncertainty bounds.
- **Explore alternatives.** Alternative rules show the calibrated prediction and its uncertainty under different feature conditions.

### Read a first result

Follow {doc}`CE by Example <ce-by-example>` to read all three outputs for one prediction. Then use the {ref}`first-result checklist <first-result-interpretation-checklist>` to identify the output, its uncertainty, and what the alternative changes.

## Choose how to try CE

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} Try CE in your browser
:link: qs-path-a
:link-type: ref

Choose Expert Hub or Decision Lab. Explore on your own or follow a guided example by prediction mode.
:::

:::{grid-item-card} Install CE
:link: installation
:link-type: doc

Set up CE 1.1.3, then follow a Python example, apply CE to your own data, or adapt an existing SHAP or LIME workflow.
:::

::::

## Further reading

### How CE relates to other methods

See {doc}`Comparison with other methods <../compare>` for how CE relates to probability calibration, conformal prediction, and local explainers.

- {doc}`CE in Practice <../sections/in-practice>` for task tutorials and applying CE to your own data. Explore {doc}`conditional (Mondrian) calibration <../foundations/how-to/conditional_calibration>` for predefined groups and {doc}`ensured alternatives <../practitioner/playbooks/ensured-explanations>` for filtering alternative rules.
- {ref}`How CE Works <how-ce-works>` for prediction modes, calibration methods, and assumptions.
- {doc}`Integrate CE with scikit-learn pipelines <../foundations/how-to/integrate_with_pipelines>` and use the {doc}`Task API Comparison <../practitioner/task_api_comparison>` to choose an interface.

```{toctree}
:hidden:
:maxdepth: 2

Try CE in your browser <index>
Install CE <installation>
Classification quickstart <quickstart_classification>
Regression quickstart <quickstart_regression>
Troubleshooting <troubleshooting>
```
