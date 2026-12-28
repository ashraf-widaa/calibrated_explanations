(how-ce-works)=
# How CE Works

<span id="how-ce-works-the-theory-behind-it"></span>
<span id="the-chain-to-follow"></span><span id="calibration-methods-and-their-limits"></span><span id="from-calibrated-prediction-to-explanation"></span><span id="assumptions-and-guarantees"></span>
<span id="pages-in-this-section"></span><span id="read-in-this-order"></span>

Study CE as a scientific methodology, from the underlying concepts to the statistical construction and limits of its outputs. The software implementation is covered in {doc}`Software Architecture & Integration <software-integration>`.

## Read the methodology in order

1. **Theoretical foundations.** {doc}`Machine-learning essentials <../get-started/ml-foundations>` introduces supervised learning, data roles and model explanations.
2. **CE methodology.** {doc}`The CE workflow <../foundations/concepts/ce_workflow>` connects calibration, calibrated outputs and explanation construction.
3. **Mathematical methods.** {doc}`Calibration by task <../foundations/concepts/calibration_methods>` develops Venn–Abers predictors and conformal predictive systems, including classification, interval regression and probabilistic regression.
4. **Explanation methodology.** Study {ref}`how an explanation is built <ce-workflow-explanations>` and {doc}`factual and alternative explanations <../foundations/concepts/alternatives>`.
5. **Advanced scientific methods.** Explore {doc}`guarded explanations <../foundations/concepts/guarded_explanations>`, {doc}`conditional calibration <../foundations/how-to/conditional_calibration>`, and {doc}`difficulty normalization <../practitioner/advanced/normalization-guide>`.
6. **Statistical properties.** {doc}`Guarantees and limits by mode <../foundations/concepts/calibrated_interval_semantics>` is the canonical source for calibration prerequisites, mode-specific semantics, assumptions and non-guarantees.

## Study further

- {doc}`More concepts <../foundations/concepts/index>`: explanation structures,
  guarding and probabilistic regression.
- {doc}`Capability map <../tasks/capabilities>`: which optional operations are
  supported by task and mode.
- {doc}`Theory and literature <../researcher/advanced/theory_and_literature>`:
  research papers and experimental context.

For worked examples, use the {doc}`Python tutorials <../tutorials/index>`.
For implementation details, see {doc}`Software Architecture & Integration
<software-integration>`.

Entry-point tier: Tier 1.

```{toctree}
:hidden:
:maxdepth: 1

Machine-learning essentials <../get-started/ml-foundations>
The Calibrated Explanations Workflow <../foundations/concepts/ce_workflow>
Calibration by Task <../foundations/concepts/calibration_methods>
Factual and Alternative Explanations <../foundations/concepts/alternatives>
More scientific concepts <../foundations/concepts/index>
Guarantees and Limits by Mode <../foundations/concepts/calibrated_interval_semantics>
```
