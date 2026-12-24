# Coming from SHAP or LIME

If you already use SHAP or LIME, you can start with the same fitted model if it is compatible with CE. SHAP and LIME can explain raw or calibrated model outputs. In CE, use a separate labelled calibration set, then request factual and alternative rules for the calibrated prediction. See {doc}`the comparison of methods <../compare>` for the differences between these outputs.

## The same steps, in Calibrated Explanations

<span id="the-same-steps-in-ce"></span>

| What you do with SHAP or LIME | In CE | What is different |
|---|---|---|
| Create an explainer from the model and background data, for example `shap.Explainer(model, background)` | Wrap a compatible fitted model with `WrapCalibratedExplainer(model)`, then call `calibrate(X_cal, y_cal)`. For an unfitted model, call `fit` first. | The calibration set is **labelled held-out data** the model has not seen. It is not a background or reference distribution. |
| Compute attributions for some rows (`shap_values`, LIME's `explain_instance`) | `factual = explainer.explain_factual(X)` | Returns a `CalibratedExplanations` collection; `factual[0].get_rules()` gives each condition with `weight`, `weight_low` and `weight_high`. |
| A waterfall or bar plot | `factual.plot()` | Bars show weight **ranges**. Weights are not additive: they do not sum to the prediction. |
| A text summary of what pushes the output up or down | `factual.to_narrative(output_format="text")` | Conditions whose weight range crosses 0 are marked as direction uncertain. |
| `model.predict_proba(X)` | `explainer.predict_proba(X, uq_interval=True)` | Returns `(proba, (low, high))`: a calibrated probability and its lower and upper values. |
| No direct equivalent | `explainer.explore_alternatives(X)` | For each condition, the calibrated prediction if the feature had a value in another range. |

## What changes in your workflow

1. **Explanations do not add up.** A SHAP explanation decomposes the model
   output into additive contributions. A CE weight compares the calibrated
   prediction with predictions under other values of one feature, so the
   weights need not sum to anything. In the {doc}`CE by example <ce-by-example>`
   case the weights sum to −0.069, while the calibrated probability is
   0.286.
2. **You need labels for the calibration data.** SHAP's background data can
   be unlabelled. CE's calibration set must be labelled and kept away from
   training.
3. **A range is part of the answer.** If a weight range crosses 0, the
   direction of that condition is not settled; report it that way.

## Try it

Start with {doc}`Install CE <installation>` or follow {doc}`Apply CE to your own data <apply-to-your-data>` if your environment is ready. Use {ref}`Read explanation plots <reading-explanation-plots>` to interpret the result, and see {doc}`Guarantees by mode <../foundations/concepts/calibrated_interval_semantics>` for the meaning of each type of bound.
