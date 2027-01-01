# Result Inspection and Refinement

```{ce-stages} 5
```

:::{div} ce-lead
An explanation call returns Python objects. This stage reads their contents, combines or filters their rules, and presents them as plots or text.
:::

:::{div} ce-facts
| At a glance | |
|---|---|
| Purpose | Read, refine and present the rules of an explanation |
| Requires | A collection from `explain_factual()` or `explore_alternatives()` |
| Main interfaces | `list_rules()`, `add_conjunctions()`, alternative filters, `plot()`, `to_narrative()` |
| Result | Rule records, refined explanations, figures or narratives |
| Applies to | All modes. The filters apply to alternative explanations only. |
:::

## Collections and individual explanations

```{ce-flow}
:caption: One call returns one collection. Each instance has its own explanation, and each explanation holds its own rules.
output: Collection | `CalibratedExplanations` or `AlternativeExplanations`
output: Explanation | `collection[i]` for instance `i`
output: Rules | `list_rules()`
support: Present | `plot()`, `to_narrative()` || optional: Refine | conjunctions, filters
```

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

factual = explainer.explain_factual(X_test[91:94])
alternatives = explainer.explore_alternatives(X_test[91:94])
```
:::::

Work with the collection to treat all instances alike, and with a single explanation to study one case. Printing an explanation gives a readable table sorted by importance.

::::{div} ce-cell
```python
one = factual[0]
low, high = one.prediction_interval

print("instances: ", len(factual))
print("prediction:", round(float(one.predict), 3), "range:", round(float(low), 3), "to", round(float(high), 3))
print("rules:     ", len(one.list_rules()))
```
```text
instances:  3
prediction: 0.412 range: 0.286 to 0.5
rules:      30
```
::::

## Access rule information

`list_rules()` returns one dictionary per rule. The keys show which kind of explanation you have.

::::{div} ce-cell
```python
print("factual:    ", list(factual[0].list_rules()[0]))
print("alternative:", list(alternatives[0].list_rules()[0]))
```
```text
factual:     ['index', 'feature', 'condition', 'weight', 'uncertainty_interval', 'support']
alternative: ['index', 'feature', 'condition', 'alternative_prediction', 'uncertainty_interval']
```
::::

A factual rule has a `weight`, which is a difference. An alternative rule has an `alternative_prediction`, which is a prediction. Do not sort or compare the two together.

To select rules for one feature, use `get_rules_by_feature("worst area")`.

## Combine conditions: conjunctive rules

A single condition can miss effects that appear only when two features change together. `add_conjunctions()` evaluates combinations of the strongest conditions with the calibrated model and adds them as joint rules.

::::{div} ce-cell
```python
print("before:", len(one.list_rules()))
returned = one.add_conjunctions(n_top_features=3, max_rule_size=2)
print("after: ", len(one.list_rules()), "| same object:", returned is one)

one.remove_conjunctions()
print("reset: ", len(one.list_rules()))
```
```text
before: 30
after:  114 | same object: True
reset:  30
```
::::

The method changes the explanation **in place** and returns the same object. A conjunctive weight comes from its own evaluation. It is not the sum of the single weights.

## Filter and rank alternatives

Filters reduce a long list of alternatives to those that answer a question. They return a **copy** unless you pass `copy=False`.

::::{div} ce-cell
```python
case = alternatives[0]
print("probability of benign:", round(float(case.predict), 3))
print("all:", len(case.list_rules()))
for name in ("super", "semi", "counter", "ensured", "pareto"):
    print(f"{name}:", len(getattr(case, f"{name}_explanations")().list_rules()))
```
```text
probability of benign: 0.412
all: 43
super: 24
semi: 3
counter: 16
ensured: 20
pareto: 7
```
::::

| Filter | In classification, keeps alternatives that… |
|---|---|
| `super_explanations()` | move the prediction further in its current direction |
| `semi_explanations()` | weaken the prediction without changing the side of 0.5 |
| `counter_explanations()` | move the prediction to the other side of 0.5 |
| `ensured_explanations()` | have a range no wider than that of the original prediction |
| `pareto_explanations()` | offer the best trade-offs between output and range width |

The filters behave differently in interval regression, which has no 0.5 boundary. Their exact definitions remain under review by the CE authors. See {doc}`explanation structures <../../foundations/concepts/explanation_structures>` and the {doc}`ensured explanations playbook <../../practitioner/playbooks/ensured-explanations>`.

Plots and narratives rank rules with `rnk_metric` and limit them with `filter_top`. Ranking changes the presentation and not the explanation.

## Plots and narratives

| Output | Call | Requires |
|---|---|---|
| Plot of one explanation | `factual[0].plot()` or `alternatives[0].plot()` | The `viz` extra |
| Plain text | `factual.to_narrative(output_format="text")` | The `narrative` extra for YAML templates |
| Table of narratives | `factual.to_narrative(output_format="dataframe")` | pandas |

Actual plots, with guidance on reading them, are in {ref}`Read explanation plots <reading-explanation-plots>`.

## Mutation and copies

| Operation | Effect on the original |
|---|---|
| `add_conjunctions()`, `remove_conjunctions()`, `reset()` | Changes it |
| Alternative filters, `filter_rule_sizes()` | Unchanged, unless `copy=False` |
| `collection.copy()` | Shallow: both collections share the same explanation objects |
| `collection.copy(deep=True)` | Independent copy |

## Limitations

- **Known defect.** In CE 1.1.2, `filter_features()` raised a `TypeError` in every prediction mode when these pages were checked. To leave out features, pass `features_to_ignore` to the explanation call, or select records from `list_rules()`.
- Refinement does not add evidence. It selects or combines what the calibrated model already returned.
- A filtered list can hide relevant alternatives. Report the filter together with the result.

**Related:** {doc}`interpret calibrated explanations <../../foundations/how-to/interpret_explanations>` · {doc}`visualization interfaces <../../api/visualization>`
