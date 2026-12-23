# Understand Calibrated Explanations

<span id="understand-ce"></span>

This section explains the methods, assumptions and guarantees behind
Calibrated Explanations: what problem CE addresses and when it is useful,
then how its workflow produces calibrated outputs and explanations and which
assumptions those outputs rest on. New to CE? Begin with the workflow and worked prediction in {doc}`Get Started <../get-started/overview>`.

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

(how-ce-works)=
## How Calibrated Explanations Works

Learn how CE calibrates predictions, builds explanations, and quantifies uncertainty.

First identify the **prediction task**: predicting a class or a numerical outcome. Then choose the **CE mode** according to the output you want to explain.

| Task | Mode | What the output and its uncertainty describe |
|---|---|---|
| Classification | Binary or multiclass classification | A class probability and Venn–Abers bounds. Identify the explained class. Multiclass normalisation can rescale the bounds, so use the mode-specific semantics when reading them. |
| Regression | Interval regression | A numerical prediction and a conformal prediction interval in the target's units. |
| Regression | Probabilistic regression | The probability of a defined event, such as the target being at most a threshold, and bounds on that probability. |

Optional capabilities apply at different steps. Conditional calibration groups the calibration cases, rejection acts on predictions, and guarding or conjunctions refine explanations where supported. Filters select which alternative rules to examine. See the {doc}`capability map <../tasks/capabilities>` for availability and the {doc}`guarantees and limits <../foundations/concepts/calibrated_interval_semantics>` for assumptions.

{ref}`Which method CE uses for each task <ce-workflow-methods>` shows the
chain for the three modes in one table; the
{ref}`worked construction <ce-workflow-explanations>` builds a factual weight
step by step; and {ref}`What the guarantees rest on <ce-workflow-guarantees>`
separates the assumptions from what they do and do not give you.

3. {doc}`The CE workflow <../foundations/concepts/ce_workflow>`: fit,
   calibrate, predict, explain; how a calibrated prediction becomes the input
   of an explanation, with one worked construction.
4. {doc}`Calibration by task <../foundations/concepts/calibration_methods>`:
   Venn–Abers predictors for classification and conformal predictive systems
   for regression, with the formal statements.
5. {doc}`Guarantees and limits by mode <../foundations/concepts/calibrated_interval_semantics>`:
   interval semantics, assumptions, guarantees and non-guarantees.
6. {doc}`Factual and alternative explanations <../foundations/concepts/alternatives>`:
   the "why" and "what if" explanations, and ensured filters.

To compare those outputs side by side, run the {doc}`classification example
<../get-started/quickstart_classification>` and the {doc}`regression example
<../get-started/quickstart_regression>`. For optional operations, use the
{doc}`capability map <../tasks/capabilities>` to see which modes support
each operation and where it fits in the workflow.

For published studies and reproduction instructions, see
{doc}`Research and Reproducibility <../researcher/index>`.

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
The Calibrated Explanations Workflow <../foundations/concepts/ce_workflow>
Calibration by Task <../foundations/concepts/calibration_methods>
Guarantees and Limits by Mode <../foundations/concepts/calibrated_interval_semantics>
Factual and Alternative Explanations <../foundations/concepts/alternatives>
Comparison with Other Methods <../compare>
ML and Statistical Foundations <../foundations/index>
```
