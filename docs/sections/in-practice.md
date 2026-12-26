# CE in Practice

<span id="use-calibrated-explanations-in-practice"></span>

<span id="use-ce-ce-in-practice"></span>

<span id="ce-in-practice-explore-apply"></span>

Use CE in Python, interpret its outputs, and adapt the workflow to your own data. If you have yet to run an example, start with {doc}`First explanation in Python <../get-started/first-explanation-python>`.

## Continue after your first example

| What you want to do | Where to go |
|---|---|
| Follow a sequence of examples, then use your own data | {doc}`Practitioner Hub <../practitioner/index>` |
| Read a calibrated prediction, a factual rule, or an alternative | {doc}`Interpret Results <../foundations/how-to/interpret_explanations>` |
| Adapt the workflow to your model and data | {doc}`Apply CE to Your Own Data <../get-started/apply-to-your-data>` |

<span id="expert-hub-inspect-ce-in-the-browser"></span>
<span id="decision-lab-decide-under-uncertainty"></span>
<span id="practitioner-hub-run-and-apply-ce"></span>
<span id="explore-in-the-browser"></span>

<span id="run-ce-in-python"></span><span id="apply-and-evaluate"></span>

## Python tutorials and task pages

- {doc}`Python tutorials <../tutorials/index>`: executable tutorials for
  classification, numerical regression, probabilistic regression, and guarded explanations.
- {doc}`Tasks and capabilities <../tasks/index>`: one page per task, with
  the API calls and a capability map.
- [Example notebooks](https://github.com/Moffran/calibrated_explanations/tree/main/notebooks)
  on GitHub: binary and multiclass classification, regression, probabilistic
  regression and advanced topics.

## How-to guides by goal

{doc}`How-to guides <../foundations/how-to/index>` give prerequisites, steps
and expected output for one task each, grouped by what you want to achieve:

| Goal | Guides |
|---|---|
| **Explain and visualize** | interpretation, plots, narratives, export |
| **Calibrate and evaluate** | Mondrian (conditional) calibration, normalization, evaluation on held-out data |
| **Make decisions** | reject policies, ensured explanations, decision policies |
| **Deploy and operate** | pipelines, safe defaults, runtime configuration, performance, parallel execution, telemetry, plugins |
| **Consult compliance playbooks** | EU AI Act, EU data and liability regulation |

For the assumptions behind a prediction interval or probability bound, see {doc}`Guarantees and limits by mode <../foundations/concepts/calibrated_interval_semantics>`.

**Ready to integrate CE into software?** See {doc}`Software Architecture & Integration <software-integration>`.

```{toctree}
:hidden:
:maxdepth: 2

Practitioner Hub <../practitioner/index>
Task Tutorials <../tutorials/index>
Interpret Results <../foundations/how-to/interpret_explanations>
Apply CE to Your Own Data <../get-started/apply-to-your-data>
Tasks and Capabilities <../tasks/index>
How-to Guides <../foundations/how-to/index>
```
