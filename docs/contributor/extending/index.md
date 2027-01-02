# Extending CE

:::{div} ce-lead
Extensions add a calibrator, an explanation strategy or a plot without changing the CE core. They plug into documented contracts, so they can be developed and released on their own.
:::

## Choose an extension point

| You want to change | Implement | Consider first |
|---|---|---|
| How ranges and probabilities are calculated | An interval calibrator plugin | Statements about CE's built-in methods do not transfer to your calibrator |
| How rules are constructed | An explanation plugin | The result must meet the explanation contract |
| How results look | A plot builder, a renderer or both | The data shown must stay unchanged |
| Defaults for one project | Configuration, with no plugin | {doc}`Configuration & Extensibility <../../software/configuration-extensibility>` may be sufficient |

```{ce-flow}
:caption: From an idea to a plugin that others can use.
data: Choose | the extension point
core: Implement | the contract and its metadata
core: Test | against the contract
support: Register and trust | explicit for third-party code
output: Publish | with its own version
```

## Build the plugin

1. **Read the contract.** The {doc}`plugin contract <../plugin-contract>` defines the interfaces, metadata and validation rules, with working examples.
2. **Study a built-in plugin.** [`plugins/builtins.py`](https://github.com/Moffran/calibrated_explanations/blob/v1.1.3/src/calibrated_explanations/plugins/builtins.py) implements the defaults through the same mechanism.
3. **Declare what you support.** List modes, tasks and the schema version, so that CE can reject an unsupported request.
4. **Test the meaning as well as the format.** Check that bounds are ordered and that the explained quantity is correct in each mode.
5. **Document the limits.** State which assumptions your method needs.

## Publish and maintain

Plugins run with the permissions of the host program, so users must trust them explicitly. Publish the source, pin compatible CE versions, and use the [publication form](https://github.com/Moffran/calibrated_explanations/issues/new?template=plugin_publication_request.yml) to request a listing. A listing helps others find the plugin. It is not an endorsement.

| Detail | Page |
|---|---|
| Interfaces and metadata | {doc}`Plugin contract <../plugin-contract>` |
| Advanced wiring, hints and fallbacks | {doc}`Advanced plugin wiring <plugin-advanced-contract>` |
| Registry and protocols | {doc}`Plugin interfaces <../../api/plugins>` |
| Checkpoints and related references | {doc}`Extending guides <guides/index>` |
| Changes to the core | {doc}`Contributing Guidelines <../index>` |

```{toctree}
:hidden:
:maxdepth: 1

Plugin Contract <../plugin-contract>
Advanced Plugin Wiring <plugin-advanced-contract>
Extending Guides <guides/index>
Advanced Contributor Tooling <advanced>
```
