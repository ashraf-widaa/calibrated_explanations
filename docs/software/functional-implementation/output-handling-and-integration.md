# Output Handling and Integration Interfaces

```{ce-stages} 6
```

:::{div} ce-lead
Results often leave the Python session in which they were created. This stage covers what each output contains, how to write it, and what you need to restore it.
:::

:::{div} ce-facts
| At a glance | |
|---|---|
| Purpose | Pass results to other programs and keep the calibrated state for later use |
| Requires | Prediction arrays, an explanation collection or a calibrated wrapper |
| Main interfaces | `to_json()`, `from_json()`, `save_state()`, `load_state()` |
| Result | JSON that follows Explanation Schema v1, or a saved state directory |
| Applies to | All modes |
:::

## Choose the output

```{ce-flow}
:caption: Two separate boundaries. Exported explanations are data, while saved state restores a working explainer.
core: Calibrated wrapper | model, runtime and settings
output: Arrays | predictions and ranges || output: Explanation collection | rules for each instance || output: Saved state | `save_state()`
support: Your application | uses the arrays directly || support: JSON payload | `to_json()`, Schema v1 || support: `load_state()` | needs the same fitted model
```

| You need to | Use | You can restore |
|---|---|---|
| Use predictions in the same program | Prediction arrays | Nothing needs restoring |
| Store or send explanations | `to_json()` | Readable explanations, without a model |
| Explain new instances later | `save_state()` | A working calibrated wrapper |
| Show results to people | `plot()` or `to_narrative()` | Nothing. These are final outputs. |

## Structured export with Explanation Schema v1

Other applications need a stable format. `to_json()` returns a dictionary that follows a versioned schema, so a consumer can validate it.

:::::{dropdown} Setup for the cells on this page
```python
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

from calibrated_explanations import WrapCalibratedExplainer

data = load_breast_cancer()
X_rest, X_test, y_rest, y_test = train_test_split(
    data.data, data.target, test_size=100, stratify=data.target, random_state=42
)
X_proper, X_cal, y_proper, y_cal = train_test_split(
    X_rest, y_rest, test_size=150, stratify=y_rest, random_state=42
)

explainer = WrapCalibratedExplainer(RandomForestClassifier(random_state=42))
explainer.fit(X_proper, y_proper)
explainer.calibrate(
    X_cal,
    y_cal,
    feature_names=data.feature_names,
    class_labels={0: "malignant", 1: "benign"},
)

factual = explainer.explain_factual(X_test[:3])
```
:::::

::::{div} ce-cell
```python
from calibrated_explanations.explanations import CalibratedExplanations

payload = factual.to_json()
print("schema version:", payload["schema_version"])
print("sections:      ", list(payload))
print("one record:    ", list(payload["explanations"][0]))

restored = CalibratedExplanations.from_json(payload)
print("restored as:   ", type(restored).__name__)
```
```text
schema version: 1.0.0
sections:       ['collection', 'explanations', 'schema_version']
one record:     ['task', 'index', 'explanation_type', 'prediction', 'rules', 'provenance', 'metadata', 'schema_version']
restored as:    ExportedExplanationCollection
```
::::

The restored object can be read and exported again. It has no model and no calibration data, so it cannot predict, plot or explain anything new.

To write the payload to a file, use `json.dump(payload, file, default=str)`. {doc}`Explanation Schema v1 <../../schema_v1>` defines every field, and {doc}`Consume CE output from an application <../../integrate/consume-output>` shows the receiving side.

## State persistence

`save_state()` stores the calibrated state in a directory of JSON files with checksums. It never stores the model, because restoring a pickled model can execute arbitrary code.

::::{div} ce-cell
```python
import tempfile
from pathlib import Path

import numpy as np

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "ce-state"
    explainer.save_state(path)
    print("files:", sorted(file.name for file in path.iterdir()))

    reloaded = WrapCalibratedExplainer.load_state(path, learner=explainer.learner)

same = np.allclose(reloaded.predict_proba(X_test), explainer.predict_proba(X_test))
print("same predictions after loading:", same)
```
```text
files: ['calibrator_primitive.json', 'explainer_state.json', 'manifest.json']
same predictions after loading: True
```
::::

To restore the state you must supply:

- the **same fitted model**, through `learner=`, which you store yourself
- a configured **preprocessor** or **difficulty estimator**, if you used one
- a **categorizer**, through `mc=`, or explicit `bins` if you used conditional calibration

Loading without a model raises a `ValidationError`. Record the CE version with the saved state, and test a reload before you depend on it.

## Visualization and narrative outputs

`plot()` converts an explanation into a `PlotSpec`, a description of the figure that does not depend on a plotting library. A renderer then draws it, by default with Matplotlib. Rendering runs only when you request it. See {doc}`Visualization interfaces <../../api/visualization>`.

Narratives can be returned as text, HTML, a DataFrame or dictionaries. See {doc}`Generate narratives <../../foundations/how-to/to_narrative>`.

## Optional: streaming and telemetry

- **Streaming (experimental).** `to_json_stream(chunk_size=256, format="jsonl")` yields JSON in parts, so a large collection does not have to be held in memory as one payload.
- **Telemetry.** `explainer.runtime_telemetry` shows which calibrator, explanation plugin and plot style produced the latest result. Diagnostic mode is opt-in. See {doc}`Configure telemetry <../../foundations/how-to/configure_telemetry>`.

## Limitations

- A JSON payload preserves reported values. It does not preserve the evidence needed to check their calibration.
- The schema version and the library version are different. Record both.
- CE provides no server, scheduler or drift monitoring. These belong to your platform.

**Related:** {doc}`operate and maintain CE <../../practitioner/operate-and-maintain>` · {doc}`data and serialization contracts <../../api/serialization>`
