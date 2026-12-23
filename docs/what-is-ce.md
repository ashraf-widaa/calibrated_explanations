# CE Concepts: The Big Picture

<span id="get-the-big-picture"></span>

<span id="what-ce-is-and-what-it-adds"></span>

Calibrated Explanations (CE) calibrates a model's predictions on separate labelled data and explains individual calibrated predictions. This overview follows one classification case.

## The CE workflow

```{figure} _static/figures/ce-adds-to-workflow.svg
:alt: The fitted model and separate labelled calibration data feed the CE workflow, yielding a calibrated prediction with uncertainty and factual and alternative explanations.

CE wraps a compatible fitted model and calibrates its outputs using separate labelled data. The calibrated output is the basis for both types of explanation.
```

The Python wrapper can also fit a model on training data before calibration. Choose classification for class probabilities with bounds, numerical regression for a prediction interval, or probabilistic regression for the probability of a defined event with bounds. To adapt the workflow, use options such as conditional calibration, rule conjunctions or alternative filters where supported. See {ref}`How CE Works <how-ce-works>` for the methods and {doc}`CE in Practice <sections/in-practice>` for recipes.

(wic-problem)=

## The problem: a prediction and an explanation are not enough

A model score can look like a probability even when it differs from observed outcome frequencies. For a particular case, readers may also want to see the uncertainty and which feature conditions contribute to the prediction.

(wic-calibration)=

## Calibration is not accuracy

Accuracy asks how often the predicted class is correct. Calibration asks whether outcomes occur at the rates the probabilities suggest. Among comparable cases assigned a probability of about 0.7, a well-calibrated forecast should be followed by the outcome in about 70% of cases.

(wic-adds)=

## What Calibrated Explanations adds

<span id="what-ce-adds"></span>

In the worked breast-cancer example, the model's raw score for a benign outcome is 0.16. CE reports a calibrated probability of 0.286 with bounds of 0.167 and 0.333. The predicted class is malignant.

- **Factual explanation.** CE lists the observed feature conditions with signed weights and ranges that show how they contribute to the calibrated output.
- **Alternative explanation.** CE reports the calibrated prediction and its bounds under a different feature condition.

{doc}`Follow the same case without code <get-started/ce-by-example>`.

(wic-guarantees)=

## What Calibrated Explanations guarantees, and what it does not

<span id="what-ce-guarantees-and-what-it-does-not"></span>

Probability bounds, regression prediction intervals, and explanation-weight ranges describe different quantities. Their interpretation depends on the mode and its assumptions. See {doc}`Guarantees and limits by mode <foundations/concepts/calibrated_interval_semantics>`.

(wic-fit)=

## When Calibrated Explanations is a good fit

<span id="when-ce-is-a-good-fit"></span>

CE is useful when you want to examine individual predictions and can reserve labelled data for calibration. It works with scikit-learn-compatible classification and regression models.

(wic-compare)=

## How Calibrated Explanations relates to other methods

<span id="how-ce-relates-to-other-methods"></span>

See {doc}`Comparison with other methods <compare>` for how CE relates to feature attribution, counterfactual explanations, and conformal prediction tools.

<span id="where-to-go-next"></span>

## Interpreting a concrete Calibrated Explanations output

<span id="interpreting-a-concrete-ce-output"></span>

{doc}`get-started/ce-by-example` follows one prediction through calibration,
factual rules and alternatives. The
{doc}`interpretation guide <foundations/how-to/interpret_explanations>`
explains the returned quantities, while
{doc}`foundations/concepts/calibration_methods` develops the statistical
construction behind them.

**Try it in Python.** Open {doc}`Quick Start with the CE Library <get-started/first-explanation-python>` to generate an explanation.

For the published methods, see {doc}`Research and Reproducibility <researcher/index>`.
