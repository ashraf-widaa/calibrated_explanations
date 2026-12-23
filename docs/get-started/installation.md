# Installation

Install CE, check that it imports, and then run {doc}`Quick Start with the CE Library <first-explanation-python>`. The tutorial uses the `viz` extra for plots.

Calibrated Explanations is published on PyPI and conda-forge. Install the base
package first, then add extras that unlock plotting, notebook examples, or
contributor tooling.

Calibrated Explanations requires Python 3.10 or later and is tested on
Python 3.10 to 3.13.

## PyPI

```bash
pip install calibrated-explanations==1.1.2
```

Extras are opt-in so you only pull the dependencies you need:

| Extra | Purpose | Install command |
| ----- | ------- | --------------- |
| `viz` | Matplotlib-based plotting and PlotSpec adapters. | `pip install "calibrated-explanations[viz]==1.1.2"` |
| `narrative` | PyYAML for YAML narrative templates used by `to_narrative()`. | `pip install "calibrated-explanations[narrative]==1.1.2"` |
| `perf` | `cachetools` backend for the opt-in calibrator cache; without it an in-package fallback is used (see {doc}`../foundations/how-to/tune_runtime_performance`). | `pip install "calibrated-explanations[perf]==1.1.2"` |
| `notebooks` | Jupyter notebook tutorials with pinned dependencies. | `pip install "calibrated-explanations[notebooks]==1.1.2"` |
| `dev` | Full development toolchain (linters, docs, tests). | `pip install "calibrated-explanations[dev]==1.1.2"` |
| `external-plugins` | In-tree optional FAST explanation and interval dependencies. | `pip install "calibrated-explanations[external-plugins]==1.1.2"` |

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

## Verifying your environment

```bash
python -c "import calibrated_explanations; print(calibrated_explanations.__version__)"
```

This prints the version selected by your package manager (`1.0.0` or later).

If you’ve installed the visualization extra, continue directly to
{ref}`Step 3: Import the libraries <first-python-imports>` in the first Python
example. The walkthrough also covers the installation steps if you need them.

After generating your first result, continue to
{doc}`Read your first explanation <../foundations/how-to/interpret_explanations>`.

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
