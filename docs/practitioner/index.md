# Practitioner Hub

Choose a Python example for your task, interpret its outputs, then apply and evaluate CE on your own data. New to CE? Open {doc}`QuickStart <../get-started/overview>` for the browser and Python routes.

## 1. Install

Use {doc}`Install CE <../get-started/installation>` for supported environments and optional plotting dependencies. If CE is already installed, choose a worked example below.

## 2. Run the worked examples

| Example | What you get |
|---|---|
| {doc}`First explanation in Python <../get-started/first-explanation-python>` | Your first calibrated prediction, factual explanation, and alternatives. Continue to regression after the first-result checkpoint. |
| {doc}`Ten-minute classification example <../get-started/quickstart>` | A shorter, single classification example (breast-cancer data), in about 10 minutes |
| {doc}`Classification tutorial <../get-started/quickstart_classification>` | Binary and multiclass classification, probabilities and their ranges, factual and alternative explanations |
| {doc}`Regression tutorial <../get-started/quickstart_regression>` | Prediction intervals (interval regression) and threshold probabilities (thresholded regression) from one model |
| {doc}`Guarded explanations tutorial <../get-started/quickstart_guarded>` | Explanations restricted to typical feature values |

All tutorials are listed, with a suggested order, in
{doc}`Python tutorials <../tutorials/index>`.

<span id="core-path"></span><span id="optional-tools"></span>

After generating your first explanation, {doc}`interpret the result <../foundations/how-to/interpret_explanations>` before applying the workflow to your own data.

## 3. Apply the workflow to your own data

1. {doc}`Apply CE: the practical workflow <../get-started/apply-overview>`:
   the decisions to make before you write code.
2. {doc}`Apply CE to your own data <../get-started/apply-to-your-data>`:
   split, wrap, calibrate, explain, check and save.
3. {doc}`Evaluate CE on your own data <evaluate_ce>`: check probability calibration and empirical interval coverage on separate test data.
4. {doc}`Task API comparison <task_api_comparison>`: choose between the
   wrapper and lower-level calls.

## Recipes

| I want to… | Recipe |
|---|---|
| Generate "what if" alternatives | {doc}`../foundations/concepts/alternatives` |
| Plot an explanation and read the plot | {doc}`../foundations/how-to/plot_with_plotspec`, {doc}`../foundations/how-to/interpret_explanations` |
| Turn an explanation into text | {doc}`../foundations/how-to/to_narrative` |
| Export explanations to JSON or a table | {doc}`../foundations/how-to/export_explanations` |
| Calibrate per group | {doc}`../practitioner/playbooks/mondrian-calibration` |
| Deploy in a pipeline | {doc}`../foundations/how-to/integrate_with_pipelines` |

Every recipe is listed by goal in the {doc}`How-to guides <../foundations/how-to/index>`.
Semantics and non-guarantees are documented in
{doc}`Guarantees and limits by mode <../foundations/concepts/calibrated_interval_semantics>`.

```{toctree}
:maxdepth: 1
:hidden:

Ten-minute classification example <../get-started/quickstart>
Apply Calibrated Explanations: The Practical Workflow <../get-started/apply-overview>
Task API Comparison <task_api_comparison>
CE in Practice <../sections/in-practice>
Interpret Results <../foundations/how-to/interpret_explanations>
Apply CE to your own data <../get-started/apply-to-your-data>
```
