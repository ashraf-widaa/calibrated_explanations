(how-ce-works)=
# How CE Works

<span id="how-ce-works-the-theory-behind-it"></span><span id="the-chain-to-follow"></span><span id="calibration-methods-and-their-limits"></span><span id="from-calibrated-prediction-to-explanation"></span><span id="assumptions-and-guarantees"></span><span id="pages-in-this-section"></span><span id="read-in-this-order"></span><span id="read-the-methodology-in-order"></span><span id="study-further"></span>

:::{div} ce-lead
CE relates a fitted model to held-out outcomes, predicts with the calibrated result, and builds explanations by asking the calibrated model what it would predict under other feature conditions.
:::

The six sections below move from concepts to formal limits. Each one ends at the page that holds the full treatment.

(ce-theoretical-foundations)=
## Theoretical foundations

A supervised model learns a relation between features {math}`x` and an outcome {math}`y` from labelled examples. For a new instance it returns a class, a score or a number. Four ideas are needed to judge that output.

- **Calibration.** A probability forecast is calibrated when outcomes occur as often as the forecast says. Among cases assigned a probability {math}`p`, a proportion of about {math}`p` should turn out positive: {math}`P(Y = 1 \mid \hat{p}(X) = p) = p`.
- **Predictive uncertainty.** Any prediction is made from limited data about a variable world. A range expresses this, and its meaning depends on how it was constructed.
- **Predictive distribution.** For a numerical outcome, a distribution over possible values says more than one number. Intervals and event probabilities can both be read from it.
- **Exchangeability.** Calibration transfers from past cases to new ones only if the two are comparable. Formally, reordering the cases must leave their joint distribution unchanged. Independent draws from one stable population satisfy this. Data from before and after a change in practice may not.

{doc}`Machine learning essentials <../get-started/ml-foundations>` introduces models, data roles and explanations from the beginning.

(ce-methodology)=
## CE methodology and workflow

CE needs two things: a compatible fitted model, and labelled calibration data that the model has not seen. The model stays fixed. CE learns how the model's outputs relate to known outcomes, and uses that relation for every later prediction and explanation.

```{raw} html
<figure class="ce-figure">
  <a href="../_static/figures/ce-in-ml-workflow.svg" title="Open the figure at full size">
    <picture>
      <source media="(max-width: 600px)" srcset="../_static/figures/ce-in-ml-workflow-narrow.svg">
      <img src="../_static/figures/ce-in-ml-workflow.svg" width="1000" height="540" alt="In blue, a conventional workflow: labelled data is split into training and test sets, a model is trained (or an existing one is used), it predicts a label or a raw score, and it is evaluated on the test set. In orange, what CE adds: a calibration set held out from training, a Calibrate step (Venn-Abers predictors or conformal predictive systems) and an Explain step (factual and alternative explanations). CE returns a calibrated prediction with a lower and upper value and an explanation whose rules and weights each have a range; both are evaluated and interpreted on the test set.">
    </picture>
  </a>
  <figcaption><strong>Figure 1. The CE methodology.</strong> Where CE fits in a machine-learning workflow: conventional steps in blue, CE's additions in orange.</figcaption>
</figure>
```

The figure separates the two kinds of result. A calibrated prediction describes the outcome for the instance. An explanation describes how the model responds to feature conditions. Each has its own range, and the two ranges are interpreted differently.

Predictions and explanations are requested independently. {doc}`The CE workflow <concepts/ce_workflow>` follows one case through every step.

(ce-calibration-by-mode)=
## Calibration methods

The question you ask determines the calibration method, and the method determines what the range means.

| Mode | Calibration method | The range describes |
|---|---|---|
| Classification | Venn–Abers predictors | The probability of a class |
| Interval regression | Conformal predictive system (CPS) | The target value |
| Probabilistic regression | CPS scores calibrated with Venn–Abers | The probability of an event |

### Classification: Venn–Abers

The true class of a new instance is unknown, so Venn–Abers considers both possibilities. It fits a monotone (isotonic) relation between score and outcome twice: once with the new case labelled negative, and once with it labelled positive. The two fits give two probabilities, {math}`p_0` and {math}`p_1`, which CE reports as the lower and upper value. CE also merges them into one estimate:

```{math}
p = \frac{p_1}{1 - p_0 + p_1}
```

For more than two classes, CE calibrates each class against all others and normalizes the results.

### Interval regression: conformal predictive systems

A CPS starts from the residuals {math}`y_i - \hat{y}(x_i)` on the calibration set. Added to the prediction for a new instance, they form a distribution of plausible outcomes. CE reports its median and the percentiles you request. By default these are the 5th and 95th, which give a nominal 90% interval.

### Probabilistic regression: CPS and Venn–Abers together

Here the question concerns an event, such as {math}`Y \le t`. A CPS supplies a score for the event, and Venn–Abers calibrates that score against what happened in the calibration data. CE uses one part of the calibration set for each stage.

{doc}`Calibration methods <concepts/calibration_methods>` derives these constructions with worked examples. {doc}`Probabilistic regression <concepts/probabilistic_regression>` develops the third mode.

(ce-explanation-methodology)=
## Explanation methodology

Both kinds of explanation come from one procedure. CE changes one feature of the instance, keeps the others fixed, and asks the calibrated model again.

1. **Feature conditions.** Numerical features are divided into ranges based on the calibration data. Categorical features use their categories. The range that contains the instance becomes its condition, for example `worst concave points > 0.14`.
2. **Substitution.** CE replaces the feature value with representative values from another range and averages the calibrated predictions.
3. **Two readings.** The substituted prediction can be compared with the original one, or reported directly.

| | Factual explanation | Alternative explanation |
|---|---|---|
| The condition | Holds for the instance | Does not hold for the instance |
| The number | A **weight**: original prediction minus substituted prediction | A **prediction** under the changed condition |
| Example | `worst concave points > 0.14` has weight −0.19 | `worst concave points < 0.14` gives 0.48 instead of 0.29 |
| The range | Describes the comparison | Describes the prediction in the scenario |

The example explains the probability of *benign*, which is not the class the model predicts for this case. Always identify the explained quantity before reading a sign.

The weights do not add up to the prediction, because each one is a separate comparison. {ref}`How an explanation is built <ce-workflow-explanations>` works through these numbers. {doc}`Alternative explanations <concepts/alternatives>` covers the second kind in depth.

(ce-advanced-methods)=
## Advanced scientific methods

These methods refine one part of the procedure. Not every method applies to every mode.

| Method | What it changes | Applies to | Read more |
|---|---|---|---|
| Conditional (Mondrian) calibration | Calibrates separately within predefined categories | All modes | {doc}`Mondrian calibration <../practitioner/playbooks/mondrian-calibration>` |
| Difficulty estimation and normalization | Widens intervals for cases that are harder to predict | Interval and probabilistic regression | {doc}`Normalization guide <../practitioner/advanced/normalization-guide>` |
| Guarded explanations | Removes substituted values that look unlike the calibration data | All modes | {doc}`Guarded explanations <concepts/guarded_explanations>` |
| Rejection | Flags cases whose prediction set does not single out one answer | Classification and probabilistic regression | {doc}`Reject policy guide <../practitioner/advanced/reject-policy>` |
| Conjunctive rules | Evaluates conditions on several features together | All modes | {doc}`Result Inspection and Refinement <../software/functional-implementation/result-inspection-and-refinement>` |
| Alternative filters | Keep alternatives that reinforce, weaken or reverse the prediction, or that reduce the reported width | Alternative explanations in all modes | {doc}`Alternative explanations <concepts/alternatives>` |

The exact definitions of the alternative filters, and the error statements for rejection, are under review by the CE authors.

(ce-statistical-properties)=
## Statistical properties and limitations

The three output types look alike but mean different things. The canonical figure and the full statements are in {ref}`Calibrated interval semantics <ce-output-types>`.

| Mode | The property concerns | It rests on | It does not say |
|---|---|---|---|
| Classification | The calibration of the Venn–Abers pair, over many cases | Exchangeability; a model fixed before calibration | That the true probability of one case lies between the bounds |
| Interval regression | How often intervals contain the outcome, over many cases | Exchangeability; a fixed model and difficulty estimator | That every subgroup or every case has the same coverage |
| Probabilistic regression | The calibration of the event probability | Exchangeability; the split of the calibration set into two parts | Where the target value itself lies |

Some limits hold in every mode:

- Alternatives describe the model's response. They do not establish **causal effects**.
- No formal statistical **coverage** is claimed for individual feature weights.
- A weight range that excludes zero is **not** a test of statistical significance.
- Calibration is not guaranteed under arbitrary **distribution shift**.
- A property established for one mode does **not** transfer to another.

Exact validity wording for several outputs is still being confirmed by the CE authors. {ref}`Open questions <open-author-questions>` lists every open item.

**Next:** see how the library implements these steps in {doc}`Functional Implementation <../software/functional-implementation/index>`, or try them in {doc}`CE in Practice <../practitioner/index>`.

:::{div} ce-tier
Entry-point tier: Tier 1.
:::

```{toctree}
:hidden:
:maxdepth: 1

Machine Learning Essentials <../get-started/ml-foundations>
The CE Workflow <concepts/ce_workflow>
Calibration Methods <concepts/calibration_methods>
Probabilistic Regression <concepts/probabilistic_regression>
Alternative Explanations <concepts/alternatives>
Guarded Explanations <concepts/guarded_explanations>
Calibrated Interval Semantics <concepts/calibrated_interval_semantics>
More Concepts <concepts/index>
```
