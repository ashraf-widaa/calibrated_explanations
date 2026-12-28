# Install CE

<span id="installation"></span>

Set up CE for the Python walkthrough and check that it imports successfully. If CE and the `viz` extra are already installed, {ref}`start at the tutorial imports <first-python-imports>`.

Calibrated Explanations is published on PyPI and conda-forge. Install the base
package first, then add extras that unlock plotting, notebook examples, or
contributor tooling.

Calibrated Explanations requires Python 3.10 or later and is tested on
Python 3.10 to 3.13.

## PyPI

Create a virtual environment so that CE and its dependencies stay separate from other
projects, then install CE with the `viz` extra, which adds the plots.

**macOS and Linux:**

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install "calibrated-explanations[viz]==1.1.3"
```

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install "calibrated-explanations[viz]==1.1.3"
```

{ref}`Verify the installation and continue <verify-ce-installation>`.
For the exact direct dependency versions reported by Reviewer 1, see
{ref}`the optional reviewer classification environment <reviewer-classification-environment>`.

### Base package and optional extras

```bash
pip install calibrated-explanations==1.1.3
```

Extras are opt-in so you only pull the dependencies you need:

| Extra | Purpose | Install command |
| ----- | ------- | --------------- |
| `viz` | Matplotlib-based plotting and PlotSpec adapters. | `pip install "calibrated-explanations[viz]==1.1.3"` |
| `narrative` | PyYAML for YAML narrative templates used by `to_narrative()`. | `pip install "calibrated-explanations[narrative]==1.1.3"` |
| `perf` | `cachetools` backend for the opt-in calibrator cache; without it an in-package fallback is used (see {doc}`../foundations/how-to/tune_runtime_performance`). | `pip install "calibrated-explanations[perf]==1.1.3"` |
| `notebooks` | Jupyter notebook tutorials with pinned dependencies. | `pip install "calibrated-explanations[notebooks]==1.1.3"` |
| `dev` | Full development toolchain (linters, docs, tests). | `pip install "calibrated-explanations[dev]==1.1.3"` |
| `external-plugins` | In-tree optional FAST explanation and interval dependencies. | `pip install "calibrated-explanations[external-plugins]==1.1.3"` |

The {doc}`Python tutorials <../tutorials/index>` draw explanation plots, so
install the `viz` extra before running them; without Matplotlib, CE raises an
error that names this extra when a plot is requested.

Published-study environments and reproduction dependencies are maintained in
the
[Calibrated Explanations Studies](https://github.com/kristinebergs/calibrated-explanations-studies)
repository, not as a core package extra.

## conda-forge

```bash
conda install -c conda-forge calibrated-explanations
```

If you rely on extras from PyPI inside a conda environment, install the base
package via conda and then add the relevant extras with `pip`.

(verify-ce-installation)=
## Verifying your environment

```bash
python -c "import calibrated_explanations as ce, sklearn; print(ce.__version__, sklearn.__version__)"
```

This prints the installed CE and scikit-learn versions.

## Choose what to do after installation

- **Run a guided example.** Once you have verified your installation, {ref}`run your first explanation in Python <first-python-imports>` to fit a model, calibrate it, and produce both explanation types.
- **Use your own data.** Follow {doc}`Apply CE to your own data <apply-to-your-data>`. Fit or supply your model, calibrate on separate labelled rows, then pass feature rows to CE for prediction and explanation. Keep test labels for evaluation.
- **Adapt a SHAP or LIME workflow.** Use {doc}`Coming from SHAP or LIME <coming-from-shap-lime>` to map your current steps to CE and see where a labelled calibration set is needed.


<span id="optional-contributor-fast-path"></span>

## For contributors: development install

For repository development, `pip` remains the canonical fallback:

```bash
python -m pip install -e .[dev] -c constraints.txt
```

If you already use `uv`, you can install the editable development environment
with the same CI constraints:

```bash
uv pip install -e .[dev] -c constraints.txt
```

This `uv` command is optional and constraint-based. The project does not treat
`uv.lock` as an authoritative dependency lockfile.

```{toctree}
:hidden:
:maxdepth: 1

First explanation in Python <first-explanation-python>
```
