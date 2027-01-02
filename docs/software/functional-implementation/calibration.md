# Calibration

```{ce-stages} 2
```

:::{div} ce-lead
Calibration relates the fitted model's outputs to known outcomes. Everything CE returns afterwards, both predictions and explanations, rests on this step.
:::

:::{div} ce-facts
| At a glance | |
|---|---|
| Purpose | Learn how model outputs relate to outcomes on held-out data |
| Requires | A fitted model and labelled calibration data |
| Main interface | `calibrate(X_cal, y_cal, feature_names=…, class_labels=…)` |
| Result | The same wrapper, now holding a calibrated runtime (`CalibratedExplainer`) |
| Applies to | All modes, with a different method for classification and regression |
:::

## Purpose, scientific context and prerequisites

A raw score of 0.9 only says that the model is confident. To learn what such a score is worth, CE compares the model's outputs with the true outcomes of cases it has not seen. The model is not changed. CE adds a separate layer that translates its outputs.

You need a fitted model and a labelled calibration set. The statistical interpretation also requires that calibration cases and new instances are exchangeable. {ref}`Statistical properties and limitations <ce-statistical-properties>` explains what this means.

## The public call, implementation flow and resulting state

:::::{dropdown} Setup for the cells on this page
```python
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

from calibrated_explanations import WrapCalibratedExplainer

data = load_breast_cancer()
X_rest, X_test, y_rest, y_test = train_test_split(
    data.data, data.target, test_size=100, stratify=data.target, random_state=42
)
X_proper, X_cal, y_proper, y_cal = train_test_split(
    X_rest, y_rest, test_size=150, stratify=y_rest, random_state=42
)

explainer = WrapCalibratedExplainer(RandomForestClassifier(random_state=42))
explainer.fit(X_proper, y_proper)
```
:::::

::::{div} ce-cell
```python
explainer.calibrate(
    X_cal,
    y_cal,
    feature_names=data.feature_names,
    class_labels={0: "malignant", 1: "benign"},
)

print("calibrated:", explainer.calibrated)
print("runtime:   ", type(explainer.explainer).__name__)
print("calibrator:", type(explainer.explainer.interval_learner).__name__)
```
```text
calibrated: True
runtime:    CalibratedExplainer
calibrator: VennAbers
```
::::

CE infers the task from the model. A model with `predict_proba` is treated as a classifier, and any other model as a regressor. Internally, one call performs these steps:

```{ce-flow}
:caption: What happens inside `calibrate()`. If a step fails, the wrapper returns to its previous state.
data: Calibration data | features and labels
core: Check | model state, shapes and options || optional: Preprocess | if a preprocessor is configured || optional: Categories | if `bins` or `mc` is given
core: Runtime | `CalibratedExplainer` stores data, names and labels
core: Calibrator | fitted for the task
output: Calibrated wrapper | ready to predict or explain
```

`calibrate()` returns the wrapper, so calls can be chained. The wrapper delegates every later request to the runtime in `explainer.explainer`.

Feature discretization does not happen here. CE divides features into ranges when you first request an explanation, because factual and alternative explanations use different divisions.

## Calibration mechanisms by prediction task and mode

| Mode | Calibrator object | What is fitted | When |
|---|---|---|---|
| Binary classification | `VennAbers` | Relation between the positive-class score and the labels | During `calibrate()` |
| Multiclass classification | `VennAbers` | One such relation per class, against all other classes | During `calibrate()` |
| Interval regression | `IntervalRegressor` | A conformal predictive system on the residuals | During `calibrate()` |
| Probabilistic regression | `IntervalRegressor` | CPS scores on one part of the data, then Venn–Abers on the other | The event is calibrated when you pass a `threshold` |

You do not choose between the two regression modes at this stage. One calibrated regressor serves both, and the `threshold` argument of a later call selects the probabilistic mode.

{doc}`Calibration methods <../../foundations/concepts/calibration_methods>` derives these constructions.

## Optional conditional calibration and difficulty estimation

**Conditional calibration** fits a separate calibrator for each category you define, such as a region or a device type. Use it when a group needs its own calibration. Every group then has less data to calibrate on.

| Option | Use it when | Later calls |
|---|---|---|
| `bins=labels` | You have a category for every case | Pass `bins` for every new instance |
| `mc=categorizer` | The category can be computed from the features | Categories are derived automatically |

Both options work in every mode. {doc}`Configure conditional calibration <../../foundations/how-to/conditional_calibration>` covers the rules.

**Difficulty estimation** scales regression intervals. Without it, every instance receives an interval of roughly the same width. With it, harder cases receive wider intervals.

:::::{dropdown} Setup for the cells on this page
```python
from sklearn.datasets import load_diabetes
from sklearn.ensemble import RandomForestRegressor

progression = load_diabetes()
R_rest, R_test, t_rest, t_test = train_test_split(
    progression.data, progression.target, test_size=90, random_state=42
)
R_proper, R_cal, t_proper, t_cal = train_test_split(
    R_rest, t_rest, test_size=120, random_state=42
)
regressor = WrapCalibratedExplainer(RandomForestRegressor(random_state=42))
regressor.fit(R_proper, t_proper)
regressor.calibrate(R_cal, t_cal, feature_names=progression.feature_names)
```
:::::

::::{div} ce-cell
```python
from crepes.extras import DifficultyEstimator

_, (low, high) = regressor.predict(R_test[:4], uq_interval=True)
print("without:", (high - low).round(0))

estimator = DifficultyEstimator().fit(X=R_proper, y=t_proper)
regressor.set_difficulty_estimator(estimator)
_, (low, high) = regressor.predict(R_test[:4], uq_interval=True)
print("with:   ", (high - low).round(0))
```
```text
without: [193. 193. 193. 193.]
with:    [168. 255. 188. 187.]
```
::::

Different widths do not show that the intervals are better. Check coverage on independent data, as described in {doc}`Evaluate CE on your own data <../../practitioner/evaluate_ce>`.

## Advanced out-of-bag calibration, recalibration and state management

**Out-of-bag calibration.** A bagging ensemble can be calibrated on its own training rows with `oob=True`. Each row is then scored only by the trees that did not see it. This saves data, but exact finite-sample validity no longer applies, and several options cannot be combined with it. It requires CE 1.1.2 or later, because earlier releases implemented it incorrectly. {doc}`Calibrate on out-of-bag predictions <../../foundations/how-to/out_of_bag_calibration>` gives the requirements and the remediation steps.

**Recalibration.** Calling `calibrate()` again replaces the previous calibration. Conditional settings are reset unless you pass `reuse_conditional=True` with a stored categorizer. Recalibrate when you retrain the model, or when the cases you receive no longer resemble the calibration data. CE does not monitor for such changes.

**Version-specific behaviour.**

| Situation | CE 1.1.2 and earlier | CE 1.1.3 (documented here) |
|---|---|---|
| A class is missing from multiclass calibration data | No error, and probabilities can end up in the wrong column | `ValidationError` names the missing classes |
| A threshold event holds for every calibration case used | The probability can be inverted | Corrected |

If you used an earlier release in either situation, upgrade and calculate the results again.

**Related:** {doc}`component view of calibration <../architecture/index>` · {doc}`parameter reference <../../foundations/concepts/parameter-reference>`
