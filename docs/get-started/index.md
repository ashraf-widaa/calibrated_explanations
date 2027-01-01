# Get started

<span id="get-started-with-calibrated-explanations"></span>
<span id="quickstart"></span>

```{raw} html
<script>
  const legacyBrowserAnchors = ["try-ce-in-your-browser","get-started","quick-start-understand-calibrated-explanations-and-create-your-first-explanation","where-ce-fits","quick-start-understand-explore-and-apply-ce","quick-start-understand-ce-and-create-your-first-explanation","quick-start-try-ce-in-your-browser","qs-path-a","choose-a-browser-example","path-a-continue-without-installation","choose-a-guided-example-by-mode","expert-hub-one-classification-and-one-regression-example-side-by-side","experiment-with-ce-outputs-expert-lab","qs-expert-lab","expert-hub-guided-examples","binary-classification-with-diabetes","option-1-expert-hub-explore-the-ce-workflow","qs-screenshot-1","qs-screenshot-2","qs-screenshot-3","expert-hub-housing","interval-and-probabilistic-regression-with-california-housing","qs-screenshot-4","qs-screenshot-5","expert-hub-iris","multiclass-classification-with-iris","decision-lab-decide-then-reconsider","follow-a-guided-scenario-decision-lab","scenario-mission-control","scenario-port-authority","try-decision-lab","decision-lab-guided-examples","decision-lab-mission-control","binary-classification-with-mission-control","qs-screenshot-6","qs-screenshot-7","decision-lab-precision-works","interval-and-probabilistic-regression-with-precision-works","qs-screenshot-8","qs-screenshot-9","decision-lab-multiclass","multiclass-companion-exercise","run-ce-locally","qs-worked-cases","try-step-1","try-step-2","try-step-3","try-step-4","try-step-5","try-step-6","two-worked-cases-step-by-step","step-1-task-and-data","step-2-model-and-calibration","step-3-prediction-and-uncertainty","step-4-factual-explanation","step-5-one-alternative","step-6-the-same-district-a-threshold-question","try-cls-factual-figure","try-reg-factual-figure","try-cls-alternatives-figure","try-reg-alternatives-figure","try-thr-factual-figure","run-the-examples-in-python-practitioner-hub","quick-start-learn-the-ce-workflow-and-read-your-first-explanation","define-a-predictive-task","the-ce-workflow-fit-calibrate-predict-explain-interpret","qs-in-60-seconds","qs-predictive-task","ce-in-four-steps-train-calibrate-explain-interpret","calibrated-explanations-in-60-seconds","ce-in-60-seconds","task-mode-and-capability","choose-your-predictive-task-and-ce-mode","which-ce-task-am-i-doing","which-ce-mode-am-i-using","which-calibrated-explanations-mode-am-i-using","path-b-install-ce-locally","read-the-uncertainty-beside-each-output","checkpoint-and-next-action","go-deeper","understand-your-results-and-continue","your-learning-journey","your-path-through-this-section","where-should-i-go-next","next-steps","look-things-up","reference-and-further-reading","the-ce-workflow-overview","choose-your-predictive-task-and-calibrated-explanations-mode","compare-the-browser-and-python-routes","path-b-install-calibrated-explanations-locally","understand-your-results","check-yourself","where-to-go-next","qs-python","qs-workflow","qs-task-mode-capability","qs-choose-route","qs-uncertainty","qs-checkpoint","quick-start-next","choose-your-path","before-you-start","continue-after-the-browser-example"];
  if (legacyBrowserAnchors.includes(window.location.hash.slice(1))) {
    window.location.replace("try-in-browser.html" + window.location.hash);
  }
</script>
```


<span id="choose-how-to-try-ce"></span><span id="continue-in-python"></span><span id="read-a-first-result"></span><span id="how-ce-relates-to-other-methods"></span><span id="key-capabilities"></span><span id="ce-software-overview"></span><span id="explore-ce"></span>

:::{div} ce-lead
Calibrated Explanations (CE) helps you judge a single model prediction. It calibrates the prediction, reports how uncertain it is, and explains what drives it.
:::

<span id="why-calibrate-and-explain-predictions"></span>

## What does CE provide?

Suppose a model reports a 90% probability that a customer will leave. Three questions follow, and CE addresses each of them.

::::{grid} 1 1 2 3
:gutter: 3
:class-container: ce-grid

:::{grid-item-card} Is the probability reliable?
:class-card: ce-card ce-ic-scale

CE calibrates model outputs against known outcomes.
:::

:::{grid-item-card} How uncertain is this prediction?
:class-card: ce-card ce-ic-bars ce-t-teal

CE reports a range suited to the question you ask.
:::

:::{grid-item-card} What drives this prediction?
:class-card: ce-card ce-ic-search ce-t-amber

CE explains the calibrated prediction, one instance at a time.
:::

::::

### Calibration: is the probability reliable?

Collect the cases to which a model assigns a probability of about 70%. If the probabilities are calibrated, the event occurs in about 70% of them. CE uses labelled data held out from training to bring the reported probabilities closer to the observed frequencies.

Calibration is not predictive accuracy. A classifier can choose the right class often and still report probabilities that are too high or too low. See {ref}`Calibration is not accuracy <calibration-vs-accuracy>`.

### Uncertainty: how much does the prediction tell us?

A single number hides how much support it has. CE can return a range with the prediction, and the meaning of the range depends on the question:

- **How likely is a class or an event?** CE returns a probability with a lower and an upper value, for example 0.70 with bounds 0.45 and 0.85.
- **What value should I expect?** CE returns a prediction interval in the units of the target, for example a house value of $300,000 with an interval from $260,000 to $350,000.

These numbers are illustrations, not CE output.

### Explanations: what drives this prediction?

CE provides two kinds of local explanation, each for one instance:

- A **factual explanation** lists conditions that hold for the instance, such as `income > 40,000`. Each condition has a signed weight that shows how it moves the calibrated prediction, together with a range.
- An **alternative explanation** shows what the calibrated model would predict under a different condition, such as `income < 40,000`.

Both describe how the model responds. Neither shows that changing a feature would change the real outcome.

## What CE adds to a machine-learning workflow

A conventional workflow fits a predictive model on labelled training data and uses it to predict new instances. CE keeps that model and adds a calibration step based on separate labelled data.

```{raw} html
<figure class="ce-figure" id="qs-workflow-figure">
  <a href="../_static/figures/ce-adds-to-workflow.svg" title="Open the figure at full size">
    <picture>
      <source media="(max-width: 767px)" srcset="../_static/figures/ce-adds-to-workflow-narrow.svg" width="360" height="912">
      <img src="../_static/figures/ce-adds-to-workflow.svg" width="920" height="512" alt="Top row, supervised machine learning: labelled training data is used to train a model, or an already fitted model is used. The fitted model returns a prediction for the features of a new instance. Bottom row, with Calibrated Explanations: CE uses the same fitted model, without retraining it, together with separate labelled calibration data. Three outputs can be requested: a calibrated prediction with uncertainty that depends on the task, a factual explanation, and alternative explanations. Independent labelled test data is used to evaluate the calibrated outputs.">
    </picture>
  </a>
  <figcaption><strong>Figure 1. What CE adds to supervised machine learning.</strong> Blue marks the conventional workflow and orange marks what CE adds. The three outputs on the right are requested separately.</figcaption>
</figure>
```

**Each data set has one job.** The proper training set fits the model. The calibration set relates model outputs to known outcomes. The independent test set evaluates the result. New instances need feature values only, because their outcomes are not yet known. You are responsible for keeping these sets apart.

### Two ways to prepare the model

| Your situation | What you do | What CE does |
|---|---|---|
| The model is not trained yet | Fit it through the CE wrapper | Passes the proper training set to your model |
| The model is already trained | Wrap the fitted model | Uses the model as it is, without retraining |

After calibration, you can request a prediction, a factual explanation or alternative explanations. Each request stands on its own, and none of them requires another one first.

<span id="supported-tasks-and-prediction-modes"></span>

### Prediction tasks and modes

The task is what your model predicts: a class or a number. The mode is the question you ask about it.

| Mode | Example question | What CE returns | Call |
|---|---|---|---|
| Binary classification | How probable is the positive class? | A probability with bounds | `predict_proba(X, uq_interval=True)` |
| Multiclass classification | How probable is each iris species? | A probability with bounds for each class | `predict_proba(X, uq_interval=True)` |
| Interval regression | What value should I expect, and in what range? | A value with a prediction interval | `predict(X, uq_interval=True)` |
| Probabilistic regression | How probable is a value of at most 150? | An event probability with bounds | `predict_proba(X, threshold=150, uq_interval=True)` |

Every mode explains with `explain_factual(X)` and `explore_alternatives(X)`. Pass the same `threshold` for probabilistic regression.

The guarantees differ between modes. {doc}`Calibrated interval semantics <../foundations/concepts/calibrated_interval_semantics>` states them for each mode.

<span id="core-and-optional-operations"></span>

### Core and optional capabilities

Calibration, calibrated prediction, factual explanations and alternative explanations are the **core** of CE. **Optional** capabilities extend a particular step. Examples are calibration within groups, rejection of uncertain cases, and filters for alternative explanations.

To study the ideas, continue to {doc}`Understanding CE <../foundations/index>`. To see how the library realizes them, open the {doc}`CE Library Lifecycle <../software/index>`. The {doc}`glossary <../glossary/index>` defines every term used here.

(qs-first-browser-examples)=

## Explore and Use CE

Choose the route that matches what you want to do now.

::::{grid} 1 1 2 3
:gutter: 3
:class-container: ce-grid

:::{grid-item-card} Try CE without installation
:link: explore-ce-without-coding
:link-type: ref
:class-card: ce-card ce-ic-flask ce-t-teal

Explore what CE provides through worked examples and interactive demonstrations.
:::

:::{grid-item-card} Learn to install and use CE
:link: learn-ce-in-python
:link-type: ref
:class-card: ce-card ce-ic-code ce-t-amber

Set up the Python library and learn its capabilities through guided, runnable tutorials.
:::

:::{grid-item-card} Adopt and integrate CE
:link: integrate-ce-workflow
:link-type: ref
:class-card: ce-card ce-ic-cube

Bring CE into an existing or new machine-learning workflow.
:::

::::

:::{div} ce-tier
Entry-point tier: Tier 1.
:::
