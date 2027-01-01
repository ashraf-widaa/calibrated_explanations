# Explanation

```{ce-stages} 4
```

:::{div} ce-lead
CE explains a prediction by asking the calibrated model what it would predict if one feature were different. Factual and alternative explanations are two ways to report the answers.
:::

:::{div} ce-facts
| At a glance | |
|---|---|
| Purpose | Show which feature conditions drive a calibrated prediction, and what it would be under other conditions |
| Requires | A calibrated wrapper. No earlier prediction call is needed. |
| Main interface | `explain_factual(X)` and `explore_alternatives(X)` |
| Result | A collection with one explanation object per instance |
| Applies to | All modes. Pass `threshold` for probabilistic regression. |
:::

## The shared mechanism

Both kinds of explanation rely on calibrated evaluations of slightly changed instances.

```{ce-flow}
:caption: How rules are constructed. Each substituted instance goes through the same calibrated model as the original.
output: Original prediction | the calibrated output for the instance
core: Conditions | each feature is divided into ranges or categories
core: Substitution | one feature receives representative values from another range
core: Calibrated evaluation | output and bounds for each substitute
core: Factual rule | compare with the original || core: Alternative rule | report the substituted output
output: Explanation object | rules for one instance
```

1. **Original prediction.** CE calculates the calibrated output of the instance. In classification this is the probability of the positive class, or of the predicted class when there are more than two.
2. **Conditions.** Numerical features are divided into ranges, using the calibration data. Factual explanations use one split per feature, and alternative explanations can use several. Categorical features use their categories.
3. **Substitution.** For each feature, CE selects representative calibration values from a range (by default the 25th, 50th and 75th percentiles) and places them in copies of the instance. The other features keep their values.
4. **Calibrated evaluation.** Every copy is predicted with the calibrated model, and the results are averaged within each range.
5. **Rule construction.** The averages become rules, as described below.

The cost therefore grows with the number of features and ranges. This description covers the standard path. Guarded and plugin-based explanations use other internal steps.

## Factual explanations

A factual rule contains a condition that *holds* for the instance. Its weight is the original calibrated output minus the average output for substituted values.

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
case = X_test[91:92]  # one row, still two-dimensional
factual = explainer.explain_factual(case)

print("probability of benign:", round(float(factual[0].predict), 3))
strongest = sorted(factual[0].list_rules(), key=lambda rule: -abs(rule["weight"]))
for rule in strongest[:4]:
    interval = rule["uncertainty_interval"]
    print(
        f"{rule['condition']:<28} {rule['weight']:+.3f} "
        f"[{interval['lower']:+.3f}, {interval['upper']:+.3f}]"
    )
```
```text
probability of benign: 0.412
mean radius > 14.98          -0.303 [-0.588, -0.188]
mean perimeter > 96.40       -0.303 [-0.588, -0.188]
worst radius > 16.64         -0.303 [-0.588, -0.188]
worst concave points > 0.11  -0.255 [-0.588, -0.088]
```
::::

**Read a row like this.** The observed condition `mean radius > 14.98` has weight −0.303. With typical values below 14.98 instead, the calibrated probability of *benign* would be 0.303 higher. The whole range lies below zero, so in this comparison the direction does not depend on which end of the range you take.

On the probability scale, a weight of −0.303 means 30.3 percentage points, not a relative change of 30%. In interval regression, weights are in target units.

Keep the explained quantity in mind. These signs refer to the probability of *benign*, although 0.412 leads to the predicted class *malignant*.

## Alternative explanations

An alternative rule contains a condition that does *not* hold for the instance. It reports the substituted output itself.

::::{div} ce-cell
```python
alternatives = explainer.explore_alternatives(case)

print("original probability of benign:", round(float(alternatives[0].predict), 3))
ordered = sorted(alternatives[0].list_rules(), key=lambda rule: -rule["alternative_prediction"])
for rule in ordered[:2] + ordered[-2:]:
    interval = rule["uncertainty_interval"]
    print(
        f"{rule['condition']:<28} {rule['alternative_prediction']:.3f} "
        f"[{interval['lower']:.3f}, {interval['upper']:.3f}]"
    )
```
```text
original probability of benign: 0.412
mean radius < 14.98          0.714 [0.600, 1.000]
mean perimeter < 105.20      0.714 [0.600, 1.000]
worst area > 921.75          0.297 [0.111, 0.375]
worst concave points > 0.14  0.297 [0.111, 0.375]
```
::::

**Read a row like this.** If `mean radius < 14.98` held instead, the calibrated probability of *benign* would be 0.714. That alternative would change the predicted class. If `worst area > 921.75` held, the probability would fall to 0.297, which reinforces the prediction *malignant*.

The first row also shows how the two kinds of explanation are related. The factual weight is the difference between the two predictions: 0.412 − 0.714 = −0.30.

Alternatives are not recommended actions. They describe the model's response and ignore whether a change is possible. They are also not minimal counterfactuals, because CE does not search for the smallest change that flips a decision.

## What is explained in each mode

| Mode | Call | The explained quantity |
|---|---|---|
| Binary classification | `explain_factual(X)` | Probability of class 1 |
| Multiclass classification | `explain_factual(X)` | Probability of the predicted class |
| Interval regression | `explain_factual(X, low_high_percentiles=(5, 95))` | The predicted value |
| Probabilistic regression | `explain_factual(X, threshold=t)` | Probability of `Y <= t` |

`explore_alternatives` accepts the same arguments. For probabilistic regression, use the same `threshold` in prediction and explanation calls. Otherwise the results describe different events.

## Optional explanation capabilities

| Capability | Argument | Effect |
|---|---|---|
| Guarded explanations | `guarded_options=GuardedOptions(...)` | Removes substituted values that look unlike the calibration data |
| Excluded features | `features_to_ignore=[...]` | Creates no rules for the listed features |
| Conditional calibration | `bins=...` | Uses the calibrator of the instance's category |
| Rejection | `reject_policy=...` | Returns a reject-aware collection |
| All-class explanations | `multi_labels_enabled=True` | Explains every class (experimental, multiclass) |

{doc}`Explore Optional Capabilities <../../tutorials/optional-capabilities>` shows the most common ones in use.

## Returned objects

| Call | Collection | Item |
|---|---|---|
| `explain_factual(X)` | `CalibratedExplanations` | `FactualExplanation` |
| `explore_alternatives(X)` | `AlternativeExplanations` | `AlternativeExplanation` |

The next stage shows how to read, refine and present these objects.

## Limitations

- Weights are separate comparisons. They do not add up to the prediction.
- A weight range is not a confidence interval with formal coverage, and a range that excludes zero is not a significance test.
- Substitution changes one feature at a time, so it can create unrealistic combinations when features are strongly related.
- An explanation describes the model, not the real-world process.

**Related:** {ref}`explanation methodology <ce-explanation-methodology>` · {doc}`interpret calibrated explanations <../../foundations/how-to/interpret_explanations>` · {doc}`explanation structures <../../foundations/concepts/explanation_structures>`
