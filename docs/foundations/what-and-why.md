(ce-what-why)=
# CE: What & Why

<span id="understand-calibrated-explanations"></span><span id="understand-ce"></span><span id="context-and-foundations"></span>

:::{div} ce-lead
Calibrated Explanations (CE) is a method, and a Python library, for explaining individual predictions of supervised models. It first calibrates the prediction, then explains the calibrated result and reports uncertainty for both.
:::

## Motivation and research gaps

A model evaluated on a test set is known to perform well or badly *on average*. Someone who acts on *one* prediction needs more than that.

::::{grid} 1 1 2 3
:gutter: 3
:class-container: ce-grid

:::{grid-item-card} Prediction reliability
:class-card: ce-card ce-ic-scale ce-t-blue

Many models return scores that look like probabilities but do not match observed frequencies. A score of 0.9 may be right far less often than 90% of the time.
:::

:::{grid-item-card} Predictive uncertainty
:class-card: ce-card ce-ic-bars ce-t-teal

A single number does not show how much support it has. Two instances can receive the same score with very different uncertainty.
:::

:::{grid-item-card} Explainability
:class-card: ce-card ce-ic-search ce-t-amber

Local explanations are usually computed from the raw model output. They inherit its miscalibration and rarely say how firm each reason is.
:::

::::

These three problems are connected. An explanation of an unreliable score explains the wrong quantity, and an explanation without uncertainty hides which reasons are weak. {doc}`Why Calibrated Explanations <../get-started/why-ce>` develops the argument with one worked case.

(calibration-first)=

Calibration should not be confused with accuracy. {ref}`Calibration is not accuracy <calibration-vs-accuracy>` shows why a model can have one without the other.

## Scientific contributions

CE combines established calibration methods with a rule-based explanation procedure. The table links each contribution to something you can observe in the output.

| Contribution | How it responds to the gap | What you observe |
|---|---|---|
| Calibrated outputs | Model outputs are related to known outcomes on held-out data before anything is explained | A calibrated probability, or a median from a predictive distribution |
| Mode-specific uncertainty | Each prediction mode has its own construction | Probability bounds, a prediction interval, or bounds of an event probability |
| Factual explanations | The calibrated output is compared with outputs for substituted feature values | Conditions that hold for the instance, each with a signed weight and a range |
| Alternative explanations | The same substitutions are reported as scenarios | The calibrated prediction under a different condition, with a range |
| Advanced methods | Calibration within groups, normalization by difficulty, guarded substitutions, rejection and conjunctive rules | The same outputs, adapted to groups, difficult cases or combined conditions |

Plotting, serialization, plugins and configuration are functions of the *software*. They make the method usable, but they are not scientific contributions. The {doc}`CE Library Lifecycle <../software/index>` describes them. {doc}`Theory & Literature <../researcher/advanced/theory_and_literature>` lists the publications behind each contribution.

## Scope and applicability

CE applies to supervised prediction on features you can name, with a compatible model and labelled calibration data. Choose the mode by the question you want answered.

| Mode | Question CE answers | Output | Condition |
|---|---|---|---|
| Binary classification | How probable is the positive class? | Probability with bounds | The classifier provides `predict_proba` |
| Multiclass classification | How probable is each class? | Probability with bounds per class | The same, with every class in the calibration set |
| Interval regression | What value should I expect, and in what range? | Value with a prediction interval | The regressor provides `predict` |
| Probabilistic regression | How probable is a value at or below a threshold? | Event probability with bounds | A threshold that is meaningful for your problem |

CE does **not** make a weak model accurate, establish causes, or detect that the population has changed. Its statistical statements depend on assumptions about the calibration data. {ref}`Statistical properties and limitations <ce-statistical-properties>` explains them.

For a full comparison of modes and capabilities, see {doc}`Tasks, modes and capabilities <../get-started/ce-tasks-and-modes>`.

## Relationship to other methods

CE overlaps with several families of methods. The difference lies in what each one explains or returns.

| Method | What it provides | How CE relates to it |
|---|---|---|
| SHAP | Additive contributions of features to a model output | CE weights are not additive. They compare calibrated predictions and carry a range. |
| LIME | Coefficients of a simple model fitted around one instance | CE queries the calibrated model directly and does not fit a surrogate. |
| Counterfactual explanations | A changed instance that receives a different prediction | CE alternatives report predictions under changed conditions. They need not change the predicted class and are not optimized to be minimal. |
| Probability calibration | Probabilities that agree better with observed frequencies | CE uses Venn–Abers calibration and then explains the calibrated output. |
| Conformal prediction | Prediction sets or intervals with coverage statements | CE uses conformal predictive systems for regression and adds explanations. |

SHAP and LIME can also be applied to calibrated model outputs. The methods answer different questions, so this page does not rank them. {doc}`Comparison with other methods <../compare>` is the full reference, and the wording of that comparison remains under review by the CE authors.

**Next:** {doc}`How CE Works <how-ce-works>` explains the methods. {doc}`CE in Practice <../practitioner/index>` lets you try them.

:::{div} ce-tier
Entry-point tier: Tier 1.
:::

```{toctree}
:hidden:
:maxdepth: 1

Why Calibrated Explanations <../get-started/why-ce>
Tasks, Modes and Capabilities <../get-started/ce-tasks-and-modes>
Comparison with Other Methods <../compare>
```
