# CE in Practice

<span id="use-calibrated-explanations-in-practice"></span>

<span id="use-ce-ce-in-practice"></span>

<span id="ce-in-practice-explore-apply"></span>

Use CE to inspect individual predictions, learn the Python workflow, or apply
it to your own model and data. Researchers can use these workflows to evaluate
CE outputs; practitioners can adapt them to a supervised prediction task.
Explanations describe the model's response, not the causal effect of actions
or proof of regulatory compliance.

<span id="expert-hub-inspect-ce-in-the-browser"></span>
<span id="decision-lab-decide-under-uncertainty"></span>
<span id="practitioner-hub-run-and-apply-ce"></span>
<span id="explore-in-the-browser"></span>
<span id="run-ce-in-python"></span><span id="apply-and-evaluate"></span>

<span id="continue-after-your-first-example"></span>
<span id="python-tutorials-and-task-pages"></span>
<span id="how-to-guides-by-goal"></span>

<span id="choose-your-route"></span>

## Learn and explore CE

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} Expert Hub
:link: qs-expert-lab
:link-type: ref

Inspect calibrated predictions and explanation rules through interactive browser examples.
:::

:::{grid-item-card} Practitioner Hub
:link: ../practitioner/index
:link-type: doc

Learn to implement CE in Python, interpret outputs and evaluate them on your own data.
:::

:::{grid-item-card} Decision Lab
:link: try-decision-lab
:link-type: ref

Explore simulated decisions under uncertainty. This companion teaching game uses CE Enterprise, not the open-source library; do not assume identical statistical guarantees (wording under author review).
:::

::::

{doc}`Try CE in your browser <../get-started/try-in-browser>` for all guided browser examples.

## What do you want to achieve?

| Practical objective | Start here |
|---|---|
| Assess prediction reliability | {doc}`Tasks and modes <../get-started/ce-tasks-and-modes>`, {doc}`conditional calibration <../foundations/how-to/conditional_calibration>` |
| Understand individual predictions | {doc}`Interpret Results <../foundations/how-to/interpret_explanations>` |
| Explore alternative scenarios | {doc}`Alternative explanations <../foundations/concepts/alternatives>`, {doc}`ensured filters <../practitioner/playbooks/ensured-explanations>`, {doc}`guarded explanations <../get-started/quickstart_guarded>` |
| Support decisions under uncertainty | {doc}`Reject policies <../practitioner/advanced/reject-policy>` and {doc}`decision policies <../practitioner/playbooks/decision-policies>` |
| Communicate results | {doc}`Visualization <../foundations/how-to/plot_with_plotspec>`, {doc}`narratives <../foundations/how-to/to_narrative>`, {doc}`export explanations <../foundations/how-to/export_explanations>` |
| Evaluate CE | {doc}`Evaluate CE <../practitioner/evaluate_ce>` |

Optional operations depend on mode and configuration. Use {doc}`Tasks and capabilities <../tasks/index>` for task-specific API examples and {doc}`Comparison with other methods <../compare>` when selecting a method. Use the {doc}`How-to guides <../foundations/how-to/index>` for individual tasks, and {doc}`Python tutorials <../tutorials/index>` for worked examples by prediction task.

## Applications and use cases

The repository provides illustrative executable examples, not evidence of validated deployments:

- [Healthcare diagnosis](https://github.com/Moffran/calibrated_explanations/blob/main/examples/use_cases/healthcare_diagnosis.py) and [fraud detection](https://github.com/Moffran/calibrated_explanations/blob/main/examples/use_cases/fraud_detection.py): binary classification.
- [Manufacturing quality](https://github.com/Moffran/calibrated_explanations/blob/main/examples/use_cases/manufacturing_quality.py): interval regression.
- [Financial risk assessment](https://github.com/Moffran/calibrated_explanations/blob/main/examples/use_cases/financial_risk_assessment.py): probabilistic regression.
- [Iris multiclass example](https://github.com/Moffran/calibrated_explanations/blob/main/examples/use_cases/iris_multiclass_all_classes.py): multiclass classification.

Explore additional [repository notebooks](https://github.com/Moffran/calibrated_explanations/tree/main/notebooks).

## Apply CE to your own problem

1. {doc}`Plan the practical workflow <../get-started/apply-overview>`: select your task, mode and objective.
2. {doc}`Apply CE to your own data <../get-started/apply-to-your-data>`: adapt the workflow to your model.
3. {doc}`Interpret results <../foundations/how-to/interpret_explanations>` and {doc}`evaluate CE <../practitioner/evaluate_ce>` on independent evaluation data.

For software integration see {doc}`Software Architecture & Integration <software-integration>`. Statistical guarantees and non-guarantees are mode-specific; consult {doc}`Calibrated interval semantics <../foundations/concepts/calibrated_interval_semantics>`.

Entry-point tier: Tier 1.

```{toctree}
:hidden:
:maxdepth: 1

Task Tutorials <../tutorials/index>
Interpret Results <../foundations/how-to/interpret_explanations>
Practical workflow <../get-started/apply-overview>
Apply CE to your own data <../get-started/apply-to-your-data>
Evaluate CE <../practitioner/evaluate_ce>
How-to guides <../foundations/how-to/index>
```
