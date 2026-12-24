# Calibrated Explanations [(CE)]{.ce-accent}

<div class="ce-topbar"><span class="ce-topbar-label">Documentation</span><form class="ce-search" action="search.html" method="get" role="search"><label class="ce-sr" for="ce-q">Search the documentation</label><input id="ce-q" name="q" type="search" placeholder="Search documentation" autocomplete="off"></form></div>

Calibrated Explanations (CE) is an open-source Python library for calibrating predictions from supervised machine-learning models, quantifying predictive uncertainty, and explaining individual predictions.

New to CE? {doc}`QuickStart <get-started/overview>`.

<span id="explore-the-documentation"></span>

## Learn Calibrated Explanations

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} Understand CE: What & Why
:link: ce-what-why
:link-type: ref

What problems does CE address, and when is it useful?

*→ For readers exploring CE.*
:::

:::{grid-item-card} How CE Works
:link: sections/how-ce-works
:link-type: doc

How does CE calibrate predictions and build explanations?

*→ For readers studying the methods.*
:::

:::{grid-item-card} CE in Practice
:link: sections/in-practice
:link-type: doc

How can I use CE in my workflow?

*→ For Python practitioners.*
:::

:::{grid-item-card} CE Software Architecture & Integration
:link: sections/software-integration
:link-type: doc

How can I integrate or extend CE?

*→ For developers and contributors.*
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
