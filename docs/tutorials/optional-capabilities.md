# Explore Optional Capabilities

:::{div} ce-lead
Optional capabilities change one step of the core workflow. Learn that workflow first, then add a capability when you have a need that it addresses.
:::

| You want to | Capability | Modes |
|---|---|---|
| Calibrate separately for known groups | {ref}`Conditional calibration <opt-conditional-calibration>` | All |
| Give harder cases wider intervals | {ref}`Difficulty estimation <opt-difficulty-estimation>` | Regression |
| Avoid explanations based on unusual feature values | {ref}`Guarded explanations <opt-guarded-explanations>` | All |
| See the joint effect of several conditions | {ref}`Conjunctive rules <opt-conjunctive-rules>` | All |
| Focus on alternatives that change the prediction | {ref}`Alternative filters <opt-alternative-filters>` | All |
| Send unclear cases to review | {ref}`Rejection <opt-rejection>` | Classification, probabilistic regression |

The outputs below were produced with CE 1.1.3. Open the setup to run the cells yourself.

:::::{dropdown} Setup for the cells on this page
```python
from sklearn.datasets import load_breast_cancer, load_diabetes
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.model_selection import train_test_split

from calibrated_explanations import WrapCalibratedExplainer

data = load_breast_cancer()
X_rest, X_test, y_rest, y_test = train_test_split(
    data.data, data.target, test_size=100, stratify=data.target, random_state=42
)
X_proper, X_cal, y_proper, y_cal = train_test_split(
    X_rest, y_rest, test_size=150, stratify=y_rest, random_state=42
)
classifier = WrapCalibratedExplainer(RandomForestClassifier(random_state=42))
classifier.fit(X_proper, y_proper)
classifier.calibrate(X_cal, y_cal, feature_names=data.feature_names)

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

case = X_test[91:92]
```
:::::

(opt-conditional-calibration)=
## Conditional calibration

**Question.** Does one calibration suit all groups?

Pass a category for every calibration case, and later for every new instance. This example divides the diabetes data by the `sex` feature, which has two values.

::::{div} ce-cell
```python
by_group = WrapCalibratedExplainer(regressor.learner)
group = progression.feature_names.index("sex")
by_group.calibrate(R_cal, t_cal, bins=(R_cal[:, group] > 0).astype(int))

groups = (R_test[:4, group] > 0).astype(int)
_, (low, high) = by_group.predict(R_test[:4], uq_interval=True, bins=groups)
print("group:", groups)
print("width:", (high - low).round(0))
```
```text
group: [0 0 1 0]
width: [214. 214. 189. 214.]
```
::::

**Interpretation.** Interval width now depends on the group, because each group has its own residuals. A wider interval means larger errors in that group's calibration data. It does not explain why they are larger.

**Limits.** Each group has fewer calibration cases. Count them before you rely on the result. Continue with the {doc}`Mondrian calibration playbook <../practitioner/playbooks/mondrian-calibration>`.

(opt-difficulty-estimation)=
## Difficulty estimation

**Question.** Are some cases harder to predict than others?

::::{div} ce-cell
```python
from crepes.extras import DifficultyEstimator

_, (low, high) = regressor.predict(R_test[:4], uq_interval=True)
print("same width:    ", (high - low).round(0))

regressor.set_difficulty_estimator(DifficultyEstimator().fit(X=R_proper, y=t_proper))
_, (low, high) = regressor.predict(R_test[:4], uq_interval=True)
print("adapted widths:", (high - low).round(0))
```
```text
same width:     [193. 193. 193. 193.]
adapted widths: [168. 255. 188. 187.]
```
::::

**Interpretation.** The estimator gives a wider interval to cases that it considers difficult. Here it uses how much the outcomes of the nearest training cases vary.

**Limits.** An estimator can be wrong about difficulty. Compare coverage with and without it on test data. Continue with the {doc}`normalization guide <../practitioner/advanced/normalization-guide>`.

(opt-guarded-explanations)=
## Guarded explanations

**Question.** Do the explanations rely on feature values that hardly occur?

::::{div} ce-cell
```python
from calibrated_explanations.explanations.guarded_options import GuardedOptions

guarded = classifier.explain_factual(case, guarded_options=GuardedOptions(confidence=0.5))
summary = guarded.get_guarded_audit()["summary"]
print("tested: ", summary["intervals_tested"])
print("removed:", summary["intervals_removed_guard"])
```
```text
tested:  202
removed: 131
```
::::

**Interpretation.** The audit shows how many candidate values were tested, and how many were removed because they look unlike the calibration data. This example uses a confidence of 0.5, which is much stricter than the default of 0.9, to make the effect visible.

**Limits.** The guard checks representative points and not every value in a range. Continue with the {doc}`guarded explanations tutorial <../get-started/quickstart_guarded>`.

(opt-conjunctive-rules)=
## Conjunctive rules

**Question.** What is the effect of two conditions together?

::::{div} ce-cell
```python
explanation = classifier.explain_factual(case)[0]
explanation.add_conjunctions(n_top_features=3, max_rule_size=2)

joint = [rule for rule in explanation.list_rules() if "&" in rule["condition"]]
strongest = max(joint, key=lambda rule: abs(rule["weight"]))
print(len(joint), "joint rules, strongest:")
print(" ".join(strongest["condition"].split()))
print(round(float(strongest["weight"]), 3))
```
```text
84 joint rules, strongest:
worst symmetry <= 0.36 & mean radius > 14.98
0.188
```
::::

**Interpretation.** The joint weight comes from replacing both features at once. It is not the sum of the two single weights.

**Limits.** The number of combinations grows quickly, and the method changes the explanation in place.

(opt-alternative-filters)=
## Alternative filters

**Question.** Which single changes would lead to another prediction?

::::{div} ce-cell
```python
alternatives = classifier.explore_alternatives(case)[0]
counter = alternatives.counter_explanations()

print("prediction:", round(float(alternatives.predict), 3))
print("alternatives:", len(alternatives.list_rules()), "| counter:", len(counter.list_rules()))
best = max(counter.list_rules(), key=lambda rule: rule["alternative_prediction"])
print(best["condition"], "->", round(float(best["alternative_prediction"]), 3))
```
```text
prediction: 0.412
alternatives: 43 | counter: 16
mean radius < 14.98 -> 0.714
```
::::

**Interpretation.** Each counter alternative moves the calibrated probability to the other side of 0.5. It shows how the model would respond, and not what someone should do.

**Limits.** The CE authors are reviewing the exact filter definitions. Continue with the {doc}`ensured explanations playbook <../practitioner/playbooks/ensured-explanations>`.

(opt-rejection)=
## Rejection

**Question.** Which cases should a person look at?

::::{div} ce-cell
```python
from calibrated_explanations.core.reject.policy import RejectPolicy

result = classifier.predict_proba(X_test, reject_policy=RejectPolicy.FLAG)
flagged = result.rejected.nonzero()[0]
print("flagged cases:", flagged)
print("probability of class 1:", result.prediction[flagged, 1].round(3))
```
```text
flagged cases: [91]
probability of class 1: [0.412]
```
::::

**Interpretation.** At the default confidence level, the evidence for the flagged case does not single out one class. Your application decides what happens next.

**Limits.** Rejection is not available for interval regression without a threshold, and the return type changes. Continue with the {doc}`reject policy guide <../practitioner/advanced/reject-policy>`.

**Next:** {doc}`Use Case Adoption Guides <../practitioner/adoption-guides>` connect these capabilities to practical objectives.

```{toctree}
:hidden:

Guarded Explanations Tutorial <../get-started/quickstart_guarded>
```
