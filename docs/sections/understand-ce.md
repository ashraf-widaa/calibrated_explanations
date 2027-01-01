# Understanding CE

<span id="understand-calibrated-explanations"></span>

<span id="understand-ce"></span>

(ce-what-why)=
What is CE, why is it needed, and how does it work? Explore its scientific foundations, methodology and guarantees.

## CE: What & Why

Why do accurate predictions alone not suffice for individual decisions? CE constructs factual and alternative explanations of calibrated model outputs and reports uncertainty information.

| Scientific question | Explore |
|---|---|
| Motivation and problem formulation | {doc}`Why CE <../get-started/why-ce>`: reliability, uncertainty and individual predictions. |
| Research gaps and contributions | {doc}`Why CE <../get-started/why-ce>` introduces the combined workflow; {doc}`theory and literature <../researcher/advanced/theory_and_literature>` connects it to published research. |
| Scope and applicability | {doc}`Tasks, modes and capabilities <../get-started/ce-tasks-and-modes>` differentiates the questions CE answers. |
| Comparison with related methods | {doc}`Comparison with other methods <../compare>` explains the relationship with calibration, conformal prediction and local explanation approaches. Other explanation methods can also use calibrated model outputs. |

## How CE Works

If you are new to supervised learning, read {doc}`machine-learning essentials
<../get-started/ml-foundations>` first. The {doc}`Scientific & Theoretical
Glossary <../glossary/science>` defines unfamiliar terms.

<span id="how-ce-works"></span><span id="how-calibrated-explanations-works"></span>

Continue to {doc}`How CE Works <how-ce-works>` for theoretical foundations, CE methodology, calibration methods, factual and alternative explanations, advanced scientific methods and statistical properties. Guarantees and non-guarantees are mode-specific; consult
{doc}`Calibrated interval semantics <../foundations/concepts/calibrated_interval_semantics>`.

To try the library rather than study the methods, start with
{doc}`Get started <../get-started/index>`. For transparency and oversight
context, see the {doc}`EU AI Act playbook <../practitioner/playbooks/eu-ai-act-compliance>`;
it is not evidence of compliance, and its wording remains under review.

Entry-point tier: Tier 1.

```{toctree}
:hidden:
:maxdepth: 2

Why Calibrated Explanations <../get-started/why-ce>
Tasks, Modes and Capabilities <../get-started/ce-tasks-and-modes>
Comparison with Other Methods <../compare>
How CE Works <how-ce-works>
```
