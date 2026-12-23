# Calibrated Explanations [(CE)]{.ce-accent}

<div class="ce-topbar"><span class="ce-topbar-label">Documentation</span><form class="ce-search" action="search.html" method="get" role="search"><label class="ce-sr" for="ce-q">Search the documentation</label><input id="ce-q" name="q" type="search" placeholder="Search documentation" autocomplete="off"></form></div>

:::::{container} ce-hero

::::{container} ce-hero-copy

**Calibrated Explanations (CE)** is an open-source Python library for probability calibration, predictive uncertainty quantification, and local explanations of individual predictions. Its wrapper can fit a scikit-learn-compatible model or accept an already fitted one. CE calibrates the model’s outputs on separate, held-out labelled data and uses the calibrated outputs to explain individual predictions. The library is released under the BSD 3-Clause licence.

New to CE? {doc}`Get Started <get-started/overview>`.

::::

:::::

<span id="learn-calibrated-explanations"></span>

## Explore the documentation

<nav class="ce-sections" aria-label="Documentation sections"><a class="ce-section-card ce-s1" href="sections/understand-ce.html#ce-what-why"><span class="ce-tile" aria-hidden="true"></span><span class="ce-section-title">Understand CE: What and why</span><span class="ce-section-desc"><em>For readers exploring whether CE fits their problem.</em></span></a><a class="ce-section-card ce-s2" href="sections/understand-ce.html#how-ce-works"><span class="ce-tile" aria-hidden="true"></span><span class="ce-section-title">How CE Works</span><span class="ce-section-desc"><em>For readers studying the methods behind CE.</em></span></a><a class="ce-section-card ce-s3" href="sections/in-practice.html"><span class="ce-tile" aria-hidden="true"></span><span class="ce-section-title">CE in Practice</span><span class="ce-section-desc"><em>For readers using CE in Python.</em></span></a><a class="ce-section-card ce-s4" href="sections/software-integration.html"><span class="ce-tile" aria-hidden="true"></span><span class="ce-section-title">Software Architecture &amp; Integration</span><span class="ce-section-desc"><em>For developers integrating or extending CE.</em></span></a></nav>

## Project & Resources

Find publications, replication materials, and citation guidance in {doc}`Research and Reproducibility <researcher/index>`.

<div class="ce-foot"><a class="ce-foot-item" href="sections/project-evolution.html"><span class="ce-foot-icon" style="--ce-i:var(--ce-i-flag)" aria-hidden="true"></span><span><span class="ce-foot-title">Project</span><span class="ce-foot-sub">Research, citation, roadmap, governance, license and support.</span></span></a><a class="ce-foot-item" href="contributor/index.html"><span class="ce-foot-icon" style="--ce-i:var(--ce-i-code)" aria-hidden="true"></span><span><span class="ce-foot-title">Contribute</span><span class="ce-foot-sub">Contribute in 4 steps: set up, change, check, open a pull request.</span></span></a><a class="ce-foot-item" href="glossary/index.html"><span class="ce-foot-icon" style="--ce-i:var(--ce-i-book)" aria-hidden="true"></span><span><span class="ce-foot-title">Glossary</span><span class="ce-foot-sub">Scientific and software terms, A&#8288;–&#8288;Z.</span></span></a><a class="ce-foot-item" href="https://github.com/Moffran/calibrated_explanations"><svg class="ce-foot-gh" viewBox="0 0 16 16" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><path fill="currentColor" fill-rule="evenodd" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg><span><span class="ce-foot-title">GitHub Repository</span><span class="ce-foot-sub">Source code, issues and contributions.</span></span></a></div>

```{toctree}
:hidden:
:maxdepth: 2

Home <self>
```

```{toctree}
:hidden:
:maxdepth: 2

Get Started <get-started/overview>
```

```{toctree}
:hidden:
:maxdepth: 2

Understand CE <sections/understand-ce>
CE in Practice <sections/in-practice>
Software Architecture & Integration <sections/software-integration>
Project & Resources <sections/project-evolution>
```

## Commercial Services

<div class="ce-commercial"><a class="ce-foot-item" href="https://grejna.ai/#kontakt"><span class="ce-foot-icon" style="--ce-i:var(--ce-i-mail)" aria-hidden="true"></span><span><span class="ce-foot-title">Contact Grejna AB</span><span class="ce-foot-sub">For customized CE solutions and commercial support, separate from the open-source library and its license.</span></span></a></div>

:::{container} ce-meta

```{only} ce_beta
CE Beta Documentation
```


:::

```{raw} html
<script>
  // Open the beginner pages on the homepage while keeping Furo's toggle usable.
  const getStartedToggle = document.querySelector(
    '.sidebar-tree a[href="get-started/overview.html"] + input.toctree-checkbox'
  );
  if (getStartedToggle) getStartedToggle.checked = true;
</script>
```
