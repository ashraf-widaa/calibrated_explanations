# Governance & Support

:::{div} ce-lead
The project is stewarded by its maintainers under published rules. This page shows who decides, which policies apply, and where to get help.
:::

## How decisions are made

Helena Löfström and Tuwe Löfström maintain the project. Any maintainer can approve small changes. Changes to the public API, the architecture, serialization or plugin rules require an [architecture decision record](https://github.com/Moffran/calibrated_explanations/tree/main/development/adrs) and an additional review. [`GOVERNANCE.md`](https://github.com/Moffran/calibrated_explanations/blob/main/GOVERNANCE.md) is the full policy.

## Where to get help

| Need | Channel |
|---|---|
| A question | [GitHub Discussions](https://github.com/Moffran/calibrated_explanations/discussions) |
| A bug report or feature request | [Issue tracker](https://github.com/Moffran/calibrated_explanations/issues) |
| A security issue | [`SECURITY.md`](https://github.com/Moffran/calibrated_explanations/blob/main/SECURITY.md) |
| Commercial support | [Grejna AB](https://grejna.ai/#kontakt), separate from the open-source library and its license |

Support for the open-source library is best-effort. Feedback on these beta pages belongs in the [beta documentation repository](https://github.com/ashraf-widaa/calibrated_explanations).

## Project policies

| Policy | Page |
|---|---|
| Pull requests and review | {doc}`Pull request guide <pr_guide>` |
| Documentation and example tests | {doc}`Test policy <test_policy>` |
| Releases | {doc}`Release checklist <release_checklist>` and {doc}`release notes <release_notes>` |
| Telemetry | {doc}`Optional telemetry <optional_telemetry>` |
| Governance records | {doc}`Governance events <governance_events>` |

CE is released under the [BSD 3-Clause License](https://github.com/Moffran/calibrated_explanations/blob/main/LICENSE).

```{toctree}
:hidden:
:maxdepth: 1

release_checklist
optional_telemetry
governance_events
test_policy
release_notes
pr_guide
../../appendices/rtd_tier_map
```
