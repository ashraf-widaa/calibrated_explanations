(ce-configuration-extensibility)=
# Configuration & Extensibility

:::{div} ce-lead
CE works without configuration. When you need different defaults, faster execution or another implementation, this page shows where a setting belongs, which one takes precedence, and how to confirm what was used.
:::

## Configuration overview

Settings exist at three levels. Choose the narrowest level that solves your problem.

| Level | Typical settings | Where you set them |
|---|---|---|
| One call | Percentiles, threshold, guard, rejection | Arguments of the prediction or explanation call |
| One wrapper | Preprocessing, default percentiles, cache and parallel execution | `ExplainerConfig` or `ExplainerBuilder` |
| One process or project | Plugins, plot style, trust, telemetry | `CE_*` environment variables or `pyproject.toml` |

Configuration changes how CE runs, or which implementation it uses. It does not remove the need for separate calibration data, and it does not change what a range means.

## Configuration interfaces and precedence

### Settings for a wrapper

`ExplainerBuilder` assembles an `ExplainerConfig` step by step. The wrapper is then created from that configuration.

```python
from calibrated_explanations import WrapCalibratedExplainer
from calibrated_explanations.api.config import ExplainerBuilder

config = ExplainerBuilder(model).low_high_percentiles((10, 90)).build_config()
explainer = WrapCalibratedExplainer.from_config(config)
```

### Precedence for runtime settings

When the same runtime setting is given in several places, the highest entry wins:

```{ce-flow}
:caption: Order of precedence for settings resolved by `ConfigManager`, from highest to lowest.
core: 1 · Call-site value | an argument in your code
core: 2 · Environment | a `CE_*` variable
core: 3 · Project file | `pyproject.toml`
core: 4 · Default | supplied by the release
```

The order is applied per subsystem, and not every setting exists at every level. Three points are easily missed:

- Some settings, such as `CE_CACHE` and `CE_PARALLEL`, have no `pyproject.toml` equivalent. For parallel workers, `CE_PARALLEL` takes precedence over the `ExplainerConfig` field.
- `ConfigManager` reads the environment and the project file **once**. Later changes to environment variables have no effect on an existing process configuration.
- `pyproject.toml` is found in the **current working directory** of the process.

{doc}`Configure runtime behaviour <../foundations/how-to/configure_runtime>` lists every variable and project key.

## Runtime and performance controls

Performance features are off by default, and they must not change calibrated results. Measure your workload before you enable them.

| Control | What it does | Consider it when | Guide |
|---|---|---|---|
| Cache | Reuses repeated calibrator evaluations | The same instances or values recur | {doc}`Tune runtime performance <../foundations/how-to/tune_runtime_performance>` |
| Parallel execution | Divides a batch of instances between workers | You explain many instances in one call | {doc}`Parallel execution playbook <../practitioner/advanced/parallel_execution_playbook>` |
| Feature filtering | Creates rules for fewer features | The data has many features | {doc}`Performance tuning <../practitioner/performance-tuning>` |

`features_to_ignore` is the simplest way to reduce work, because it skips features you already know are irrelevant. {doc}`Safe defaults for production <../foundations/how-to/safe-defaults>` collects recommended settings.

## Plugin architecture and categories

A plugin replaces one part of CE behind a fixed contract. The built-in behaviour uses the same mechanism.

| Category | Replaces | Built-in default |
|---|---|---|
| Interval calibrator | How ranges and probabilities are calculated | `core.interval.legacy` |
| Explanation | How rules are constructed | `core.explanation.factual`, `core.explanation.alternative` |
| Plot builder and renderer | How a figure is described and drawn | `plot_spec.default` |

"Legacy" in the calibrator identifier is a name. It is the current default.

Plugins come from two sources. **Built-in** plugins are released together with CE. **Companion** and third-party plugins have their own versions and release cycles, so record their version as well. The {doc}`plugin overview <../plugins>` lists what is available.

## Plugin selection, compatibility and trust

Selecting a plugin and trusting it are separate decisions.

1. **Discover.** List the plugins that are installed, without running third-party code.
2. **Check.** Compare the plugin's declared modes, tasks and schema version with your needs.
3. **Trust.** Third-party plugins are not used until you trust their identifier explicitly.
4. **Select.** Name the identifier in code, in an environment variable or in `pyproject.toml`.

```bash
ce.plugins list all
ce.plugins show core.interval.legacy --kind intervals
```

If a selected plugin is unavailable, a configured fallback chain can supply another one. Fallbacks are reported, so read warnings before you interpret a result.

A replacement calibrator can change the meaning of a range. Statements about CE's built-in methods do not apply to it automatically.

{doc}`Use external plugins <../practitioner/advanced/use_plugins>` gives the steps. To write your own, see {doc}`Extending CE <../contributor/extending/index>`.

## Configuration diagnostics

| Question | Where to look |
|---|---|
| Which calibrator, explanation plugin and plot style were used? | `explainer.runtime_telemetry` |
| What does the process configuration contain? | `get_process_config_manager()`, see {doc}`Configure runtime behaviour <../foundations/how-to/configure_runtime>` |
| Why did a call fail? | The exception message and its `details`, see {doc}`Exceptions <../api/exceptions>` |
| Was a setting ignored? | Unknown `CE_*` names raise a warning. Invalid `CE_CACHE` or `CE_PARALLEL` values raise `ConfigurationError`. |
| How do I record diagnostics? | Opt in as described in {doc}`Configure telemetry <../foundations/how-to/configure_telemetry>` |

```python
telemetry = explainer.runtime_telemetry
print(telemetry["interval_source"], telemetry["plot_source"])
```

Telemetry stays in your process. CE sends nothing unless you connect a callback or exporter yourself.

**Related:** {ref}`configuration and plugin architecture <ce-software-architecture>` · {doc}`parameter reference <../foundations/concepts/parameter-reference>`

```{toctree}
:hidden:
:maxdepth: 1

Runtime Configuration <../foundations/how-to/configure_runtime>
Safe Defaults for Production <../foundations/how-to/safe-defaults>
Runtime Performance <../foundations/how-to/tune_runtime_performance>
Performance Tuning <../practitioner/performance-tuning>
Parallel Execution <../practitioner/advanced/parallel_execution_playbook>
Telemetry <../foundations/how-to/configure_telemetry>
Plugins <../plugins>
Use Plugins <../practitioner/advanced/use_plugins>
Modality Plugins <../practitioner/advanced/modality-plugins>
```
