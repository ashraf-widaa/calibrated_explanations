# Figure inventory

Status on 1 January 2027, branch `docs/approved-architecture-beta`. Each figure has one canonical home.

| Group | Figure | Canonical page | Type and provenance | Action |
|---|---|---|---|---|
| Introductory workflow | `ce-adds-to-workflow` (wide, narrow) | Get started | Conceptual SVG, edited by hand | Refined: independent test data and both preparation routes added, output numbering removed, text overlap fixed |
| Scientific concepts | `ce-in-ml-workflow` (wide, narrow) | How CE Works; The CE workflow | Conceptual SVG | Retained. Shown on both pages: as the overview and as the basis of the detailed walkthrough. |
| Scientific concepts | `ce-output-types` | Calibrated interval semantics | SVG with recorded CE output | Retained; linked from How CE Works |
| Capabilities | Lifecycle figure with stage and mode tables | CE Library Lifecycle | `ce-flow` directive and tables, no interaction | Replaces the interactive explorer |
| Capabilities | `ce-capability-map` (wide, narrow) | Tasks, modes and capabilities | SVG from `scripts/docs/build_capability_map.py` | Retained; candidate for retirement now that the explorer exists |
| Software architecture | Component-by-operation table | Software Architecture | Markdown table | Replaces the interactive explorer |
| Software architecture | Seven Mermaid views | Software Architecture | Inline source | Six retained; calibration initialization added |
| Functional implementation | Seven flow figures | Functional Implementation pages | Inline `ce-flow` source | New |
| Prediction and explanation outputs | `ce-reading-an-output` | Why Calibrated Explanations | SVG with recorded CE output | Retained; move to the interpretation guide proposed |
| Prediction and explanation outputs | Tutorial plots | Their tutorials | PNG from `scripts/docs/` | Retained; refresh under PR-REC-03 |
| Browser screenshots | `eh-*`, `dl-*` (9) | Expert Hub and Decision Lab | Captures with dates on the page | Retained; refresh under PR-REC-03 |
| Project evolution | Two timelines | Scientific and Software Evolution | Inline `ce-flow` source, from publications and the changelog | New |
| Not in use | `ce-at-a-glance` (wide, narrow) | None | Conceptual SVG | Kept. No page refers to it. |

**Conventions.** Blue marks data and conventional steps, orange marks CE steps, a dashed border marks optional capabilities, a dotted border marks supporting functions, and green marks outputs.
