# Operate and Maintain CE

:::{div} ce-lead
A calibrated explainer describes one model and one population at one point in time. This guide shows how to keep it valid when models, data and versions change.
:::

## When to recalibrate

| Event | What to do |
|---|---|
| The model was retrained or replaced | Calibrate again with data that the new model has not seen |
| Preprocessing changed | Treat it as a new model: fit, then calibrate |
| New cases come from another population or period | Evaluate on recent labelled cases, and recalibrate with comparable data |
| Evaluation shows poor calibration or coverage | Find the cause first, then recalibrate |
| The CE version changed | Repeat your checks before you replace stored results |

CE does **not** monitor drift or trigger recalibration. Schedule these checks yourself, and record the date and source of each calibration set.

## Save and restore the calibrated state

```python
explainer.save_state("ce-state")

restored = WrapCalibratedExplainer.load_state("ce-state", learner=fitted_model)
```

The saved state does not contain your model. Store the model separately, and supply exactly the same fitted model when you load. {doc}`Output Handling and Integration Interfaces <../software/functional-implementation/output-handling-and-integration>` lists the other objects you may need to supply.

Keep four items together: the fitted model, the saved state, the CE version and a small set of reference inputs with their expected outputs. Run the reference inputs after every reload.

## Runtime settings

Start with the defaults. They are conservative, and caching and parallel execution are off.

1. Measure how long your workload takes.
2. Reduce work with `features_to_ignore`, and request explanations only where they are used.
3. Enable {doc}`caching or parallel execution <../foundations/how-to/tune_runtime_performance>` if you still need to, and compare the results with the baseline.

{doc}`Safe defaults for production <../foundations/how-to/safe-defaults>` lists recommended settings, and {doc}`Configuration & Extensibility <../software/configuration-extensibility>` explains precedence.

## Troubleshooting

| Symptom | Likely cause |
|---|---|
| `NotFittedError` | `fit()` or `calibrate()` has not been called |
| `ConfigurationError` about `predict_proba` | The classifier does not return probabilities |
| `DataShapeError` | One instance was passed as a one-dimensional array |
| `ValidationError` about `bins` | The explainer was calibrated by group, and the call has no group labels |
| `ValidationError` when loading state | No fitted model was supplied |

More cases are in {doc}`Troubleshooting <../get-started/troubleshooting>` and {doc}`Exceptions <../api/exceptions>`.

## Versions and upgrades

Pin the CE version in each environment, and store it with your results. Before you upgrade, read the {doc}`upgrade checklists <../upgrade/index>` and the [changelog](https://github.com/Moffran/calibrated_explanations/blob/main/CHANGELOG.md). Then repeat your evaluation and compare the reference outputs.

Some releases correct numerical results. Versions 1.1.2 and 1.1.3 both did, for out-of-bag calibration, certain threshold events and incomplete multiclass calibration data. Recalculate affected results and do not relabel them.

## Opt-in diagnostics

`explainer.runtime_telemetry` shows which implementation produced the latest result. Further diagnostics are opt-in, and CE does not transmit them by itself. See {doc}`Configure telemetry <../foundations/how-to/configure_telemetry>`.

**Related:** {doc}`Evaluate CE on your own data <evaluate_ce>` · {doc}`Versions and compatibility <../software/overview-versions>`

```{toctree}
:hidden:
:maxdepth: 1

Upgrade Guides <../upgrade/index>
Migration Guides <../migration/index>
```
