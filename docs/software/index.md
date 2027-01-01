# CE Library Lifecycle

<span id="software-architecture-integration"></span><span id="ce-software-integration"></span><span id="ce-library-lifecycle"></span>

Understand what the CE library provides, how its components interact, and how to use and integrate its interfaces.

## Library Overview & Capabilities

The task describes what a model predicts; the mode determines the question and output semantics; a capability is an operation available from the wrapper. Explore the lifecycle as a map of responsibilities rather than a compulsory call sequence.

```{raw} html
<div class="ce-lifecycle-preview" id="ce-lifecycle-preview">
  <label for="ce-mode"><strong>Prediction task and mode</strong></label>
  <select id="ce-mode"><option value="binary">Binary classification</option><option value="multi">Multiclass classification</option><option value="interval">Interval regression</option><option value="prob">Probabilistic regression</option></select>
  <label for="ce-model"><strong>Model preparation</strong></label>
  <select id="ce-model"><option value="fitted">Wrap an already fitted estimator</option><option value="unfitted">Fit a compatible estimator through the wrapper</option></select>
  <p id="ce-mode-result" aria-live="polite">Calibrated class probabilities and mode-specific bounds.</p>
  <p id="ce-model-result" aria-live="polite">Use the fitted model with a separate labelled calibration set.</p>
  <div class="ce-lifecycle-steps">
    <details open><summary>Model and Data Preparation</summary><p>Choose a compatible estimator; separate training, labelled calibration and evaluation data.</p><p><a href="functional-implementation.html#model-and-data-preparation">Explore implementation</a></p></details>
    <details><summary>Calibration</summary><p>Calibrate the fitted model with separate labelled data; see the task-specific mechanism.</p><p><a href="functional-implementation.html#calibration">Explore implementation</a></p></details>
    <details><summary>Prediction</summary><p>Request the appropriate calibrated prediction and uncertainty output for your mode.</p><p><a href="functional-implementation.html#prediction">Explore implementation</a></p></details>
    <details><summary>Explanation</summary><p>Request factual or alternative explanations independently of prediction after calibration.</p><p><a href="functional-implementation.html#explanation">Explore implementation</a></p></details>
    <details><summary>Result Inspection and Refinement</summary><p>Inspect results and use eligible optional filtering, guarding or conjunctions.</p><p><a href="functional-implementation.html#result-inspection-and-refinement">Explore implementation</a></p></details>
    <details><summary>Output Handling and Integration Interfaces</summary><p>Access, visualize or serialize supported results for downstream applications.</p><p><a href="functional-implementation.html#output-handling-and-integration-interfaces">Explore implementation</a></p></details>
  </div>
  <p>After calibration, prediction and explanation are independent operations. Optional capabilities depend on the task, mode and configuration.</p>
  <noscript><p>Use the lifecycle stages and the <a href="../tasks/index.html">task documentation</a> without JavaScript.</p></noscript>
</div>
<script>
(function () {
  const box = document.getElementById("ce-lifecycle-preview");
  if (!box) return;
  const mode = box.querySelector("#ce-mode"), model = box.querySelector("#ce-model");
  const modeText = {binary:"Calibrated class probabilities and binary probability bounds.",multi:"Calibrated class probabilities and mode-specific multiclass bounds; see the semantics guide.",interval:"Numerical prediction and conformal prediction interval in the target units.",prob:"Calibrated event probability and bounds for a threshold question."};
  mode.addEventListener("change", () => { box.querySelector("#ce-mode-result").textContent = modeText[mode.value]; });
  model.addEventListener("change", () => { box.querySelector("#ce-model-result").textContent = model.value === "fitted" ? "Use the fitted model with a separate labelled calibration set." : "Fit the model on training data before calibrating on separate labelled data."; });
})();
</script>
<style>
.ce-lifecycle-preview { padding:1rem; border:1px solid var(--color-background-border); border-radius:.6rem; }
.ce-lifecycle-preview label { display:block; margin:.5rem 0 .25rem; }
.ce-lifecycle-preview select { width:100%; padding:.45rem; color:var(--color-foreground-primary); background:var(--color-background-primary); border:1px solid var(--color-background-border); border-radius:.3rem; }
.ce-lifecycle-steps { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:.55rem; }
.ce-lifecycle-steps details { border:1px solid var(--color-background-border); border-radius:.4rem; padding:.7rem; }
.ce-lifecycle-steps summary { cursor:pointer; font-weight:600; }
@media(max-width:600px){.ce-lifecycle-steps{grid-template-columns:1fr}}
</style>
```

See {doc}`Tasks and capabilities <../tasks/index>` and {doc}`mode-specific semantics <../foundations/concepts/calibrated_interval_semantics>` for the detailed meanings and limits.

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} Functional Implementation
:link: functional-implementation
:link-type: doc

Explore the six lifecycle stages, core and optional operations, and public interfaces.
:::

:::{grid-item-card} Software Architecture
:link: architecture/index
:link-type: doc

Understand component responsibilities and execution paths.
:::

:::{grid-item-card} Configuration & Extensibility
:link: configuration-extensibility
:link-type: doc

Configure runtime behaviour and discover optional plugins and extension contracts.
:::

:::{grid-item-card} API Reference
:link: ../api/index
:link-type: doc

Look up classes, methods, parameters and output contracts.
:::

::::

<span id="software-foundations"></span><span id="development-integration"></span><span id="configuration-operations"></span><span id="install-and-troubleshoot"></span><span id="use-ce-with-your-model-and-calibration-data"></span><span id="integrate-with-pipelines"></span><span id="api-configuration-and-plugins"></span><span id="maintenance-support"></span>
(integrate-ce)=
<span id="integrate-calibrated-explanations"></span>
See {doc}`CE in Practice <../practitioner/index>` for integration guides and runnable examples.

(extend-ce)=
<span id="understand-and-extend-ce"></span><span id="understand-and-extend-calibrated-explanations"></span>
See {doc}`Project & Contribute <../researcher/index>` for contribution and extension development. For release compatibility, see {doc}`Software Overview & Versions <overview-versions>`.

Entry-point tier: Tier 1.

```{toctree}
:hidden:
:maxdepth: 1

Functional Implementation <functional-implementation>
Software Architecture <architecture/index>
Configuration & Extensibility <configuration-extensibility>
Software Overview & Versions <overview-versions>
```
