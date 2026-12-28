# Why Calibrated Explanations: from a conventional workflow to Calibrated Explanations

<span id="why-ce-from-a-conventional-to-a-ce-workflow"></span>

For the workflow figure and the two ways to try CE, start with {doc}`QuickStart <index>`.

A conventional workflow trains and evaluates a predictive model. CE adds
calibration and explanations of model responses to that workflow. The
{doc}`What & Why overview <../sections/understand-ce>` introduces CE's scope and
links to its relationship with other methods. Terms such as *feature*, *label* and *test set*
are introduced in {doc}`ml-foundations`.

## What a conventional workflow leaves open

In a conventional supervised workflow you split labelled data into a
training set and a test set, train a model, let it predict, and measure
predictive performance on the test set. That tells you how well the model
performs **on average**, using a metric suited to its task. When someone has to act on **one** prediction, three questions
remain open:

- **Is the score a real probability?** Many models produce scores that look
  like probabilities but are not calibrated: among cases scored 0.9, far
  more or far fewer than 90% may turn out positive.
- **How certain is this prediction?** A single number hides how well the data
  support it.
- **Why this prediction, and how firm is that reason?** Local methods such as SHAP and LIME can explain raw or calibrated model outputs. CE constructs factual and alternative rules from calibrated outputs and reports rule-level uncertainty. See {doc}`Comparison with other methods <../compare>`.

(calibration-vs-accuracy)=
## Calibration is not accuracy

For a calibrated probability forecast, among many cases assigned a
probability near 0.7, approximately 70% should have a positive outcome.
Accuracy instead measures how often a chosen class label is correct. A
classifier can be accurate but miscalibrated; a constant forecast equal to
the overall event frequency can be calibrated but have little ability to
distinguish individual cases. Calibration says nothing about whether one
individual prediction is correct. See {doc}`ml-foundations` for data and
evaluation basics and {doc}`../foundations/concepts/calibration_methods` for
the statistical construction.

## The Calibrated Explanations workflow

<span id="the-ce-workflow"></span>

See {doc}`QuickStart <index>` for the workflow diagram and the roles of the training, calibration and test sets. The {doc}`CE workflow <../foundations/concepts/ce_workflow>` explains how the calibrated output is used to construct explanations.

## What Calibrated Explanations gives you: one example

<span id="what-ce-gives-you-one-example"></span>

A model flags breast-tumour samples as *malignant* or *benign* from 30
measurements of cell nuclei. (This is an educational example on a public
dataset, not clinical decision support.) For one sample, here is what the
model alone gives, and what CE adds. {doc}`CE by example <ce-by-example>`,
follows this case step by step without code; the
{doc}`Python walkthrough <quickstart_walkthrough>` produces the same numbers with code.

| Question | The model alone | With CE |
|---|---|---|
| What is predicted? | *malignant* | *malignant*, with a calibrated probability of *benign* of 0.29, between 0.17 and 0.33 |
| Why? | — | The strongest reason is `worst concave points > 0.14`: with typical values below 0.14 instead, the calibrated probability of *benign* would be about 0.19 higher |
| How would a different feature condition change the estimated probability? | — | If `worst concave points` were below 0.14, the calibrated probability of *benign* would be about 0.48; the point estimate remains below 0.5 |

The figure shows how to read the three parts:

```{raw} html
<figure class="ce-figure ce-figure--compact">
  <a href="../_static/figures/ce-reading-an-output.svg" title="Open the figure at full size">
    <img src="../_static/figures/ce-reading-an-output.svg" width="480" height="572" alt="Three panels. 1, calibrated prediction: the calibrated probability of benign is 0.29, with a range from 0.17 to 0.33, all below 0.5, so the label is malignant. 2, factual rule worst concave points greater than 0.14: weight minus 0.19, with a range from minus 0.31 to minus 0.05, all below 0, so this condition lowers the probability of benign. 3, alternative worst concave points below 0.14: the calibrated probability of benign would be 0.48, with a range from 0.33 to 0.60, instead of 0.29 now; this describes how the model would respond, not a recommended action.">
  </a>
  <figcaption>Reading a CE output for the example case: the prediction, one factual rule and one alternative, each with its range.</figcaption>
</figure>
```

Read the panels from top to bottom. Panel 1 places the probability of
*benign* on a 0-to-1 scale; its estimate and range are below the 0.5 label
boundary. Panel 2 switches to a weight scale centered on zero: the negative
weight and range describe a condition associated with a lower model
probability of *benign*. Panel 3 returns to the probability scale for the
opposite feature condition. Its range crosses 0.5 even though its estimate
does not. This compares model responses, without establishing a causal
effect or recommending an intervention.

## The four ideas behind it

- **Calibration.** CE relates model outputs to known outcomes on held-out
  data. See {ref}`Calibration is not accuracy <calibration-vs-accuracy>` for the
  probability interpretation and {doc}`ce-tasks-and-modes` for CE's modes.
- **Range (uncertainty).** The lower and upper value around a prediction
  (panel 1), returned when requested with `uq_interval=True` on prediction
  calls. The statistical interpretation depends on the mode: a probability
  pair, an interval in target units, or event-probability bounds. A guarantee
  about repeated cases is not a promise about one case.
- **Factual explanation.** For each feature, a rule that holds for the case and
  a weight comparing the observed calibrated prediction with substituted
  feature values, with a range (panel 2). For a probability output, +0.20
  means 20 percentage points, not a 20% relative increase. A range crossing
  zero covers both directions; excluding zero is not a significance test.
- **Alternative explanation.** What the calibrated prediction would be if one
  feature had a value in a different range (panel 3).

## What Calibrated Explanations needs from you

<span id="what-ce-needs-from-you"></span>

| Requirement | Details |
|---|---|
| A supervised task | Classification (a class) or regression (a number), one prediction per case |
| A compatible model | A scikit-learn-style model with `predict`; classifiers must also provide `predict_proba` (without it, calibration fails) |
| Labelled calibration data | Cases with known outcomes that the model was **not** trained on, with the same features |
| The same features for new cases | New cases must be described exactly like the training and calibration data |
| Some extra computation | An explanation asks the calibrated model for many extra predictions per explained case |

Keep these data roles separate: train the model, calibrate CE on held-out
cases, then evaluate on untouched test cases. Split before fitting
preprocessing as well. {doc}`ML essentials <ml-foundations>` (A5) explains
data leakage and how to avoid it.

## Assumptions and limitations

- **Data and protocol.** Calibration and new cases must be *exchangeable*:
  reordering them leaves their joint distribution unchanged. Independent
  samples from one stable population are an example. A shift in the population
  or time-dependent drift can violate this assumption even when new cases
  look superficially similar. Keep the predictive
  model and fitted preprocessing fixed before calibration; the full
  method-specific prerequisites are in the semantics reference. An empirical
  calibration check alone cannot establish these conditions.
- **Many cases, not one.** Calibration statements describe behaviour over many
  cases. They do not guarantee correctness for an individual prediction or
  locate its unknown "true probability" inside the reported pair.
- **Mode-specific guarantees.** What the range guarantees differs between
  classification, interval regression and probabilistic regression; see
  {doc}`../foundations/concepts/calibrated_interval_semantics`.
- **The model, not the world.** Explanations describe how the **model**
  responds. They are not causal evidence, and an alternative may describe a
  change that is impossible or undesirable in practice.
- **Not a model fix.** CE calibrates and explains a model; it does not make a
  weak model accurate.

<span id="continue"></span>

## Calibrated Explanations outputs in a concrete case

<span id="ce-outputs-in-a-concrete-case"></span>

{doc}`CE by example <ce-by-example>` follows a prediction through calibration,
a factual rule and an alternative. The
{doc}`CE workflow <../foundations/concepts/ce_workflow>` connects those
comparisons to feature substitutions, while
{doc}`calibration_methods <../foundations/concepts/calibration_methods>`
develops the calibration construction behind the reported outputs.
