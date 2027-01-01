(functional-implementation)=
# Functional Implementation

:::{div} ce-lead
Six stages describe how CE produces a result. Each page explains what the stage computes, how the software does it, which public interface you call and what the returned values mean.
:::

```{ce-stages}
```

```{ce-flow}
:caption: The lifecycle as software state. Prediction and explanation both start from the calibrated runtime, and neither requires the other.
model: 1 · Prepare | a fitted model inside the wrapper
core: 2 · Calibrate | the wrapper gains a calibrated runtime
core: 3 · Predict | calibrated output and uncertainty || core: 4 · Explain | factual or alternative rules
support: 5 · Inspect | read, refine and present
output: 6 · Hand over | arrays, JSON or saved state
```

| Stage | It answers | You end with |
|---|---|---|
| {doc}`1 · Model and Data Preparation <model-and-data-preparation>` | Is my model usable, and is my data divided correctly? | A wrapper around a fitted model |
| {doc}`2 · Calibration <calibration>` | How do model outputs relate to known outcomes? | A calibrated runtime |
| {doc}`3 · Prediction <prediction>` | What does the calibrated model predict, and how uncertain is it? | Arrays of predictions and ranges |
| {doc}`4 · Explanation <explanation>` | Which conditions drive the prediction, and what would change it? | A collection of explanations |
| {doc}`5 · Result Inspection and Refinement <result-inspection-and-refinement>` | How do I read, combine, filter and present the rules? | Rules, plots and narratives |
| {doc}`6 · Output Handling and Integration Interfaces <output-handling-and-integration>` | How do other programs use the result, and how do I keep the state? | JSON payloads and saved state |

## About the examples

The code cells on these pages use small data sets that ship with scikit-learn, so you can run them without a download. The outputs were produced by executing the cells with CE 1.1.2 and scikit-learn 1.10.0 on 1 January 2027. Other versions can give different numbers.

Each page repeats the short setup it needs. For complete guided workflows, use the {doc}`tutorials <../../tutorials/index>`.

```{toctree}
:hidden:
:maxdepth: 1

1 · Model and Data Preparation <model-and-data-preparation>
2 · Calibration <calibration>
3 · Prediction <prediction>
4 · Explanation <explanation>
5 · Result Inspection and Refinement <result-inspection-and-refinement>
6 · Output Handling and Integration Interfaces <output-handling-and-integration>
```
