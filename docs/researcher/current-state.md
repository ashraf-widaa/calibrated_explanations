# Current State

:::{div} ce-lead
This page separates what the library supports today from what is experimental, scientifically open or only planned. It describes the position on 1 January 2027.
:::

| Version | Status |
|---|---|
| 1.1.2 | Documented on these pages |
| 1.1.3 | Latest stable release (12 December 2026) |
| Development version | On the `main` branch, not released |

## Released functionality

| Area | Supported |
|---|---|
| Prediction modes | Binary and multiclass classification, interval regression, probabilistic regression |
| Explanations | Factual and alternative explanations in every mode |
| Optional capabilities | Conditional calibration, difficulty estimation, out-of-bag calibration, guarded explanations, conjunctions, alternative filters, rejection |
| Outputs | Plots, narratives, JSON with Explanation Schema v1, saved state |
| Extension | Plugins for calibrators, explanations and plots |

{ref}`Library Overview & Capabilities <library-overview>` shows which capability applies to which mode.

## Experimental capabilities

These can change without the stability commitment of the public API:

- explanations for every class (`multi_labels_enabled=True`)
- streaming export (`to_json_stream`)
- difficulty-normalized reject scoring
- FAST explanations, which are an opt-in alternative to the standard explanations

## Open scientific questions

Some statements about CE outputs await confirmation by the CE authors. Examples are the exact validity wording for merged probabilities, the meaning of rescaled multiclass bounds, and the definitions of the alternative filters. The {ref}`list of open questions <open-author-questions>` is the authoritative record.

{doc}`Research Directions <future_work>` describes questions that need new research.

## Known software limitations

| Limitation | Alternative |
|---|---|
| `filter_features()` raised a `TypeError` in every mode when checked with 1.1.2 | Pass `features_to_ignore` to the explanation call |
| Interval regression does not support rejection without a threshold | Use probabilistic regression, or a rule based on the interval |
| Names of DataFrame columns are not adopted at calibration | Pass `feature_names` to `calibrate()` |
| Saved state does not include the model | Store the fitted model separately |

Current reports are in the [issue tracker](https://github.com/Moffran/calibrated_explanations/issues).

## Planned work

Planned engineering work is not listed here, because it changes and is not a commitment. The {doc}`Roadmap <../ROADMAP>` explains where it is tracked.
