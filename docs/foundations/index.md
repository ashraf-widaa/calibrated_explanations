(understanding-ce)=
# Understanding CE

<span id="shared-foundations"></span><span id="ml-and-statistical-foundations"></span><span id="essential-foundations"></span><span id="orientation-and-beginner-foundations"></span><span id="scientific-and-statistical-foundations"></span><span id="practical-understanding-and-interpretation"></span><span id="software-architecture-and-reference"></span><span id="project-governance-for-maintainers"></span>

:::{div} ce-lead
Learn why a prediction needs more than a score, how Calibrated Explanations (CE) responds to that need, and what its outputs do and do not guarantee.
:::

::::{grid} 1 1 2 2
:gutter: 3
:class-container: ce-grid

:::{grid-item-card} CE: What & Why
:link: what-and-why
:link-type: doc
:class-card: ce-card ce-ic-info ce-t-blue

The gaps CE addresses, what it contributes, where it applies, and how it relates to other methods.
:::

:::{grid-item-card} How CE Works
:link: how-ce-works
:link-type: doc
:class-card: ce-card ce-ic-brain

The theory, the calibration and explanation methods, and the assumptions and limits of each mode.
:::

::::

Start with *What & Why* if CE is new to you. Go straight to *How CE Works* if you want the methods. Both pages assume only basic familiarity with supervised learning; {doc}`Machine learning essentials <../get-started/ml-foundations>` covers that background.

## Suggested reading order

Each concept has one main page. Read them in this order, or open the one you need.

1. {doc}`Why Calibrated Explanations <../get-started/why-ce>`: why uncertainty matters, and how a machine-learning workflow changes when CE is added.
2. {doc}`Tasks, modes and capabilities <../get-started/ce-tasks-and-modes>`: classification, interval regression and probabilistic regression, and the question each answers.
3. {doc}`The CE workflow <concepts/ce_workflow>`: how a calibrated prediction becomes an explanation, with one worked construction.
4. {doc}`Calibration methods <concepts/calibration_methods>`: Venn–Abers predictors for classification and conformal predictive systems for regression.
5. {doc}`Guarantees and limits by mode <concepts/calibrated_interval_semantics>`: what each range means, and what it does not guarantee.
6. {doc}`Factual and alternative explanations <concepts/alternatives>`: the "why" and "what if" explanations.
7. {doc}`Comparison with other methods <../compare>`: what CE answers that attribution, counterfactual and conformal methods alone do not.

For short definitions, use the {doc}`glossary <../glossary/index>`. To see how the library realizes the methods, continue to the {doc}`CE Library Lifecycle <../software/index>`.

:::{div} ce-tier
Entry-point tier: Tier 1.
:::

```{toctree}
:hidden:
:maxdepth: 2

CE: What & Why <what-and-why>
How CE Works <how-ce-works>
```
