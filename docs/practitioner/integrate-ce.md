# Integrate CE with Your Models, Data and Applications

:::{div} ce-lead
This guide takes you from a model and data you already have to evaluated CE output in your own application. Each step states what to do, what to check and where the detailed instructions are.
:::

```{ce-flow}
:caption: The integration route. Evaluation comes before you pass results to an application.
data: 1 · Check | model, data, question
data: 2 · Divide and prepare | three data sets
core: 3 · Wrap and calibrate
core: 4 · Predict || core: 4 · Explain
data: 5 · Evaluate | independent test data
output: 6 · Connect | plots, JSON, application
```

## 1. Check compatibility

| Requirement | How to check |
|---|---|
| You predict a class or a number for each case | Choose the mode in {doc}`Tasks, modes and capabilities <../get-started/ce-tasks-and-modes>` |
| The model has `predict`, and `predict_proba` for classification | Call the method on a few rows |
| The model accepts a NumPy array in training column order | `model.predict(X[:3].to_numpy())` runs without an error |
| You have labelled cases that the model has not seen | Compare identifiers with the training data |

If the last check fails, reserve new labelled data or retrain the model on a smaller training set. {doc}`Apply CE: the practical workflow <../get-started/apply-overview>` helps you plan this before you write code.

## 2. Divide and prepare the data

Divide the data into a proper training set, a calibration set and a test set. Do this before you fit any preprocessing. Then fit the preprocessing on the proper training set only.

If your preprocessing is part of a pipeline, test whether the pipeline accepts arrays. Pipelines that select columns by name usually do not. {doc}`Integrate with scikit-learn pipelines <../foundations/how-to/integrate_with_pipelines>` shows the test and two solutions.

## 3. Wrap and calibrate

```python
from calibrated_explanations import WrapCalibratedExplainer

explainer = WrapCalibratedExplainer(fitted_model)
explainer.calibrate(X_cal, y_cal, feature_names=feature_names)
```

If the model is not trained yet, call `explainer.fit(X_proper, y_proper)` first. {doc}`Apply CE to your own data <../get-started/apply-to-your-data>` provides complete code, including categorical features.

## 4. Predict and explain

```python
probability, (low, high) = explainer.predict_proba(X_new, uq_interval=True)
factual = explainer.explain_factual(X_new)
alternatives = explainer.explore_alternatives(X_new)
```

Request only what you need. A prediction does not require an explanation, and explanations need more computation. For regression, use `predict`, or pass the same `threshold` to every call.

## 5. Evaluate on independent data

Check the results on the test set before anyone relies on them:

- **Probabilities:** calibration and Brier score.
- **Intervals:** the share of outcomes that fall inside, compared with the nominal level.
- **Groups:** the same checks for each important subgroup.

{doc}`Evaluate CE on your own data <evaluate_ce>` contains the code. One test set is limited evidence, so repeat the check across several splits when you can.

## 6. Connect to your application

| Your application needs | Use | Guide |
|---|---|---|
| Numbers in the same process | The returned arrays | {doc}`Prediction <../software/functional-implementation/prediction>` |
| Explanations in another program | `to_json()` | {doc}`Consume CE output <../integrate/consume-output>` |
| Files for analysis | JSON or a table | {doc}`Export explanations <../foundations/how-to/export_explanations>` |
| A figure for a person | `plot()` | {doc}`Interpret results <../foundations/how-to/interpret_explanations>` |
| A short text | `to_narrative()` | {doc}`Generate narratives <../foundations/how-to/to_narrative>` |
| The explainer in another process | `save_state()` | {doc}`Operate and Maintain CE <operate-and-maintain>` |

Show the range together with the prediction, and name the quantity it refers to. A decision rule, such as a cutoff, belongs to your application.

**Next:** {doc}`Operate and Maintain CE <operate-and-maintain>`.

```{toctree}
:hidden:
:maxdepth: 1

Plan the Practical Workflow <../get-started/apply-overview>
Apply CE to Your Own Data <../get-started/apply-to-your-data>
Scikit-learn Pipelines <../foundations/how-to/integrate_with_pipelines>
Consume CE Output <../integrate/consume-output>
```
