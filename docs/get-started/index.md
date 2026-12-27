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

CE helps you answer three questions about a model’s predictions: Are the probabilities reliable? How uncertain is the result? What drives this particular prediction?

{ref}`Try CE in your browser <qs-first-browser-examples>` to see these ideas in an example.

<span id="why-calibrate-and-explain-predictions"></span>

## What does CE provide?

### Calibration · Are the predicted probabilities reliable?

If a model assigns a probability of about 70% to many cases, the event should occur in about 70% of those cases. **Probability calibration** aims to bring predicted probabilities into agreement with observed outcome frequencies. CE calibrates the model’s outputs using labelled data held out from training, then uses those outputs to explain individual predictions.

### Uncertainty · How much does the prediction tell us?

**Predictive uncertainty** helps you interpret a prediction beyond its point estimate. CE reports it in a form that matches your question:

- **How likely is a class or event?** CE reports an estimated probability with lower and upper bounds. For example, an estimate of 70% with bounds of 45% and 85% spans both sides of a 60% decision threshold.
- **What numerical outcome should I expect?** CE reports a prediction interval in the same units as the outcome. For example, a house value prediction of $300,000 might come with an interval of $260,000 to $350,000.

### Explanations · What drives the prediction?

**Global explanations** describe patterns across many cases, such as how a model’s average prediction varies with a feature. **Local explanations** focus on one prediction. CE provides two complementary types of local explanation:

- **Factual explanations** show how the observed feature conditions contribute to the calibrated prediction. A signed rule weight indicates the direction of each contribution and comes with uncertainty bounds.
- **Alternative explanations** show what the calibrated model predicts under a different feature condition and report the associated uncertainty.

See {doc}`Comparison with other methods <../compare>` for how CE relates to calibration, conformal prediction, and local explanation methods.

## What CE adds to a machine-learning workflow

A supervised prediction workflow fits a model on labelled training data and uses it to predict outcomes for new cases. Calibrated Explanations (CE) uses a separate, held-out labelled dataset to calibrate the model's outputs. The **wrapper** is the Python interface that connects CE to a scikit-learn-compatible model. You can fit the model through the wrapper or supply an already fitted one. CE uses the calibrated outputs to make predictions with uncertainty and generate local explanations.

```{raw} html
<figure class="ce-figure" id="qs-workflow-figure">
  <a href="../_static/figures/ce-adds-to-workflow.svg" title="Open the figure at full size">
    <picture>
      <source media="(max-width: 767px)" srcset="../_static/figures/ce-adds-to-workflow-narrow.svg" width="360" height="860">
      <img src="../_static/figures/ce-adds-to-workflow.svg" width="920" height="470" alt="Top row, supervised machine learning: training data is used to train an ML model, which becomes a fitted predictive model; given an instance (test data or a new case, features only) it returns a prediction. Bottom row, Calibrated Explanations: CE uses the same fitted model, without retraining it, together with separate labelled calibration data and the instance being explained. It returns four things: the calibrated prediction, task-specific uncertainty information (probability bounds for classification and threshold events, or a prediction interval in the target's units for interval regression), a factual explanation and alternative explanations.">
    </picture>
  </a>
  <figcaption><strong>Figure 1. What CE adds to supervised machine learning.</strong> The fitted model is used as it is; CE adds a separate labelled calibration set and returns the prediction with task-specific uncertainty, a factual explanation and alternative explanations. Use a separate labelled test set to evaluate the resulting workflow. Notice that the two kinds of uncertainty are drawn differently: probability bounds for binary and event outputs, rescaled bounds for multiclass outputs, or an interval in the target's units.</figcaption>
</figure>
```

## Supported tasks and prediction modes

The **task** is what your model predicts: a class or a numerical value. The **mode** determines the question CE answers and how to read the uncertainty it returns. A single fitted regressor can answer either regression question.

| Task | Mode | Example question | CE output |
|---|---|---|---|
| Classification | Binary | How probable is the positive class? | A calibrated class probability with bounds |
| Classification | Multiclass | How probable is each class of an Iris flower? | Calibrated class probabilities with mode-specific bounds |
| Regression | Interval | What is the predicted house value, and what range goes with it? | A numerical prediction with a conformal prediction interval in the target’s units |
| Regression | Probabilistic | How likely is the house value to be at most $300,000? | A calibrated event probability with bounds |

See {ref}`How CE Works <how-ce-works>` for the calibration method, uncertainty interpretation, and assumptions for each mode.

<span id="key-capabilities"></span>

(qs-first-browser-examples)=
## Choose how to try CE

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} Expert Hub — Inspect a prediction
:link: qs-expert-lab
:link-type: ref

Follow the Diabetes example. Read a class probability and its bounds, then compare a factual rule with an alternative for the same case.
:::

:::{grid-item-card} Decision Lab — Make a decision
:link: decision-lab-mission-control
:link-type: ref

Follow Mission Control. Use the prediction, uncertainty, and explanations to decide what you would do.
:::

::::

{ref}`Browse the examples by prediction mode <qs-path-a>` or {doc}`read a worked example without opening an app <ce-by-example>`.

### Continue in Python

{doc}`Install CE <installation>` to run a guided example. If CE and its plotting extra (`viz`) are already installed, {ref}`skip to the Python tutorial imports <first-python-imports>`.

### Read a first result

Follow {doc}`CE by Example <ce-by-example>` to read all three outputs for one prediction. Then use the {ref}`first-result checklist <first-result-interpretation-checklist>` to identify the output, its uncertainty, and what the alternative changes.

## Further reading

- Use the {doc}`Quick API <quick_api>` for common calls or the {doc}`60-second workflow guide <ce-tasks-and-modes>` to choose a task and mode.

<span id="how-ce-relates-to-other-methods"></span>

- {doc}`CE in Practice <../sections/in-practice>` for task tutorials and applying CE to your own data. Explore {doc}`conditional (Mondrian) calibration <../foundations/how-to/conditional_calibration>` for predefined groups and {doc}`ensured alternatives <../practitioner/playbooks/ensured-explanations>` for filtering alternative rules.
- {ref}`How CE Works <how-ce-works>` for prediction modes, calibration methods, and assumptions.
- {doc}`Integrate CE with scikit-learn pipelines <../foundations/how-to/integrate_with_pipelines>` and use the {doc}`Task API Comparison <../practitioner/task_api_comparison>` to choose an interface.

```{toctree}
:hidden:
:maxdepth: 2

Try CE in your browser <try-in-browser>
Install CE <installation>
Classification quickstart <quickstart_classification>
Regression quickstart <quickstart_regression>
Guarded explanations <quickstart_guarded>
Troubleshooting <troubleshooting>
```
