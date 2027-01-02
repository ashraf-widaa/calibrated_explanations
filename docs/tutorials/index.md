# Tutorials by Prediction Task and Mode

<span id="python-tutorials"></span>

:::{div} ce-lead
Each tutorial follows one example from data to interpreted result. Start with binary classification, even if your own problem is different: it introduces the workflow that every other mode reuses.
:::

Install CE with the `viz` extra first, because most tutorials draw plots. {doc}`Install and Set Up CE <../get-started/installation>` shows how.

## Binary classification (recommended first)

**Question:** How probable is the positive class for this case, and why?

**Start here:** {doc}`First explanation in Python <../get-started/first-explanation-python>`. It is a guided exercise in 13 steps on the Diabetes data: prepare the data, wrap the model, calibrate, predict, explain, plot and interpret. The last steps show both regression modes on house prices.

Two other examples teach the same workflow, so you do not need them as well:

- {doc}`Python walkthrough <../get-started/quickstart_walkthrough>`: breast-cancer data, with a downloadable notebook. {doc}`CE by example <../get-started/ce-by-example>` shows the same case without code.
- {doc}`Ten-minute example <../get-started/quickstart>`: the shortest runnable version.

## Multiclass classification

**Question:** How probable is each class, and why was this one predicted?

- {doc}`Classification tutorial <../get-started/quickstart_classification>` uses the Iris data and explains how to read bounds for several classes.
- [Glass notebook](https://github.com/Moffran/calibrated_explanations/blob/v1.1.3/notebooks/core_demos/demo_multiclass_glass.ipynb) is a second example with six classes.

## Interval regression

**Question:** What value should I expect, and in what range?

- {doc}`Regression tutorial <../get-started/quickstart_regression>`, sections 1 to 3 and 5: prediction intervals and explanations in target units.
- {ref}`Housing example <first-python-interval-regression>`: the same mode on house prices.

## Probabilistic regression

**Question:** How probable is it that the value stays at or below a threshold?

- {doc}`Regression tutorial <../get-started/quickstart_regression>`, sections 4 and 6: threshold probabilities and alternatives for the same model.
- {ref}`Housing threshold example <try-step-6>`: the same question on house prices.

A single calibrated regressor serves both regression modes, so one tutorial covers them.

## Versions and outputs

These pages document CE 1.1.3. The outputs shown were first verified with CE 1.0.2 and a 1.1.0 development version. The examples were run again with CE 1.1.3 on 2 January 2027 and printed the same results as with 1.1.2. Follow the version note on each tutorial when you compare results, because other versions can give different numbers.

The repository contains further [notebooks](https://github.com/Moffran/calibrated_explanations/tree/v1.1.3/notebooks). Read the Docs displays recorded outputs and does not run code. To execute a notebook, download it.

## After a tutorial

1. {doc}`Interpret the result <../foundations/how-to/interpret_explanations>` with the checklist for plots and rule tables.
2. {doc}`Explore optional capabilities <optional-capabilities>` if the core workflow does not cover your need.
3. {doc}`Integrate CE <../practitioner/integrate-ce>` with your own model and data.

```{toctree}
:hidden:
:maxdepth: 1

Binary: First Explanation in Python <../get-started/first-explanation-python>
Binary: Python Walkthrough <../get-started/quickstart_walkthrough>
Binary: Ten-Minute Example <../get-started/quickstart>
Multiclass: Classification Tutorial <../get-started/quickstart_classification>
Interval and Probabilistic: Regression Tutorial <../get-started/quickstart_regression>
```
