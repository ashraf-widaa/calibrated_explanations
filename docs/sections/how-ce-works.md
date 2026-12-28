(how-ce-works)=
# How CE Works

<span id="how-ce-works-the-theory-behind-it"></span>
<span id="the-chain-to-follow"></span><span id="calibration-methods-and-their-limits"></span><span id="from-calibrated-prediction-to-explanation"></span><span id="assumptions-and-guarantees"></span>
<span id="pages-in-this-section"></span><span id="read-in-this-order"></span>

CE calibrates a fitted predictive model using separate labelled data, then
constructs explanations of its calibrated outputs. A prediction task is the
kind of outcome the model predicts; the CE mode determines the output and
its uncertainty interpretation. If these terms are new, read
{doc}`Tasks, modes and capabilities <../get-started/ce-tasks-and-modes>`.

## Read the methodology in order

1. {doc}`The CE workflow <../foundations/concepts/ce_workflow>`: how training,
   calibration, prediction, explanation and evaluation connect.
2. {doc}`Calibration by task <../foundations/concepts/calibration_methods>`:
   Venn–Abers predictors calibrate class or event probabilities; conformal
   predictive systems (CPS) construct a predictive distribution for a numerical
   target. The guide explains their use in probabilistic regression.
3. {doc}`Factual and alternative explanations <../foundations/concepts/alternatives>`:
   how observed and substituted feature conditions are compared.
4. {doc}`Guarantees and limits by mode <../foundations/concepts/calibrated_interval_semantics>`:
   the statistical meaning of each output, assumptions and unresolved questions.

For a focused reading, see {ref}`the mode-to-method table <ce-workflow-methods>`,
{ref}`the worked explanation construction <ce-workflow-explanations>`, and
{ref}`the assumptions behind the guarantees <ce-workflow-guarantees>`.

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

```{toctree}
:hidden:
:maxdepth: 1

The Calibrated Explanations Workflow <../foundations/concepts/ce_workflow>
Calibration by Task <../foundations/concepts/calibration_methods>
Factual and Alternative Explanations <../foundations/concepts/alternatives>
Guarantees and Limits by Mode <../foundations/concepts/calibrated_interval_semantics>
```
