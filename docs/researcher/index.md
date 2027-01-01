(project-and-contribute)=
# Project & Contribute

<span id="research-and-reproducibility-hub"></span><span id="researcher-hub"></span><span id="project"></span><span id="ce-project-vision-evolution"></span><span id="reference"></span><span id="contribute-and-extend-ce"></span><span id="participate-in-the-ce-project"></span>

:::{div} ce-lead
CE is both a line of research and an open-source library. Follow how the two developed, find the published evidence, see what is open, and take part.
:::

(ce-project-evolution)=
## CE Project Evolution

::::{grid} 1 1 2 2
:gutter: 3
:class-container: ce-grid

:::{grid-item-card} Scientific Evolution
:link: scientific-evolution
:link-type: doc
:class-card: ce-card ce-ic-sigma ce-t-blue

From the question of whether calibration improves explanations to methods for every prediction mode.
:::

:::{grid-item-card} Software Evolution
:link: software-evolution
:link-type: doc
:class-card: ce-card ce-ic-code ce-t-amber

From the first release in 2023 to a stable public API, with the changes that shaped the library.
:::

::::

(research-and-reproducibility)=
## Research & Reproducibility

::::{grid} 1 1 2 3
:gutter: 3
:class-container: ce-grid

:::{grid-item-card} Theory & Literature
:link: advanced/theory_and_literature
:link-type: doc
:class-card: ce-card ce-ic-book

The publications behind each method, with their scope and context.
:::

:::{grid-item-card} Replication Workflow
:link: replication/index
:link-type: doc
:class-card: ce-card ce-ic-flask ce-t-teal

Code, environments and data for reproducing published studies.
:::

:::{grid-item-card} Citing Calibrated Explanations
:link: ../citing
:link-type: doc
:class-card: ce-card ce-ic-scale ce-t-blue

References and BibTeX entries for the papers and the software.
:::

::::

(current-state-and-future-directions)=
## Current State & Future Directions

::::{grid} 1 1 2 3
:gutter: 3
:class-container: ce-grid

:::{grid-item-card} Current State
:link: current-state
:link-type: doc
:class-card: ce-card ce-ic-bars ce-t-teal

What is released, what is experimental and what is not yet settled.
:::

:::{grid-item-card} Research Directions
:link: future_work
:link-type: doc
:class-card: ce-card ce-ic-brain

Open scientific questions, which are not release commitments.
:::

:::{grid-item-card} Roadmap
:link: ../ROADMAP
:link-type: doc
:class-card: ce-card ce-ic-flag ce-t-pink

Where planned engineering work is tracked.
:::

::::

(contribute-to-ce)=
## Contribute to CE

::::{grid} 1 1 2 2
:gutter: 3
:class-container: ce-grid

:::{grid-item-card} Contributing Guidelines
:link: ../contributor/index
:link-type: doc
:class-card: ce-card ce-ic-code ce-t-amber

Set up a development environment, make a change, run the checks and open a pull request.
:::

:::{grid-item-card} Extending CE
:link: ../contributor/extending/index
:link-type: doc
:class-card: ce-card ce-ic-cube

Add calibrators, explanation strategies or plots through the plugin contracts.
:::

:::{grid-item-card} Governance & Support
:link: ../foundations/governance/index
:link-type: doc
:class-card: ce-card ce-ic-info ce-t-slate

How decisions are made, which policies apply and where to get help.
:::

:::{grid-item-card} Community & Research Contributions
:link: ../contributor/community
:link-type: doc
:class-card: ce-card ce-ic-leaf ce-t-teal

Report findings, discuss ideas, share examples and contribute research.
:::

::::

For the methods themselves, see {doc}`Understanding CE <../foundations/index>`. Statistical statements are collected in {doc}`Calibrated interval semantics <../foundations/concepts/calibrated_interval_semantics>`.

:::{div} ce-tier
Entry-point tier: Tier 1.
:::

```{toctree}
:hidden:
:maxdepth: 2

Scientific Evolution <scientific-evolution>
Software Evolution <software-evolution>
Theory & Literature <advanced/theory_and_literature>
Replication Workflow <replication/index>
Advanced Research Topics <advanced/index>
Current State <current-state>
Research Directions <future_work>
Roadmap <../ROADMAP>
Contributing Guidelines <../contributor/index>
Extending CE <../contributor/extending/index>
Governance & Support <../foundations/governance/index>
Community & Research Contributions <../contributor/community>
```
