# Shared Foundations

<span id="ml-and-statistical-foundations"></span>

<span id="essential-foundations"></span>

Use these guides to understand how CE works and what its outputs mean.

## Orientation and beginner foundations

CE uses features to describe a case and a trained model to produce its
prediction. Training, calibration and evaluation data have different roles;
{doc}`machine-learning essentials <../get-started/ml-foundations>` introduces
them. The {doc}`glossary <../glossary/index>` supplies short definitions.

## Practical understanding and interpretation

Use the {doc}`interpretation guide <how-to/interpret_explanations>` to read a calibrated prediction, a factual rule, or an alternative in a plot or Python result.

## Scientific and statistical foundations

The statistical meaning of an output depends on its calibration construction.
{doc}`concepts/calibration_methods` develops Venn–Abers predictors and
conformal predictive systems. Prediction bounds, target intervals and
explanation-weight ranges must be distinguished; their assumptions and open
qualifications are collected in {doc}`concepts/calibrated_interval_semantics`.

## Software architecture and reference

Read the {doc}`architecture guide <concepts/architecture>` to see how CE’s components fit together. Use the {doc}`API Reference <../api/index>` for calls, parameters, and output formats.

## Project governance (for maintainers)

Release, testing and documentation policies are kept separate from the
scientific explanations: see {doc}`governance/index`, also listed under
*Project* in the sidebar.

```{toctree}
:hidden:
:maxdepth: 1

Machine-Learning Essentials <../get-started/ml-foundations>
More Concepts <concepts/index>
What & Why <../sections/understand-ce>
How CE Works <../sections/how-ce-works>
Architecture <concepts/architecture>
How-to guides <how-to/index>
```
