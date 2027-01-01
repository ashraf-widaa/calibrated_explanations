# Understanding CE — Scientific Foundations

<span id="ml-and-statistical-foundations"></span>

<span id="essential-foundations"></span>

Understand what Calibrated Explanations adds, why calibration and local explanations are combined, how the methodology works, and what its outputs mean. This is the canonical scientific home for the Understanding CE pillar. Start with the motivation and task distinctions below, then follow the workflow, calibration methods and mode-specific semantics.

## What & Why: motivation and scope

- {doc}`Why CE <../get-started/why-ce>` explains the problem and scientific motivation.
- {doc}`Tasks, modes and capabilities <../get-started/ce-tasks-and-modes>` distinguishes the prediction task, CE mode and available operations.
- {doc}`Comparison with other methods <../compare>` positions CE alongside calibration, conformal prediction and local explanation approaches.

## How CE Works: methodology and foundations

- {doc}`CE workflow <concepts/ce_workflow>` explains the path from model and data preparation through calibration, prediction and explanation.
- {doc}`Calibration methods <concepts/calibration_methods>` explains the task-dependent constructions.
- {doc}`Calibrated interval semantics <concepts/calibrated_interval_semantics>` is the canonical source for output meanings, assumptions, qualifications and non-guarantees.
- {doc}`Factual and alternative explanations <concepts/alternatives>` explains the two explanation forms.

## Orientation and beginner foundations

CE uses features to describe a case and a trained model to produce its
prediction. Training, calibration and evaluation data have different roles;
{doc}`machine-learning essentials <../get-started/ml-foundations>` introduces
them. The {doc}`glossary <../glossary/index>` supplies short definitions.

## Scientific and statistical foundations

The statistical meaning of an output depends on its calibration construction.
{doc}`concepts/calibration_methods` develops Venn–Abers predictors and
conformal predictive systems. Prediction bounds, target intervals and
explanation-weight ranges must be distinguished; their assumptions and open
qualifications are collected in {doc}`concepts/calibrated_interval_semantics`.

{doc}`More scientific concepts <concepts/index>` provides further theory.

## Practical understanding and interpretation

Use the {doc}`interpretation guide <how-to/interpret_explanations>` to read a calibrated prediction, a factual rule, or an alternative in a plot or Python result.

Browse the {doc}`practical how-to guides <how-to/index>` by objective.

## Software architecture and reference

Read the {doc}`architecture guide <../software/architecture/index>` to see how CE’s components fit together. Use the {doc}`API Reference <../api/index>` for calls, parameters, and output formats.

## Project governance (for maintainers)

Release, testing and documentation policies are kept separate from the
scientific explanations: see {doc}`governance/index`, also listed under
*Project* in the sidebar.
