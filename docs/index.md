# Calibrated Explanations [(CE)]{.ce-accent}

<div class="ce-topbar"><span class="ce-topbar-label">Documentation</span><form class="ce-search" action="search.html" method="get" role="search"><label class="ce-sr" for="ce-q">Search the documentation</label><input id="ce-q" name="q" type="search" placeholder="Search documentation" autocomplete="off"></form></div>

Calibrated Explanations is an open-source Python library for explaining predictions from machine-learning models.

## QuickStart

```{raw} html
<figure class="ce-figure">
  <a href="_static/figures/ce-adds-to-workflow.svg" title="Open the full-size workflow figure">
    <picture>
      <source media="(max-width: 767px)" srcset="_static/figures/ce-adds-to-workflow-narrow.svg" width="360" height="860">
      <img src="_static/figures/ce-adds-to-workflow.svg" width="920" height="470" alt="Standard supervised learning fits a model and predicts an outcome. CE adds calibration on held-out labelled data and returns a prediction with uncertainty, a factual explanation, and alternative explanations.">
    </picture>
  </a>
  <figcaption>CE uses held-out labelled data to calibrate a fitted model’s outputs and generate uncertainty-aware factual and alternative explanations.</figcaption>
</figure>
```

**Supported tasks and prediction modes**

- **Classification.** Binary and multiclass modes provide calibrated class probabilities with bounds.
- **Regression.** Interval regression gives a prediction interval in the target’s units. Probabilistic regression estimates the probability of a defined event, such as the target exceeding a threshold, and provides bounds on that probability.

**Key capabilities**

- Fit a scikit-learn-compatible model with the CE wrapper or supply a fitted model. CE uses separate held-out labelled data for calibration.
- Use factual explanations to see how observed feature conditions contribute to an individual prediction. Use alternative explanations to explore how the model’s output and uncertainty change under other conditions.
- Quantify predictive uncertainty. The {doc}`guarantees and assumptions <foundations/concepts/calibrated_interval_semantics>` depend on the prediction mode.

**Get started**

- 🌐 {doc}`Try CE in your browser <get-started/index>`. Explore examples in {ref}`Expert Hub <qs-expert-lab>` or try the {ref}`Decision Lab <try-decision-lab>` teaching games.
- 🐍 {doc}`Install CE <get-started/first-explanation-python>`. Install CE 1.1.3, then follow the tutorial to generate your first prediction and explanations.

```bash
pip install calibrated-explanations==1.1.3
```

<span id="explore-the-documentation"></span>

## Learn Calibrated Explanations

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} Understand CE: What & Why
:link: ce-what-why
:link-type: ref

What problems does CE address, and when is it useful?

*For readers exploring CE for the first time.*
:::

:::{grid-item-card} How CE Works
:link: sections/how-ce-works
:link-type: doc

How does CE calibrate predictions and build explanations?

*For researchers.*
:::

:::{grid-item-card} CE in Practice
:link: sections/in-practice
:link-type: doc

How can I use CE in my workflow?

*For practitioners.*
:::

:::{grid-item-card} CE Software Architecture & Integration
:link: sections/software-integration
:link-type: doc

How can I integrate or extend CE?

*For developers and contributors.*
:::

::::

## Project & Resources

{doc}`Research and roadmap <sections/project-evolution>` · {doc}`Glossary <glossary/index>` · {doc}`Contribute <contributor/index>` · [GitHub repository](https://github.com/Moffran/calibrated_explanations) · [BSD 3-Clause License](https://github.com/Moffran/calibrated_explanations/blob/main/LICENSE)

## Commercial Services

For customized CE solutions and commercial support, [contact Grejna AB](https://grejna.ai/#kontakt).

```{toctree}
:hidden:
:maxdepth: 2

QuickStart <get-started/overview>
Understand CE: What & Why <sections/understand-ce>
How CE Works <sections/how-ce-works>
CE in Practice <sections/in-practice>
CE Software Architecture & Integration <sections/software-integration>
Project & Resources <sections/project-evolution>
Commercial Services <https://grejna.ai/#kontakt>
```

```{raw} html
<script>
  const quickstartToggle = document.querySelector(
    '.sidebar-tree a[href="get-started/overview.html"] + input.toctree-checkbox'
  );
  if (quickstartToggle) quickstartToggle.checked = true;
</script>
```
