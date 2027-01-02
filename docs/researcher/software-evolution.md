# Software Evolution

:::{div} ce-lead
The library started in 2023 as research code. It has since gained a single public interface, a versioned data format and a plugin architecture, and it reached a stable API in July 2026.
:::

```{ce-flow}
:caption: Four phases in the development of the library.
data: 2023 | Research code and the wrapper
core: 2024 | Current terminology and faster explanations
core: 2025 | Contracts, plugins and infrastructure
output: 2026 | Stable 1.x releases
```

## Milestones

| Release | Date | Why it matters |
|---|---|---|
| [v0.2.0](https://github.com/Moffran/calibrated_explanations/releases/tag/v0.2.0) | September 2023 | Introduced `WrapCalibratedExplainer`, one interface for classification and regression |
| [v0.4.0](https://github.com/Moffran/calibrated_explanations/releases/tag/v0.4.0) | August 2024 | Restructured the core algorithm and made explanations substantially faster |
| [v0.5.0](https://github.com/Moffran/calibrated_explanations/releases/tag/v0.5.0) | October 2024 | Replaced *counterfactual* with *alternative* explanations, and added ensured filters and ranking |
| [v0.6.0](https://github.com/Moffran/calibrated_explanations/releases/tag/v0.6.0) | September 2025 | Introduced Explanation Schema v1 and the internal domain model |
| [v0.7.0](https://github.com/Moffran/calibrated_explanations/releases/tag/v0.7.0) | October 2025 | Resolved interval calibrators through the plugin registry and added the `ce.plugins` command |
| [v0.10.0](https://github.com/Moffran/calibrated_explanations/releases/tag/v0.10.0) | December 2025 | Added parallel execution, caching and a unified set of exceptions |
| [v0.11.0](https://github.com/Moffran/calibrated_explanations/releases/tag/v0.11.0) | March 2026 | Added guarded explanations, safe state persistence and all-class explanations |
| [v1.0.0](https://github.com/Moffran/calibrated_explanations/releases/tag/v1.0.0) | July 2026 | Declared the public API, plugin trust model and visualization contract stable |
| [v1.1.0](https://github.com/Moffran/calibrated_explanations/releases/tag/v1.1.0) | December 2026 | Added narrative context to exported explanations and public rule ranking |
| [v1.1.2](https://github.com/Moffran/calibrated_explanations/releases/tag/v1.1.2) | 4 December 2026 | Corrected out-of-bag calibration. |
| [v1.1.3](https://github.com/Moffran/calibrated_explanations/releases/tag/v1.1.3) | 12 December 2026 | Corrected certain threshold events and incomplete multiclass calibration data. Latest stable release on 2 January 2027. **These pages document this release.** |

This is a selection. The [changelog](https://github.com/Moffran/calibrated_explanations/blob/main/CHANGELOG.md) is the complete record, and the {doc}`release references <../appendices/changelog_links>` link to related notes.

## How the engineering changed

**From one script to replaceable parts.** Early releases contained one algorithm in one class. Orchestrators, plugins and a configuration manager now separate *what* is requested from *how* it is calculated. {doc}`Software Architecture <../software/architecture/index>` describes the result.

**From implicit to documented decisions.** Significant design choices are recorded as [architecture decision records](https://github.com/Moffran/calibrated_explanations/tree/main/development/adrs), which explain why the library works as it does.

**From changing to stable interfaces.** Since 1.0.0, the public API follows a stated compatibility policy. {doc}`Versions and compatibility <../software/overview-versions>` gives its scope.

**From silent to explicit corrections.** When a release corrects numerical results, the changelog states who is affected and what to recalculate.

**Next:** {doc}`Current State <current-state>`.

```{toctree}
:hidden:

Changelog and Release References <../appendices/changelog_links>
```
