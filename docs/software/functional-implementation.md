# Functional Implementation

Explore the implementation through the six lifecycle stages. These routes lead to the existing CE documentation and API reference; not all optional operations are applicable in every mode.

## Model and Data Preparation

Choose a compatible estimator; separate training, labelled calibration and evaluation data.

- {doc}`Model and Data Preparation <../get-started/apply-overview>`
- {doc}`Fit or wrap and calibrate using your own data <../get-started/apply-to-your-data>`

## Calibration

Calibrate the fitted model with separate labelled data; see the task-specific mechanism.

- {doc}`Calibration <../foundations/concepts/calibration_methods>`
- {doc}`Conditional calibration <../foundations/how-to/conditional_calibration>` · {doc}`Out-of-bag calibration <../foundations/how-to/out_of_bag_calibration>`

## Prediction

Request the appropriate calibrated prediction and uncertainty output for your mode.

- {doc}`Prediction <../tasks/index>`
- {doc}`Task API comparison <../practitioner/task_api_comparison>` · {doc}`Prediction and explanation contracts <../api/index>`

## Explanation

Request factual or alternative explanations independently of prediction after calibration.

- {doc}`Explanation <../foundations/concepts/alternatives>`
- {doc}`Explanation structures <../foundations/concepts/explanation_structures>` · {doc}`Guarded explanations <../foundations/concepts/guarded_explanations>`

## Result Inspection and Refinement

Inspect results and use eligible optional filtering, guarding or conjunctions.

- {doc}`Result Inspection and Refinement <../foundations/how-to/interpret_explanations>`
- {doc}`Ensured explanations <../practitioner/playbooks/ensured-explanations>` · {doc}`Visualization interfaces <../api/visualization>`

## Output Handling and Integration Interfaces

Access, visualize or serialize supported results for downstream applications.

- {doc}`Output Handling and Integration Interfaces <../integrate/consume-output>`
- {doc}`Serialization <../api/serialization>` · {doc}`Explanation Schema v1 <../schema_v1>` · {doc}`Export explanations <../foundations/how-to/export_explanations>`

See {doc}`API Reference <../api/index>` for signatures and output contracts, and {doc}`CE in Practice <../practitioner/index>` for complete examples.

Entry-point tier: Tier 1.

```{toctree}
:hidden:
:maxdepth: 1

Tasks and capabilities <../tasks/index>
Explanation structures <../foundations/concepts/explanation_structures>
```
