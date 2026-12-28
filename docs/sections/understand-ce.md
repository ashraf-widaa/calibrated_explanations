# Understand CE: What & Why

<span id="understand-calibrated-explanations"></span>

<span id="understand-ce"></span>

(ce-what-why)=
## Calibrated Explanations: What & Why

A supervised model can make accurate predictions while its probabilities are
poorly calibrated. Local explanations can describe individual model responses,
but their interpretation depends on the output being explained. CE calibrates the model's outputs on held-out labelled data and constructs
factual and alternative explanations of the calibrated output. Other local explanation
methods can also use calibrated prediction functions; the distinction is
explained in the comparison below.

Read these pages to understand the motivation, contribution and scope of CE:

1. {doc}`Why CE <../get-started/why-ce>`: the gaps in a conventional workflow,
   calibration versus accuracy, and a worked example.
2. {doc}`Predictive tasks, CE modes and capabilities <../get-started/ce-tasks-and-modes>`:
   the questions CE can answer and the distinction between modes and operations.
3. {doc}`Comparison with other methods <../compare>`: how CE relates to
   calibration, conformal prediction, local attribution and counterfactual methods.

## Context and foundations

If you are new to supervised learning, read {doc}`machine-learning essentials
<../get-started/ml-foundations>` first. The {doc}`Scientific & Theoretical
Glossary <../glossary/science>` defines unfamiliar terms.

<span id="how-ce-works"></span><span id="how-calibrated-explanations-works"></span>

Continue to {ref}`How CE Works <how-ce-works>` for methods and explanation
construction. Guarantees and non-guarantees are mode-specific; consult
{doc}`Calibrated interval semantics <../foundations/concepts/calibrated_interval_semantics>`.

To try the library rather than study the methods, start with
{doc}`Quick Start <../get-started/index>`. For transparency and oversight
context, see the {doc}`EU AI Act playbook <../practitioner/playbooks/eu-ai-act-compliance>`;
it is not evidence of compliance, and its wording remains under review.

```{toctree}
:hidden:
:maxdepth: 2

Why Calibrated Explanations <../get-started/why-ce>
Tasks, Modes and Capabilities <../get-started/ce-tasks-and-modes>
Comparison with Other Methods <../compare>
Coming from SHAP or LIME <../get-started/coming-from-shap-lime>
```
