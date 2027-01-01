# CE: What & Why

Explore why prediction reliability, uncertainty and explainability matter together.

## Motivation and research gaps

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} Prediction reliability
:link: ../get-started/why-ce
:link-type: doc

Accuracy alone does not establish reliable predicted probabilities.
:::

:::{grid-item-card} Predictive uncertainty
:link: concepts/calibrated_interval_semantics
:link-type: doc

Understand what each kind of bound or interval represents.
:::

:::{grid-item-card} Explainability
:link: concepts/alternatives
:link-type: doc

Understand local factual and alternative explanations.
:::

::::
## Scientific contributions

Read {doc}`Why Calibrated Explanations <../get-started/why-ce>` for the motivation, workflow and concrete example. Explore {doc}`Theory and literature <../researcher/advanced/theory_and_literature>` for publications.

## Scope and applicability

CE extends compatible supervised classification and regression models with calibrated predictions and local explanations. Explore {doc}`Tasks, modes and capabilities <../get-started/ce-tasks-and-modes>` and {doc}`machine-learning essentials <../get-started/ml-foundations>`.

## Relationship to other methods

See {doc}`Comparison with other methods <../compare>` for calibration, conformal prediction and explanation approaches. Continue to {doc}`How CE Works <how-ce-works>` for the methodology and {doc}`mode-specific semantics <concepts/calibrated_interval_semantics>` for assumptions and limits.

Entry-point tier: Tier 1.

```{toctree}
:hidden:
:maxdepth: 1

Why CE <../get-started/why-ce>
Tasks, modes and capabilities <../get-started/ce-tasks-and-modes>
Comparison with other methods <../compare>
```
