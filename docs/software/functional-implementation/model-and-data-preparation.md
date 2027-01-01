# Model and Data Preparation

```{ce-stages} 1
```

:::{div} ce-lead
Before CE can calibrate anything, it needs a fitted model it can query and labelled data the model has never seen. This stage provides both.
:::

:::{div} ce-facts
| At a glance | |
|---|---|
| Purpose | Connect a compatible fitted model to CE and reserve data for calibration and evaluation |
| Requires | Labelled data, and a model with `predict` (classifiers also need `predict_proba`) |
| Main interface | `WrapCalibratedExplainer(model)`, then `fit(X_proper, y_proper)` if the model is not trained |
| Result | A wrapper that is fitted but not yet calibrated |
| Applies to | All prediction modes |
:::

## Data Roles and Requirements

Calibration measures how model outputs relate to outcomes on cases the model did not learn from. If the same cases are used for training, the model looks more reliable than it is, and every later range inherits that error. Each data set therefore has one role.

| Data | Labels | Used for |
|---|---|---|
| Proper training set | Required | Fitting the model and any preprocessing |
| Calibration set | Required | Calibrating the fitted model's outputs |
| Independent test set | Required | Evaluating the calibrated result |
| New instances | Not needed | Prediction and explanation |

Divide the data before you fit any preprocessing. For classification, use a stratified split so that every class appears in the calibration set.

CE cannot tell whether your calibration cases were also used for training, and it raises no error if they were. Keeping the sets apart is your responsibility.

```{ce-flow}
:caption: Two preparation routes lead to the same state. The calibration and test sets stay untouched until later stages.
data: Labelled data | split before preprocessing
data: Proper training set | fits the model || data: Calibration set | reserved for stage 2 || data: Independent test set | reserved for evaluation
model: Unfitted model | `fit()` through the wrapper || model: Fitted model | wrapped as it is
core: `WrapCalibratedExplainer` | fitted, not yet calibrated
```

## Compatible Predictive Models

CE treats the model as a function it can call many times. It does not inspect the model's internals, so any estimator with the scikit-learn-style interface can be used.

| Mode | Methods the model must provide |
|---|---|
| Binary and multiclass classification | `predict` and `predict_proba` |
| Interval and probabilistic regression | `predict` |

Without `predict_proba`, `calibrate()` fails for a classifier. `LinearSVC`, for example, needs a wrapper that supplies probabilities.

## Model Wrapping and Training

The wrapper tracks the state of the model. It recognizes whether the model is already fitted, and uses this to decide which calls are allowed.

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
```
:::::

**Route 1. Fit through the wrapper.** `fit()` passes the proper training data to your model.

::::{div} ce-cell
```python
explainer = WrapCalibratedExplainer(RandomForestClassifier(random_state=42))
print("before fit:", explainer.fitted, explainer.calibrated)

explainer.fit(X_proper, y_proper)
print("after fit: ", explainer.fitted, explainer.calibrated)
```
```text
before fit: False False
after fit:  True False
```
::::

**Route 2. Wrap a fitted model.** CE uses the same model object and does not train it again.

::::{div} ce-cell
```python
model = RandomForestClassifier(random_state=42).fit(X_proper, y_proper)
wrapped = WrapCalibratedExplainer(model)

print("fitted:", wrapped.fitted, "| calibrated:", wrapped.calibrated)
print("same model object:", wrapped.learner is model)
```
```text
fitted: True | calibrated: False
same model object: True
```
::::

A *fitted model* and a *calibrated runtime* are different things. After this stage the wrapper can only return the model's own, uncalibrated output, and it warns when you ask for it. Explanations are not available yet:

::::{div} ce-cell
```python
from calibrated_explanations.core.exceptions import NotFittedError

try:
    wrapped.explain_factual(X_test[:1])
except NotFittedError as error:
    print(error)
```
```text
The WrapCalibratedExplainer must be calibrated before explaining.
```
::::

Calling `fit()` again on a wrapper that is already calibrated keeps the earlier calibration data and rebuilds the calibrators for the new model. Check that the new training data does not overlap with that calibration set.

## Preprocessing and Feature Representation

An explanation refers to features by position. The columns must therefore have the same meaning and order in training, calibration and every later call.

- **Arrays are the common representation.** CE passes NumPy arrays to your model, even if you supply a pandas DataFrame.
- **Pipelines that select columns by name can fail.** The names are lost in the array. Use positional selectors, or let CE apply the preprocessing through `ExplainerConfig`.
- **Names are labels for reading.** Pass `feature_names` to `calibrate()`. In CE 1.1.2, the column names of a DataFrame are not adopted automatically.
- **Preprocessing is fitted on the proper training set only.** Fitting a scaler on all data leaks information into calibration and evaluation.

{doc}`Integrate with scikit-learn pipelines <../../foundations/how-to/integrate_with_pipelines>` shows how to test a fitted pipeline and how to configure a preprocessor.

## Public Interfaces and Configuration

| Interface | Use it to |
|---|---|
| `WrapCalibratedExplainer(model)` | Wrap a fitted or unfitted model |
| `fit(X_proper, y_proper)` | Train the wrapped model |
| `fitted`, `calibrated`, `learner` | Check the state and reach the model |
| `ExplainerConfig(...)` and `WrapCalibratedExplainer.from_config(config)` | Set preprocessing and defaults in one place |

See {doc}`Explainer classes <../../api/calibrated_explainer>` for signatures and {doc}`Configuration & Extensibility <../configuration-extensibility>` for the available settings.

## Prepare for Calibration

Before you continue, check that:

1. `explainer.fitted` is `True`.
2. The calibration set was not used to train the model or fit preprocessing.
3. The calibration set contains every class, or covers the range of the target.
4. The columns are in training order and contain no missing values that the model cannot handle.

**Related:** {doc}`data sets and their roles <../../get-started/ml-foundations>` · {doc}`integrate CE with your own data <../../practitioner/integrate-ce>`
