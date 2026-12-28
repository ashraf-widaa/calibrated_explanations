# Understand CE: What & Why

<span id="understand-calibrated-explanations"></span>

<span id="understand-ce"></span>

Use this page to decide when calibrated predictions and local explanations are useful. To try CE, start with {doc}`QuickStart <../get-started/index>`.

(ce-what-why)=
## Calibrated Explanations: What & Why

See when uncertainty matters and how CE compares with other explanation methods.

Probability calibration addresses whether forecast probabilities agree with observed outcome frequencies. Local explanation methods describe a model output for one case. Methods such as LIME and SHAP can work with calibrated predictions when supplied with a calibrated prediction function.

CE adds calibration and uncertainty-aware local explanations to an existing
supervised model: it first calibrates the model's outputs on held-out labelled
data, then explains the calibrated output without retraining the fitted model. Prediction calls can return uncertainty
information, and explanations report ranges for their feature weights. These
ranges describe different quantities; they do not establish cause and
effect, and their statistical meaning requires stated assumptions.

CE outputs can also support a discussion of transparency and oversight. The
{doc}`EU AI Act context <../practitioner/playbooks/eu-ai-act-compliance>`
playbook (in *CE in Practice*) examines that relationship; it is not evidence
of compliance, and its compliance wording remains under review.

1. {doc}`Why CE <../get-started/why-ce>`: why uncertainty matters, and how a
   machine-learning workflow changes when CE is added, including the distinction
   between calibration and accuracy.
2. {doc}`Predictive tasks, CE modes and capabilities <../get-started/ce-tasks-and-modes>`:
   classification, interval regression and probabilistic (thresholded)
   regression, and the question each answers.

<span id="how-ce-works"></span><span id="how-calibrated-explanations-works"></span>

Continue to {ref}`How CE Works <how-ce-works>` for calibration methods, explanation construction, and statistical assumptions.

## Context and foundations

- {doc}`Comparison with other methods <../compare>`: what CE answers that
   attribution methods, counterfactual methods and conformal prediction
   alone do not.
- {doc}`ML and statistical foundations <../foundations/index>`: features,
   targets, training, calibration and evaluation data, starting from the
   {doc}`machine-learning essentials <../get-started/ml-foundations>` for
   readers new to machine learning.

Further concept pages, on explanation structures, guarded explanations and
probabilistic regression, are collected in
{doc}`More concepts <../foundations/concepts/index>`. Short definitions are in
the {doc}`Scientific & Theoretical Glossary <../glossary/science>`.

Software components and execution flow are described separately, under
{doc}`Software Architecture & Integration <software-integration>`.

**Continue by goal.** Study the methods and assumptions in {ref}`How CE Works <how-ce-works>`, or choose a guided example in {doc}`QuickStart <../get-started/index>`.

```{toctree}
:hidden:
:maxdepth: 2

Why Calibrated Explanations <../get-started/why-ce>
Tasks, Modes and Capabilities <../get-started/ce-tasks-and-modes>
Comparison with Other Methods <../compare>
Coming from SHAP or LIME <../get-started/coming-from-shap-lime>
```
