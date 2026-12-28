# Try CE in your browser

<span id="get-started-with-calibrated-explanations"></span>

<span id="get-started"></span>

<span id="quick-start-understand-calibrated-explanations-and-create-your-first-explanation"></span>

<span id="where-ce-fits"></span>

<span id="quick-start-understand-explore-and-apply-ce"></span>

<span id="quick-start-understand-ce-and-create-your-first-explanation"></span>

<span id="quick-start-try-ce-in-your-browser"></span>

<span id="try-ce-in-your-browser"></span>

See how to read a calibrated prediction, a factual rule, and an alternative explanation without installing CE. Choose a worked case or an interactive example below.

(qs-path-a)=
## Choose a browser example

<span id="path-a-continue-without-installation"></span>

**First time here?** Follow the {ref}`guided Diabetes example in Expert Hub <qs-expert-lab>`. It takes you from choosing a dataset to reading a calibrated prediction, factual rules, and alternatives.

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} Expert Hub

Choose a dataset, calibrate a model, and inspect its predictions and explanations.

[Explore Expert Hub](https://calibrated-explanations-demo.ju.se/expert) · {ref}`Follow the Expert Hub examples <qs-expert-lab>`
:::

:::{grid-item-card} Decision Lab

Use a prediction and its uncertainty to make a decision in a teaching game powered by CE Enterprise, not the open-source library. Do not assume identical statistical guarantees; this distinction is under author review.

[Explore Decision Lab](https://games.grejna.ai/) · {ref}`Follow the Decision Lab examples <try-decision-lab>`
:::

::::

Prefer to follow one result without opening an app? {doc}`Read a worked example <ce-by-example>`.

When you have a result, {ref}`read the explanation plots <reading-explanation-plots>` to make sense of the prediction and rules.

### Choose a guided example by mode

| Prediction mode | Expert Hub | Decision Lab |
|---|---|---|
| Binary classification | {ref}`Diabetes: probability of the positive class <qs-expert-lab>` | {ref}`Mission Control: assess a rover mission <decision-lab-mission-control>` |
| Multiclass classification | {ref}`Iris: compare class probabilities <expert-hub-iris>` | {ref}`Use the Iris companion exercise <decision-lab-multiclass>` |
| Interval regression | {ref}`California Housing: predict a value and interval <expert-hub-housing>` | {ref}`Precision Works: FORECAST <decision-lab-precision-works>` |
| Probabilistic regression | {ref}`California Housing: ask a threshold question <expert-hub-housing>` | {ref}`Precision Works: LIMIT <decision-lab-precision-works>` |

<span id="expert-hub-one-classification-and-one-regression-example-side-by-side"></span>

<span id="experiment-with-ce-outputs-expert-lab"></span>

(qs-expert-lab)=
## Expert Hub guided examples

### Binary classification with Diabetes

<span id="option-1-expert-hub-explore-the-ce-workflow"></span>

The [Expert Hub](https://calibrated-explanations-demo.ju.se/expert) lets you inspect and
experiment with the CE engine. Its primary example is **binary classification** on the
Pima Indians Diabetes data. The application is under active development; the labels below
were checked on 19 November 2026.

1. **Open the application and select a dataset.** Open the
   [Expert Hub](https://calibrated-explanations-demo.ju.se/expert). Under
   **Quick Start — Demo Datasets**, choose **Diabetes (Binary Classification)**. The card
   names the **task** (*classification*). Keep the default split: 20 % test, 33 %
   calibration, 47 % training.

```{raw} html
<figure class="ce-figure ce-shot-figure" id="qs-screenshot-1">
  <div class="ce-shot"><a href="../_static/screenshots/eh-project.png" title="Open the screenshot at full size"><img src="../_static/screenshots/eh-project.png" width="1116" height="720" alt="Expert Hub Project Setup page. Under Quick Start, Demo Datasets, three cards: Diabetes (Binary Classification), Iris (Multiclass Classification) and California Housing (Regression), each labelled with its task. Below, sliders show test set size 20 percent and calibration data 33 percent of all data, with proper training 47 percent."></a><span class="ce-mark" style="left:3%;top:46%" aria-hidden="true">1</span><span class="ce-mark" style="left:51%;top:78%" aria-hidden="true">2</span></div>
  <figcaption><strong>Screenshot 1.</strong> Expert Hub, Project Setup.<ol class="ce-shot-key"><li>The three demo datasets; each card names its task (classification or regression).</li><li>The split: test set and calibration data. The rest is used for training.</li></ol><span class="ce-shot-date">Real screenshot: Expert Hub, captured 19 November 2026. The application is under active development; labels may change and your numbers may differ.</span></figcaption>
</figure>
```

2. **Calibrate.** Select **Next: Prepare & Calibrate**, then **Prepare Random Forest +
   Calibrate**. A random forest is trained on the training part and CE calibrates it on
   the separate calibration part. Wait for *Calibration finished*; the project then shows
   **Calibrated**.
3. **Generate a prediction and a factual explanation.** Select **Next: Explain**, then
   click a row under **Test Set Instances**. The badge shows the predicted class and the calibrated probability of the
   positive class, with its lower and upper values. Venn–Abers is the
   probability calibration method. The positive-class probability can be shown
   even when the predicted class is negative. Each
   rule card is a condition that is true for this patient, with its weight and the
   weight's range.

```{raw} html
<figure class="ce-figure ce-shot-figure" id="qs-screenshot-2">
  <div class="ce-shot"><a href="../_static/screenshots/eh-factual.png" title="Open the screenshot at full size"><img src="../_static/screenshots/eh-factual.png" width="1116" height="1500" alt="Expert Hub Explain page for Diabetes test row 0. Badge: predicted positive, P(Y=positive) 0.7448 with lower and upper values 0.7273 and 0.7959, labelled Venn-Abers. Rule cards list eight conditions with weights and ranges, for example plas greater than 139.50 with weight plus 0.517, range 0.510 to 0.538, and skin at most 32.50 with weight minus 0.035. A rule-weights chart and a factual bar plot show the same weights."></a><span class="ce-mark" style="left:2.5%;top:7.5%" aria-hidden="true">1</span><span class="ce-mark" style="left:2.5%;top:38%" aria-hidden="true">2</span><span class="ce-mark" style="left:2.5%;top:46.6%" aria-hidden="true">3</span><span class="ce-mark" style="left:2.5%;top:71%" aria-hidden="true">4</span></div>
  <figcaption><strong>Screenshot 2.</strong> Expert Hub, factual explanation for one Diabetes test patient.<ol class="ce-shot-key"><li>The predicted class, shown alongside the positive-class probability and its Venn–Abers lower and upper values.</li><li>A condition that raises the probability (plas, the glucose test, above 139.5), with the range of its weight.</li><li>A condition that lowers it slightly.</li><li>The same weights as a plot; a range crossing zero includes both positive and negative weight values.</li></ol><span class="ce-shot-date">Real screenshot: Expert Hub, captured 19 November 2026. The application is under active development; labels may change and your numbers may differ.</span></figcaption>
</figure>
```

4. **Explore alternatives.** Open the **Alternatives** tab. Alternatives are grouped as
   **Changes prediction**, **Confirms prediction** and **Strengthens prediction**; each
   shows the probability CE would report if that condition held instead, with its range.
   *Ensured* and *Pareto frontier* are optional ways of filtering and ranking
   model alternatives. See the {doc}`glossary <../glossary/index>` for definitions.

```{raw} html
<figure class="ce-figure ce-shot-figure" id="qs-screenshot-3">
  <div class="ce-shot"><a href="../_static/screenshots/eh-alternatives.png" title="Open the screenshot at full size"><img src="../_static/screenshots/eh-alternatives.png" width="1116" height="1150" alt="Expert Hub Alternatives tab for the same patient: 13 alternatives, 10 ensured, 3 on the Pareto frontier. Under Changes prediction, plas less than 147.50 gives P 0.2719 with range 0.2487 to 0.2811, a change of minus 0.4729. Further groups: Confirms prediction and Strengthens prediction."></a><span class="ce-mark" style="left:2%;top:9.6%" aria-hidden="true">1</span><span class="ce-mark" style="left:2%;top:42.8%" aria-hidden="true">2</span><span class="ce-mark" style="left:2%;top:47.7%" aria-hidden="true">3</span></div>
  <figcaption><strong>Screenshot 3.</strong> Expert Hub, alternative explanations for the same patient.<ol class="ce-shot-key"><li>Summary of the alternatives found.</li><li>Alternatives that would change the predicted class.</li><li>One alternative: the probability CE would report under that condition, its range and the change.</li></ol><span class="ce-shot-date">Real screenshot: Expert Hub, captured 19 November 2026. The application is under active development; labels may change and your numbers may differ.</span></figcaption>
</figure>
```

5. **Interpret.** Notice that some rules have a narrow range and others a wide one; that
   a rule whose range crosses zero includes both positive and negative weight values; and that an alternative can
   change the predicted class. An alternative describes how the model responds, not what
   would happen to the patient. See {ref}`Read explanation plots <reading-explanation-plots>` for help reading the outputs.

**Read the captured result.** Screenshot 2 reports a positive-class probability
of 0.7448 with lower and upper values 0.7273 and 0.7959. The rule
`plas > 139.50` has weight +0.517 (range 0.510 to 0.538), while
`skin <= 32.50` has weight −0.035. In screenshot 3, the alternative
`plas < 147.50` reports probability 0.2719 (0.2487 to 0.2811), a change of
−0.4729. These are captured example values, not results from a new run.

The Expert Hub uses its own copies of the data, with short feature names such as `plas`
(plasma glucose), `skin` (skin-fold thickness) and `MedInc` (median income).
Its numbers are not meant to match those in the
{doc}`Python walkthrough <first-explanation-python>`.

(expert-hub-housing)=
### Interval and probabilistic regression with California Housing
**Interval regression.** Select **Project**, choose **California Housing (Regression)**
and repeat steps 2–3. The badge now shows a predicted value with its interval, labelled
*90% Conformal Interval · Conformal (CPS)*. **Units:** the target `MedHouseVal` is in
units of **$100,000**, so 0.517 means about $51,700.

```{raw} html
<figure class="ce-figure ce-shot-figure" id="qs-screenshot-4">
  <div class="ce-shot"><a href="../_static/screenshots/eh-interval.png" title="Open the screenshot at full size"><img src="../_static/screenshots/eh-interval.png" width="1116" height="920" alt="Expert Hub, California Housing test row 0, interval regression. Badge: predicted value 0.5170 with interval 0.3087 to 0.7948, labelled 90% Conformal Interval and Conformal (CPS). Rule cards in target units, for example MedInc at most 4.07 with weight minus 1.333, range minus 2.761 to minus 0.263; rules whose range crosses zero are highlighted in yellow."></a><span class="ce-mark" style="left:2%;top:6.3%" aria-hidden="true">1</span><span class="ce-mark" style="left:2%;top:47.8%" aria-hidden="true">2</span><span class="ce-mark" style="left:2%;top:55.8%" aria-hidden="true">3</span></div>
  <figcaption><strong>Screenshot 4.</strong> Expert Hub, interval regression for one California district. Values are in units of $100,000.<ol class="ce-shot-key"><li>The predicted value and its prediction interval, in the target&#x27;s units ($100,000).</li><li>A rule with a range entirely below 0: it lowers the predicted value.</li><li>A highlighted rule: its range crosses 0, so its direction is uncertain.</li></ol><span class="ce-shot-date">Real screenshot: Expert Hub, captured 19 November 2026. The application is under active development; labels may change and your numbers may differ.</span></figcaption>
</figure>
```

**Probabilistic regression.** On **Explain**, switch on **Use Threshold (probabilistic
regression)** and type the threshold in the target's units: for $300,000 type **3**, not
300000 (the box's placeholder, *e.g. 250000*, does not match this dataset's units). Then
click a row. The badge now shows `P(Y ≤ 3)`, the probability that the value is at most
$300,000, with lower and upper values.

```{raw} html
<figure class="ce-figure ce-shot-figure" id="qs-screenshot-5">
  <div class="ce-shot"><a href="../_static/screenshots/eh-threshold.png" title="Open the screenshot at full size"><img src="../_static/screenshots/eh-threshold.png" width="1116" height="660" alt="Expert Hub, California Housing test row 0 with Use Threshold switched on and threshold 3. Badge: P(Y at most 3) 0.9986 with lower and upper values 0.9986 and 1.0000. Next to it the application shows the label 90% Conformal Interval, outlined in red because it is incorrect for this output. Rule cards with weights in probability points."></a><span class="ce-mark" style="left:2%;top:15.5%" aria-hidden="true">1</span><span class="ce-mark" style="left:2%;top:74.5%" aria-hidden="true">2</span><span class="ce-markbox" style="left:33.8%;top:12.6%;width:12.8%;height:5.6%" aria-hidden="true"></span></div>
  <figcaption><strong>Screenshot 5.</strong> Expert Hub, probabilistic regression: the probability that the value is at most $300,000.<ol class="ce-shot-key"><li>The event probability P(Y ≤ 3) with its lower and upper values: a probability, not a house value.</li><li>Rules with weights in probability points towards the event.</li></ol><p>Outlined in red: the application labels this output “90% Conformal Interval”. That label is incorrect for this output: it is a range for an event probability, not a prediction interval.</p><span class="ce-shot-date">Real screenshot: Expert Hub, captured 19 November 2026. The application is under active development; labels may change and your numbers may differ.</span></figcaption>
</figure>
```

(expert-hub-iris)=
### Multiclass classification with Iris

1. In **Project**, choose **Iris (Multiclass Classification)** from the demo datasets.
2. Follow the same preparation and calibration steps as in the Diabetes example, then choose a test instance on **Explain**.
3. Compare the calibrated probabilities for the Iris species. Identify which class an explanation refers to before reading the signs of its factual weights or comparing alternative rules.
4. Use the {doc}`mode-specific uncertainty guide <../foundations/concepts/calibrated_interval_semantics>` to interpret the multiclass bounds.

<span id="decision-lab-decide-then-reconsider"></span>

<span id="follow-a-guided-scenario-decision-lab"></span><span id="scenario-mission-control"></span><span id="scenario-port-authority"></span>

(try-decision-lab)=
## Decision Lab guided examples

The [Decision Lab](https://games.grejna.ai/) is a set of teaching games by Grejna in which
you make decisions with the help of a calibrated assistant. The primary route is a guided
**classification** exercise in Mission Control; Precision Works is the **regression**
option.

```{admonition} The Decision Lab is not the open-source library
:class: note

The games' assessments come from the **Calibrated Explanations Enterprise (CE-E)**
service, not from the open-source library documented here. Do not assume that their
outputs have the same properties or guarantees as the open-source CE outputs described in
these pages. They are teaching games: their predictions and explanations are not
real-world guarantees. *This wording awaits confirmation by the CE authors.*
```

(decision-lab-mission-control)=
### Binary classification with Mission Control

In lesson 4, you operate rovers. A mission that
succeeds pays 1,000 cr; a failed launch costs 2,000 cr; holding back a mission that would
have worked costs 250 cr.

1. **Open the lesson.** Open
   [lesson 4, *Explanations and alternatives need interpretation*](https://games.grejna.ai/learn/explanations-alternatives)
   and select **Open guided exercise** (*WHY? What is it resting on?*). Guided practice
   does not use any campaign capital.
2. **Understand the decision.** Read **MISSION FILE**: battery, terrain difficulty, storm
   risk, visibility, comms quality and route length.
3. **Inspect the prediction and its uncertainty.** Under **ASSISTANT ASSESSMENT**, read
   the **RECOMMENDATION**, the **CHANCE OF SUCCESS** (a calibrated probability) and
   **COULD BE ANYWHERE IN** (its range).
4. **Explore WHY?.** Select **WHY?**. Each bar shows how much a condition moves the chance
   of success; the outlined box is that reason's own range. Green pushes towards GO, red
   towards STOP.

```{raw} html
<figure class="ce-figure ce-shot-figure" id="qs-screenshot-6">
  <div class="ce-shot"><a href="../_static/screenshots/dl-mc-why.png" title="Open the screenshot at full size"><img src="../_static/screenshots/dl-mc-why.png" width="1160" height="860" alt="Mission Control guided exercise, level 4. Mission file with battery, terrain difficulty, storm risk, visibility, comms quality and route length. Assistant assessment: recommendation GO, chance of success 92 percent, could be anywhere in 92 to 95 percent. WHY panel: reasons such as comms quality 81 percent, plus 36 points with range plus 34 to plus 37, and storm risk 43 out of 100, minus 5 points."></a><span class="ce-mark" style="left:64.5%;top:12.8%" aria-hidden="true">1</span><span class="ce-mark" style="left:48%;top:22%" aria-hidden="true">2</span><span class="ce-mark" style="left:2%;top:50.7%" aria-hidden="true">3</span><span class="ce-mark" style="left:2%;top:74%" aria-hidden="true">4</span></div>
  <figcaption><strong>Screenshot 6.</strong> Decision Lab, Mission Control: assessment and WHY? for one mission.<ol class="ce-shot-key"><li>The chance of success: a calibrated probability.</li><li>Its range (“could be anywhere in”).</li><li>The strongest reason for the recommendation, with its own range.</li><li>A reason that pushes towards STOP.</li></ol><span class="ce-shot-date">Real screenshot: Decision Lab, Mission Control guided exercise, captured 19 November 2026. Each session shows different missions.</span></figcaption>
</figure>
```

5. **Decide.** Choose **GO** (launch the rover) or **STOP** (hold it on the pad).
6. **Review the outcome and reflect.** The outcome line shows what happened, then the next
   mission appears, often with a different recommendation and range.

```{raw} html
<figure class="ce-figure ce-shot-figure" id="qs-screenshot-7">
  <div class="ce-shot"><a href="../_static/screenshots/dl-mc-feedback.png" title="Open the screenshot at full size"><img src="../_static/screenshots/dl-mc-feedback.png" width="1366" height="340" alt="Mission Control after choosing GO: mission 1 launched, mission completed, plus 1,000 credits. The next mission shows recommendation STOP, chance of success 33 percent, could be anywhere in 32 to 34 percent."></a><span class="ce-mark" style="left:5.5%;top:23%" aria-hidden="true">1</span><span class="ce-mark" style="left:48%;top:61.8%" aria-hidden="true">2</span><span class="ce-mark" style="left:48%;top:85.6%" aria-hidden="true">3</span></div>
  <figcaption><strong>Screenshot 7.</strong> Decision Lab, Mission Control: the outcome of a decision and the next mission.<ol class="ce-shot-key"><li>The outcome of your decision.</li><li>The next mission&#x27;s recommendation and chance of success.</li><li>Its range.</li></ol><span class="ce-shot-date">Real screenshot: Decision Lab, Mission Control guided exercise, captured 19 November 2026. Each session shows different missions.</span></figcaption>
</figure>
```

```{dropdown} Reflect on your decision
- Would you have made the same call at both ends of the range?
- Which reason would most change your mind if its range crossed zero?
- What does WHY? tell you about the rover, and what does it only tell you about the
  model?
```

(decision-lab-precision-works)=
### Interval and probabilistic regression with Precision Works
Open [Precision Works](https://games.grejna.ai/games/precision-works) and select
**Enter factory**. You run a heat-treatment cell; the target is the batch mean hardness
in HRC. Each customer order asks a different regression question:

- **FORECAST** — *Where will hardness land?* A value with a prediction interval
  (interval regression).
- **LIMIT** — *Will it reach the minimum?* The probability that the batch mean
  **exceeds** 58 HRC, `P(Y > 58)`: an upper-tail event (probabilistic regression). The
  Expert Hub and the open-source library report the lower tail, `P(Y ≤ t)`, instead.
- **TOLERANCE** — *Will it stay within spec?* The probability that the batch mean lies
  within a band.

Choose an order, select **Assess recipe**, then **Why?** and **What could we change?**.
Adjust the recipe and reassess before you **Run batch**.

```{raw} html
<figure class="ce-figure ce-shot-figure" id="qs-screenshot-8">
  <div class="ce-shot ce-shot--narrow"><a href="../_static/screenshots/dl-pw-forecast.png" title="Open the screenshot at full size"><img src="../_static/screenshots/dl-pw-forecast.png" width="376" height="840" alt="Precision Works process advisor for a FORECAST order: median prediction 57.2 HRC with 90 percent conformal interval 56.2 to 58.6 HRC, a note that the percentage is a long-run coverage target and not a guarantee for a particular batch, and the Why? button."></a><span class="ce-mark" style="left:45%;top:41.5%" aria-hidden="true">1</span><span class="ce-mark" style="left:32%;top:90%" aria-hidden="true">2</span></div>
  <figcaption><strong>Screenshot 8.</strong> Decision Lab, Precision Works FORECAST: a value with a prediction interval (HRC).<ol class="ce-shot-key"><li>The median prediction and its 90 % interval for the batch mean hardness.</li><li>Why? opens the factual explanation; What could we change? the alternatives.</li></ol><span class="ce-shot-date">Real screenshot: Decision Lab, Precision Works, captured 19 November 2026. Numbers depend on the recipe you choose.</span></figcaption>
</figure>
```

```{raw} html
<figure class="ce-figure ce-shot-figure" id="qs-screenshot-9">
  <div class="ce-shot ce-shot--narrow"><a href="../_static/screenshots/dl-pw-limit.png" title="Open the screenshot at full size"><img src="../_static/screenshots/dl-pw-limit.png" width="376" height="840" alt="Precision Works process advisor for a LIMIT order: estimated probability that the batch mean hardness exceeds 58 HRC is 10 percent, with Venn-Abers probability bounds 0 to 11 percent, and a note that the bounds are not a confidence interval certifying the recipe&#x27;s true pass probability."></a><span class="ce-mark" style="left:30%;top:48%" aria-hidden="true">1</span><span class="ce-mark" style="left:84%;top:52.4%" aria-hidden="true">2</span></div>
  <figcaption><strong>Screenshot 9.</strong> Decision Lab, Precision Works LIMIT: the probability of an upper-tail event, P(Y &gt; 58).<ol class="ce-shot-key"><li>The estimated probability that the batch mean exceeds 58 HRC.</li><li>Its Venn–Abers probability bounds: a range for a probability, not for the hardness.</li></ol><span class="ce-shot-date">Real screenshot: Decision Lab, Precision Works, captured 19 November 2026. Numbers depend on the recipe you choose.</span></figcaption>
</figure>
```
(decision-lab-multiclass)=
### Multiclass companion exercise

For this mode, use the {ref}`Iris example in Expert Hub <expert-hub-iris>`. After selecting a case, compare the probabilities for its candidate classes and inspect an alternative. Ask which class the alternative supports and how its bounds affect your interpretation. This companion exercise runs in Expert Hub.

<span id="run-ce-locally"></span><span id="qs-worked-cases"></span><span id="try-step-1"></span><span id="try-step-2"></span><span id="try-step-3"></span><span id="try-step-4"></span><span id="try-step-5"></span><span id="try-step-6"></span>

<span id="two-worked-cases-step-by-step"></span><span id="step-1-task-and-data"></span><span id="step-2-model-and-calibration"></span><span id="step-3-prediction-and-uncertainty"></span><span id="step-4-factual-explanation"></span><span id="step-5-one-alternative"></span><span id="step-6-the-same-district-a-threshold-question"></span><span id="try-cls-factual-figure"></span><span id="try-reg-factual-figure"></span><span id="try-cls-alternatives-figure"></span><span id="try-reg-alternatives-figure"></span><span id="try-thr-factual-figure"></span><span id="run-the-examples-in-python-practitioner-hub"></span>




<span id="quick-start-learn-the-ce-workflow-and-read-your-first-explanation"></span>
<span id="define-a-predictive-task"></span>
<span id="the-ce-workflow-fit-calibrate-predict-explain-interpret"></span>
<span id="qs-in-60-seconds"></span>
<span id="qs-predictive-task"></span>
<span id="ce-in-four-steps-train-calibrate-explain-interpret"></span>
<span id="calibrated-explanations-in-60-seconds"></span>
<span id="ce-in-60-seconds"></span>
<span id="qs-workflow-figure"></span>
<span id="task-mode-and-capability"></span>
<span id="choose-your-predictive-task-and-ce-mode"></span>
<span id="which-ce-task-am-i-doing"></span>
<span id="which-ce-mode-am-i-using"></span>
<span id="which-calibrated-explanations-mode-am-i-using"></span>
<span id="path-b-install-ce-locally"></span>
<span id="read-the-uncertainty-beside-each-output"></span>
<span id="checkpoint-and-next-action"></span>
<span id="go-deeper"></span>
<span id="understand-your-results-and-continue"></span>
<span id="your-learning-journey"></span>
<span id="your-path-through-this-section"></span>
<span id="where-should-i-go-next"></span>
<span id="next-steps"></span>
<span id="look-things-up"></span>
<span id="reference-and-further-reading"></span>
<span id="the-ce-workflow-overview"></span>
<span id="choose-your-predictive-task-and-calibrated-explanations-mode"></span>
<span id="compare-the-browser-and-python-routes"></span>
<span id="path-b-install-calibrated-explanations-locally"></span>
<span id="understand-your-results"></span>
<span id="check-yourself"></span>
<span id="where-to-go-next"></span>

(qs-python)=
(qs-workflow)=
(qs-task-mode-capability)=
(qs-choose-route)=
(qs-uncertainty)=
(qs-checkpoint)=
(quick-start-next)=
(choose-your-path)=
(before-you-start)=
## Continue after the browser example

**Next:** Keep your result open and {ref}`learn how to read the explanation plots <reading-explanation-plots>`. Start with the checklist to read the prediction, factual weights, and one alternative.

Want to run an example in Python? Open {doc}`Install CE <installation>`.

```{toctree}
:hidden:
:maxdepth: 1

Read a worked example <ce-by-example>
```
