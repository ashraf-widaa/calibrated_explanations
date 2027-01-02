# Prediction

```{ce-stages} 3
```

:::{div} ce-lead
A prediction call returns the calibrated output for new instances and, on request, the uncertainty that belongs to it. It does not create an explanation.
:::

:::{div} ce-facts
| At a glance | |
|---|---|
| Purpose | Obtain calibrated labels, probabilities or values for new instances |
| Requires | A calibrated wrapper and a two-dimensional feature array |
| Main interface | `predict_proba(X)` and `predict(X)`, with `uq_interval=True` for uncertainty |
| Result | NumPy arrays, or a tuple of arrays when uncertainty is requested |
| Applies to | All modes. The mode determines which method to call. |
:::

## Choose the interface for your question

The same wrapper answers different questions. The method and its arguments select the mode.

| Your question | Call | You receive |
|---|---|---|
| Which class? | `predict(X)` | A label for each instance |
| How probable is each class? | `predict_proba(X)` | A probability for each class |
| What value? | `predict(X)` with a regressor | A value in target units |
| What range for the value? | `predict(X, uq_interval=True, low_high_percentiles=(5, 95))` | The value and its interval |
| How probable is a value of at most `t`? | `predict_proba(X, threshold=t)` | The event probability |
| How probable is a value in `(a, b]`? | `predict_proba(X, threshold=(a, b))` | The event probability |

`threshold` applies only to regression, and a regressor's `predict_proba` requires it. Both mistakes raise a `ValidationError` that names the problem.

## How a prediction is produced

```{ce-flow}
:caption: The ordinary execution path. Nothing is explained, serialized or plotted along the way.
data: New instances | features only
core: Wrapper | checks state and arguments
core: `PredictionOrchestrator` | routes the request
model: Fitted model | raw score or value
core: Calibrator | `VennAbers` or `IntervalRegressor`
output: Arrays | output and optional range
```

1. The wrapper confirms that the runtime is calibrated and applies configured preprocessing.
2. The orchestrator sends the instances to the active calibrator.
3. The calibrator asks your model for raw outputs and translates them, using what it learned from the calibration data.
4. CE shapes the result for the requested mode.

With `calibrated=False` the third step is skipped and you receive the model's own output. This is useful for comparison.

## Classification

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
explainer.calibrate(
    X_cal,
    y_cal,
    feature_names=data.feature_names,
    class_labels={0: "malignant", 1: "benign"},
)
```
:::::

::::{div} ce-cell
```python
probability, (low, high) = explainer.predict_proba(X_test[:3], uq_interval=True)

print("labels:       ", explainer.predict(X_test[:3]))
print("probabilities:", probability.round(3).tolist())
print("lower:        ", low.round(3))
print("upper:        ", high.round(3))
```
```text
labels:        [1 1 0]
probabilities: [[0.011, 0.989], [0.011, 0.989], [0.978, 0.022]]
lower:         [0.989 0.989 0.   ]
upper:         [1.    1.    0.022]
```
::::

**Read the first instance like this.** Column 1 of `probability` is the calibrated probability of class `1`, here *benign*. The lower and upper values belong to that same class, whichever class is predicted.

The *predicted class* and the *explained probability* can therefore differ. The third instance is predicted as `0` (*malignant*), yet its reported range still describes the probability of *benign*.

**Multiclass classification** returns one column per class, and the bounds have the same shape. By default CE rescales the bounds together with the probabilities, so an upper bound can exceed 1. With `normalization="simplex"`, the raw bounds for each class are kept and only the point probabilities are normalized.

## Regression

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
value, (low, high) = regressor.predict(
    R_test[:3], uq_interval=True, low_high_percentiles=(5, 95)
)
print("value:", value.round(1))
print("from: ", low.round(1))
print("to:   ", high.round(1))

event, (low, high) = regressor.predict_proba(R_test[:3], threshold=150, uq_interval=True)
print("P(Y <= 150):", event[:, 1].round(3))
print("bounds:     ", low.round(3), high.round(3))
```
```text
value: [145.5 192.  148.6]
from:  [50.2 96.7 53.3]
to:    [242.8 289.4 246. ]
P(Y <= 150): [0.636 0.429 0.571]
bounds:      [0.6   0.333 0.5  ] [0.7   0.5   0.667]
```
::::

The two calls use one calibrated regressor but answer different questions. The first interval is in target units. The second pair bounds a probability. They cannot be compared with each other.

Percentiles may be one-sided: `low_high_percentiles=(-np.inf, 90)` gives an upper limit only.

## Output structure

For `n` instances and `k` classes:

| Mode | Call | Output | Each bound |
|---|---|---|---|
| Binary classification | `predict_proba(X)` | `(n, 2)` | `(n,)` for class 1 |
| Multiclass classification | `predict_proba(X)` | `(n, k)` | `(n, k)` |
| Interval regression | `predict(X)` | `(n,)` | `(n,)` in target units |
| Probabilistic regression | `predict_proba(X, threshold=t)` | `(n, 2)` | `(n,)` for the event, column 1 |

Without `uq_interval=True` you receive only the output array. With it you receive `(output, (low, high))`. A single instance must still be two-dimensional, as in `X_test[:1]`.

{ref}`Prediction and explanation contracts <ce-api-output-contracts>` is the full reference.

## Optional capability: rejection

Rejection marks instances for which the calibrated evidence does not single out one answer. It changes the return type: instead of arrays you receive a `RejectResult`.

::::{div} ce-cell
```python
from calibrated_explanations.core.reject.policy import RejectPolicy

result = explainer.predict_proba(X_test, reject_policy=RejectPolicy.FLAG)
print(type(result).__name__, "|", int(result.rejected.sum()), "of", len(X_test), "flagged")
```
```text
RejectResult | 1 of 100 flagged
```
::::

Rejection is available for classification and for probabilistic regression. Interval regression without a threshold is not supported. What happens to a flagged case is a decision for your application. See the {doc}`reject policy guide <../../practitioner/advanced/reject-policy>`.

## Limitations

- The ranges describe behaviour over many cases. They do not guarantee one case. {doc}`Calibrated interval semantics <../../foundations/concepts/calibrated_interval_semantics>` gives the statement for each mode.
- Probabilities for different thresholds are calibrated separately, so they need not increase steadily with the threshold.
- Releases before 1.1.3 could invert the probability of a threshold event that held for every calibration case used. Recalculate such results with 1.1.3.

**Related:** {doc}`tutorials by mode <../../tutorials/index>` · {doc}`evaluate CE on your own data <../../practitioner/evaluate_ce>`
