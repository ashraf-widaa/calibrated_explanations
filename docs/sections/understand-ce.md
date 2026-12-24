# Understand CE: What & Why

<span id="understand-calibrated-explanations"></span>

<span id="understand-ce"></span>

This section explains the methods, assumptions and guarantees behind
Calibrated Explanations: what problem CE addresses and when it is useful,
then how its workflow produces calibrated outputs and explanations and which
assumptions those outputs rest on. New to CE? Begin with the workflow and worked prediction in {doc}`QuickStart <../get-started/overview>`.

Each concept has one main page in this section. Other pages summarize it and
link here.

(ce-what-why)=
## Calibrated Explanations: What & Why

See when uncertainty matters and how CE compares with other explanation methods.

Probability calibration addresses whether forecast probabilities agree with observed outcome frequencies. Local explanation methods describe a model output for one case. Methods such as LIME and SHAP can work with calibrated predictions when supplied with a calibrated prediction function.

CE first calibrates the model's outputs on held-out labelled data, then
explains the calibrated output. Prediction calls can return uncertainty
information, and explanations report ranges for their feature weights. These
ranges describe different quantities; they do not establish cause and
effect, and their statistical meaning requires stated assumptions.

CE outputs can also support a discussion of transparency and oversight. The
{doc}`EU AI Act context <../practitioner/playbooks/eu-ai-act-compliance>`
playbook (in *CE in Practice*) examines that relationship; it is not evidence
of compliance, and its compliance wording remains under review.

1. {doc}`Why CE <../get-started/why-ce>`: why uncertainty matters, and how a
   machine-learning workflow changes when CE is added.
2. {doc}`Predictive tasks, CE modes and capabilities <../get-started/ce-tasks-and-modes>`:
   classification, interval regression and probabilistic (thresholded)
   regression, and the question each answers.

<span id="how-ce-works"></span><span id="how-calibrated-explanations-works"></span>

Continue to {ref}`How CE Works <how-ce-works>` for calibration methods, explanation construction, and statistical assumptions.

## Context and foundations

7. {doc}`Comparison with other methods <../compare>`: what CE answers that
   attribution methods, counterfactual methods and conformal prediction
   alone do not.
8. {doc}`ML and statistical foundations <../foundations/index>`: features,
   targets, training, calibration and evaluation data, starting from the
   {doc}`machine-learning essentials <../get-started/ml-foundations>` for
   readers new to machine learning.

Further concept pages, on explanation structures, guarded explanations and
probabilistic regression, are collected in
{doc}`More concepts <../foundations/concepts/index>`. Short definitions are in
the {doc}`Scientific & Theoretical Glossary <../glossary/science>`.

Software components and execution flow are described separately, under
{doc}`Software Architecture & Integration <software-integration>`.

**Next section:** {doc}`Use CE: CE in Practice <in-practice>`.

```{toctree}
:hidden:
:maxdepth: 2

Why Calibrated Explanations <../get-started/why-ce>
Tasks, Modes and Capabilities <../get-started/ce-tasks-and-modes>
Comparison with Other Methods <../compare>
Coming from SHAP or LIME <../get-started/coming-from-shap-lime>
ML and Statistical Foundations <../foundations/index>
```
