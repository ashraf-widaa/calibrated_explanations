# Use Case Adoption Guides

:::{div} ce-lead
Each guide starts from a practical objective and shows which CE capability supports it, how to use it and where its limits lie.
:::

::::{grid} 1 1 2 2
:gutter: 3
:class-container: ce-grid

:::{grid-item-card} Interpret and communicate results
:link: ag-interpret
:link-type: ref
:class-card: ce-card ce-ic-search ce-t-blue

Read plots and rules, then report them without overstating.
:::

:::{grid-item-card} Evaluate CE on independent data
:link: ag-evaluate
:link-type: ref
:class-card: ce-card ce-ic-scale ce-t-teal

Check probabilities and intervals before you rely on them.
:::

:::{grid-item-card} Conditional calibration for heterogeneous populations
:link: ag-groups
:link-type: ref
:class-card: ce-card ce-ic-bars ce-t-amber

Calibrate separately where groups differ.
:::

:::{grid-item-card} Explore and filter alternatives
:link: ag-alternatives
:link-type: ref
:class-card: ce-card ce-ic-leaf

Find the alternatives that matter for a question.
:::

:::{grid-item-card} Uncertainty-aware decision support
:link: ag-decide
:link-type: ref
:class-card: ce-card ce-ic-flag ce-t-pink

Act, review or defer, depending on the range.
:::

:::{grid-item-card} Transparency and governance
:link: ag-transparency
:link-type: ref
:class-card: ce-card ce-ic-book ce-t-slate

Document what was calculated and what it means.
:::

::::

(ag-interpret)=
## Interpret and communicate results

**Problem.** Readers easily mistake a range for a guarantee, or a weight for a cause.

**CE contribution.** Every result names the explained quantity and reports its own range.

1. Identify what is explained: a class, a value or an event.
2. Read the prediction and its range before the rules.
3. Separate factual weights (differences) from alternatives (predictions).
4. Report a rule whose range includes zero as *direction uncertain*.

**Guides.** {doc}`Interpret calibrated explanations <../foundations/how-to/interpret_explanations>` is the shared reference for every mode. To present results, use {doc}`plots <../foundations/how-to/plot_with_plotspec>`, {doc}`narratives <../foundations/how-to/to_narrative>` or {doc}`custom narrative templates <narrative_templates>`.

(ag-evaluate)=
## Evaluate CE on independent data

**Problem.** Calibration rests on assumptions that your data may not satisfy.

**CE contribution.** Calibrated outputs can be checked against outcomes with standard measures.

Use a labelled test set that played no part in training or calibration. Check probability calibration for classification, coverage for intervals, and threshold events for probabilistic regression. Repeat the check for each subgroup that matters.

**Limits.** A good result on one test set does not prove future validity.

**Guide.** {doc}`Evaluate CE on your own data <evaluate_ce>`.

(ag-groups)=
## Conditional calibration for heterogeneous populations

**Problem.** A model can be well calibrated on average and poorly calibrated for one group.

**CE contribution.** Mondrian calibration fits a separate calibrator for each predefined category.

Define the categories before you look at the results, count the calibration cases in each one, and compare group results with global calibration on test data.

**Limits.** Small categories give unstable results. Separate calibration does not establish fairness.

**Guides.** {doc}`Mondrian calibration playbook <playbooks/mondrian-calibration>` covers when and why, and {doc}`Configure conditional calibration <../foundations/how-to/conditional_calibration>` covers how.

(ag-alternatives)=
## Explore and filter alternatives

**Problem.** One instance can have dozens of alternatives, and most do not answer your question.

**CE contribution.** Filters keep alternatives that reinforce, weaken or reverse a prediction, or that have a narrower range.

State your question first, apply one filter, and report how many alternatives it removed. Ask a domain expert whether the remaining conditions are possible.

**Limits.** Alternatives describe the model. They are not causal effects or recommended actions.

**Guides.** {doc}`Ensured explanations playbook <playbooks/ensured-explanations>` · {doc}`Retrieve explanations by rule <advanced/explanation_retrieval>`.

(ag-decide)=
## Uncertainty-aware decision support

**Problem.** A single cutoff treats a clear case and a borderline case alike.

**CE contribution.** A range shows when the evidence reaches both sides of a decision limit.

| Approach | Who decides | Example |
|---|---|---|
| Application policy | Your own rule applied to CE ranges | Send a case to review if its range crosses 0.5 |
| Built-in rejection | CE flags cases at a confidence level | `reject_policy=RejectPolicy.FLAG` |

Choose the policy before you see the cases it affects, and evaluate how often it defers.

**Limits.** CE does not know the costs of your decisions. Error statements for accepted cases are under author review.

**Guides.** {doc}`Decision policies <playbooks/decision-policies>` · {doc}`Reject policy guide <advanced/reject-policy>`.

(ag-transparency)=
## Transparency and governance

**Problem.** An audience may need to know how a result was produced, and by which version.

**CE contribution.** Exports follow a versioned schema, and telemetry identifies the implementations used.

Store the payload, the CE version, the model identifier and the description of the calibration data together.

**Limits.** CE output can support documentation. It is **not** evidence of regulatory compliance. The regulatory pages below await legal and author review.

**Guides.** {doc}`Export explanations <../foundations/how-to/export_explanations>` · {doc}`Configure telemetry <../foundations/how-to/configure_telemetry>` · {doc}`EU AI Act playbook <playbooks/eu-ai-act-compliance>` · {doc}`EU data and liability playbook <playbooks/eu-data-liability-compliance>`.

To browse every task guide in one list, see the {doc}`how-to guides <../foundations/how-to/index>`.

```{toctree}
:hidden:
:maxdepth: 1

Interpret Results <../foundations/how-to/interpret_explanations>
Evaluate CE <evaluate_ce>
How-to Guides <../foundations/how-to/index>
```
