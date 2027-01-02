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

<span id="why-calibrate-and-explain-predictions"></span><span id="what-does-ce-provide"></span><span id="calibration-is-the-probability-reliable"></span><span id="uncertainty-how-much-does-the-prediction-tell-us"></span><span id="explanations-what-drives-this-prediction"></span>

## What CE adds to a machine-learning workflow

Suppose a model reports a 90% probability that a customer will leave. Is that number reliable, how uncertain is it, and what drives it? A conventional workflow trains a model and returns the prediction. CE keeps that model and adds what you need to answer these questions.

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

| Your question | What CE adds | What you get |
|---|---|---|
| Is the prediction reliable? | **Calibration.** Labelled cases that the model has not seen show how its outputs relate to real outcomes. {doc}`How calibration works <../foundations/concepts/calibration_methods>` | A calibrated probability or value |
| How uncertain is it? | **A range.** Its meaning depends on the question you ask. {doc}`What each range means <../foundations/concepts/calibrated_interval_semantics>` | For example, 0.70 with bounds 0.45 and 0.85 |
| What drives it? | **Factual explanations.** They list conditions that hold for the instance, each with a signed weight. {ref}`How explanations are built <ce-explanation-methodology>` | For example, `income > 40,000` raises the probability |
| What if something were different? | **Alternative explanations.** They show what the model would predict under another condition. {doc}`About alternatives <../foundations/concepts/alternatives>` | For example, the prediction if `income < 40,000` |

The numbers are illustrations, not CE output. Explanations describe how the model responds. They do not show that changing a feature would change the real outcome. Calibration is also {ref}`not the same as accuracy <calibration-vs-accuracy>`.

<span id="two-ways-to-prepare-the-model"></span>

### What you need

- **A model.** CE wraps a model that is already trained, without retraining it. It can also pass your training data to a model that is not trained yet.
- **Three separate data sets.** The proper training set fits the model, the calibration set is used by CE, and the test set checks the result. You are responsible for keeping them apart.

After calibration, you request a prediction, a factual explanation or alternative explanations. None of them requires another one first.

<span id="supported-tasks-and-prediction-modes"></span>

### Prediction tasks and modes

The task is what your model predicts: a class or a number. The mode is the question you ask about it.

| Task | Mode | Example question | What CE returns |
|---|---|---|---|
| Classification | Binary | How probable is the positive class? | A probability with bounds |
| Classification | Multiclass | How probable is each iris species? | A probability with bounds for each class |
| Regression | Interval | What value should I expect, and in what range? | A value with a prediction interval |
| Regression | Probabilistic | How probable is a value of at most 150? | An event probability with bounds |

The guarantees differ between modes, so read the range for the mode you use.

<span id="core-and-optional-operations"></span><span id="core-and-optional-capabilities"></span>

Calibration, calibrated prediction and the two kinds of explanation are the core of CE. {doc}`Optional capabilities <../tutorials/optional-capabilities>` extend single steps, for example with calibration by group or rejection of uncertain cases. The {doc}`glossary <../glossary/index>` defines the terms used here.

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
