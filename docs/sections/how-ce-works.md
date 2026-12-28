(how-ce-works)=
# How CE Works

<span id="how-ce-works-the-theory-behind-it"></span>
<span id="the-chain-to-follow"></span><span id="calibration-methods-and-their-limits"></span><span id="from-calibrated-prediction-to-explanation"></span><span id="assumptions-and-guarantees"></span>
<span id="pages-in-this-section"></span><span id="read-in-this-order"></span>

Learn how CE calibrates predictions, builds explanations, and quantifies uncertainty.

First identify the **prediction task**: predicting a class or a numerical outcome. Then choose the **CE mode** according to the output you want to explain.

| Task | Mode | What the output and its uncertainty describe |
|---|---|---|
| Classification | Binary or multiclass classification | A class probability and Venn–Abers bounds. Identify the explained class. Default multiclass normalisation rescales the bounds and an upper bound can exceed 1; see the mode-specific semantics. |
| Regression | Interval regression | A numerical prediction and a conformal prediction interval in the target's units. |
| Regression | Probabilistic regression | The probability of a defined event, such as the target being at most a threshold, and bounds on that probability. |

Venn–Abers predictors calibrate class (or event) probabilities; a conformal
predictive system (CPS) constructs a predictive distribution for a numerical
outcome from calibration data. Start with the three core capabilities:
calibrated prediction, factual explanation and alternative explanation.

Optional capabilities apply at different steps. Conditional calibration groups the calibration cases, rejection acts on predictions, and guarding or conjunctions refine explanations where supported. Filters select which alternative rules to examine. See the {doc}`capability map <../tasks/capabilities>` for availability and the {doc}`guarantees and limits <../foundations/concepts/calibrated_interval_semantics>` for assumptions.

{ref}`Which method CE uses for each task <ce-workflow-methods>` shows the
chain for the three modes in one table; the
{ref}`worked construction <ce-workflow-explanations>` builds a factual weight
step by step; and {ref}`What the guarantees rest on <ce-workflow-guarantees>`
separates the assumptions from what they do and do not give you.

1. {doc}`The CE workflow <../foundations/concepts/ce_workflow>`: fit,
   calibrate, predict, explain; how a calibrated prediction becomes the input
   of an explanation, with one worked construction.
2. {doc}`Calibration by task <../foundations/concepts/calibration_methods>`:
   Venn–Abers predictors for classification and conformal predictive systems
   for regression, with the formal statements.
3. {doc}`Factual and alternative explanations <../foundations/concepts/alternatives>`:
   the "why" and "what if" explanations, and optional ensured filters.
4. {doc}`Guarantees and limits by mode <../foundations/concepts/calibrated_interval_semantics>`:
   interval semantics, assumptions, guarantees and non-guarantees.

To compare those outputs side by side, run the {doc}`classification example
<../get-started/quickstart_classification>` and the {doc}`regression example
<../get-started/quickstart_regression>`. For optional operations, use the
{doc}`capability map <../tasks/capabilities>` to see which modes support
each operation and where it fits in the workflow.

For published studies and reproduction instructions, see
{doc}`Research and Reproducibility <../researcher/index>`.

```{toctree}
:hidden:
:maxdepth: 1

The Calibrated Explanations Workflow <../foundations/concepts/ce_workflow>
Calibration by Task <../foundations/concepts/calibration_methods>
Factual and Alternative Explanations <../foundations/concepts/alternatives>
Guarantees and Limits by Mode <../foundations/concepts/calibrated_interval_semantics>
```
