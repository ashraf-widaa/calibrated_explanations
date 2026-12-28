# Calibrated Explanations [(CE)]{.ce-accent}

<div class="ce-topbar"><span class="ce-topbar-label">Documentation</span><form class="ce-search" action="search.html" method="get" role="search"><label class="ce-sr" for="ce-q">Search the documentation</label><input id="ce-q" name="q" type="search" placeholder="Search documentation" autocomplete="off"></form></div>

Calibrated Explanations (CE) is an open-source Python library that brings calibration, predictive uncertainty quantification and local explanations into a unified software framework. It works with compatible supervised machine-learning models and provides interfaces for prediction, explanation, visualization and integration into applications.

::::{container} ce-hero-actions
:::{button-ref} get-started/try-in-browser
:ref-type: doc
:color: primary
Quick Start
:::
::::

**Quick Start:** learn the CE workflow and read your first explanation. No installation needed. The full path, from the definition to your own data, is in {doc}`Get started <get-started/index>`.

<span id="explore-the-documentation"></span>

## Learn Calibrated Explanations

<nav class="ce-sections" aria-label="Documentation sections">
  <a class="ce-section-card ce-s1" href="sections/understand-ce.html#ce-what-why">
    <span class="ce-tile" aria-hidden="true"></span>
    <span class="ce-section-title">CE: What &amp; Why</span>
    <span class="ce-section-desc">What problem does CE address, and when is it useful?</span>
    <span class="ce-section-explore" aria-hidden="true">Explore section</span>
  </a>
  <a class="ce-section-card ce-s2" href="sections/how-ce-works.html">
    <span class="ce-tile" aria-hidden="true"></span>
    <span class="ce-section-title">How CE Works</span>
    <span class="ce-section-desc">How does the workflow produce calibrated outputs and explanations, and what assumptions matter?</span>
    <span class="ce-section-explore" aria-hidden="true">Explore section</span>
  </a>
  <a class="ce-section-card ce-s4" href="sections/software-integration.html">
    <span class="ce-tile" aria-hidden="true"></span>
    <span class="ce-section-title">CE Software Architecture &amp; Integration</span>
    <span class="ce-section-desc">What does the CE package provide, and how can I integrate or extend it?</span>
    <span class="ce-section-explore" aria-hidden="true">Explore section</span>
  </a>
  <a class="ce-section-card ce-s3" href="sections/in-practice.html">
    <span class="ce-tile" aria-hidden="true"></span>
    <span class="ce-section-title">CE in Practice</span>
    <span class="ce-section-desc">Who can use CE, for what purpose, and how can I try it or apply it to my data?</span>
    <span class="ce-section-explore" aria-hidden="true">Explore section</span>
  </a>
</nav>

Guarantees are mode-specific. See {doc}`Calibrated interval semantics <foundations/concepts/calibrated_interval_semantics>`.

Direct links: {doc}`Practitioner Hub <practitioner/index>` · {doc}`Research <researcher/index>` · {doc}`Contribute <contributor/index>` · {doc}`ML and statistical foundations <foundations/index>`.

Core references: {doc}`Tasks and capabilities <tasks/index>` · {doc}`API Reference <api/index>`.

## Project & Resources

The project, how to contribute, the terms and the source code.

<nav class="ce-foot" aria-label="Project and resources">
  <a class="ce-foot-item" href="sections/project-evolution.html">
    <span class="ce-foot-icon" style="--ce-i: var(--ce-i-flag)" aria-hidden="true"></span>
    <span><span class="ce-foot-title">Project</span><span class="ce-foot-sub">Research, development journey, roadmap, open questions, governance, license and support.</span></span>
  </a>
  <a class="ce-foot-item" href="contributor/index.html">
    <span class="ce-foot-icon" style="--ce-i: var(--ce-i-code)" aria-hidden="true"></span>
    <span><span class="ce-foot-title">Contribute</span><span class="ce-foot-sub">Contribute in 4 steps: set up, change, check, open a pull request.</span></span>
  </a>
  <a class="ce-foot-item" href="glossary/index.html">
    <span class="ce-foot-icon" style="--ce-i: var(--ce-i-book)" aria-hidden="true"></span>
    <span><span class="ce-foot-title">Glossary</span><span class="ce-foot-sub">Scientific and software terms, A–Z.</span></span>
  </a>
  <a class="ce-foot-item" href="https://github.com/Moffran/calibrated_explanations">
    <span class="ce-foot-icon" style="--ce-i: var(--ce-i-cube)" aria-hidden="true"></span>
    <span><span class="ce-foot-title">GitHub Repository</span><span class="ce-foot-sub">Source code, issues and contributions.</span></span>
  </a>
</nav>

{doc}`Plugins <plugins>` · {doc}`Replication workflow <researcher/replication/index>` · {doc}`Upgrade guides <upgrade/index>` · {doc}`Migration guides <migration/index>` · [BSD 3-Clause License](https://github.com/Moffran/calibrated_explanations/blob/main/LICENSE)

## Commercial Services

<div class="ce-commercial">
  <a class="ce-foot-item" href="https://grejna.ai/#kontakt">
    <span class="ce-foot-icon" style="--ce-i: var(--ce-i-mail)" aria-hidden="true"></span>
    <span><span class="ce-foot-title">Contact Grejna AB</span><span class="ce-foot-sub">For customized CE solutions and commercial support, separate from the open-source library and its license.</span></span>
  </a>
</div>

```{toctree}
:hidden:
:maxdepth: 1
:caption: Start here

Get started <get-started/index>
Practitioner Hub <practitioner/index>
Research and Reproducibility <researcher/index>
Contributor hub <contributor/index>
```

```{toctree}
:hidden:
:maxdepth: 1
:caption: Learn Calibrated Explanations

CE: What & Why <sections/understand-ce>
How CE Works <sections/how-ce-works>
CE Software Architecture & Integration <sections/software-integration>
CE in Practice <sections/in-practice>
```

```{toctree}
:hidden:
:maxdepth: 1
:caption: Core references

Shared Foundations <foundations/index>
tasks/index
api/index
```

```{toctree}
:hidden:
:maxdepth: 1
:caption: Companion projects

plugins
```

```{toctree}
:hidden:
:maxdepth: 1
:caption: Migration and project docs

sections/project-evolution
migration/index
upgrade/index
appendices/rtd_tier_map
```

:::{container} ce-meta
```{only} ce_beta
CE Beta Documentation
```
:::

Entry-point tier: Tier 1.
