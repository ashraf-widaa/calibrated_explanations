# Scientific Evolution

:::{div} ce-lead
CE began with a question about existing explanation methods: does an explanation improve when the model behind it is calibrated? Each later study extended the answer to a new kind of prediction or a new practical need.
:::

```{ce-flow}
:caption: The line of research, ordered by first publication. Years are those of the cited records.
data: 2023 | Calibration and explanation quality · doctoral thesis
core: 2024 | Classification, conditional and multiclass explanations
core: 2024–2025 | Regression and probabilistic regression
core: 2025–2026 | Fast, guarded and all-class explanations
```

## Origins: calibration and the quality of explanations

The originating study examined how calibrating a model affects the explanations computed from it. It was published online in 2023 in *Annals of Mathematics and Artificial Intelligence*. A doctoral thesis at Jönköping University (2023) placed the question in the context of decision support and set out the principles that CE builds on.

## Calibrated explanations for classification

The method paper in *Expert Systems with Applications* (2024) introduced factual and alternative rules for binary classification, each with uncertainty information from Venn–Abers calibration. It evaluated them on 25 benchmark data sets.

Two extensions followed in 2024:

- **Conditional calibrated explanations** apply calibration within groups, which connects CE to questions of bias.
- **Multiclass explanations** extend the method beyond two classes.

## Regression and events

The *Machine Learning* paper (2025) extended CE to numerical targets. It combines conformal predictive systems with Venn–Abers, so that one calibrated regressor can report both a prediction interval and the probability of a threshold event.

## Refining and applying explanations

Later work addresses practical needs that appeared in use:

- **Ensured explanations** (preprint, 2024) study alternatives in relation to the uncertainty they carry.
- **Fast calibrated explanations** (xAI 2025 proceedings, published 2026) reduce the computation required.
- **Guarded explanations** (2026) filter feature conditions by how well the calibration data support them.
- **Explanations for every class** (2026) look beyond the predicted class in multiclass decisions.
- **Applications** (2026) include decision support in power-grid demand forecasting.

A publication is evidence for the setting it studied. It does not by itself show that the current library supports every variant. {doc}`Current State <current-state>` lists what is released.

Full references are in {doc}`Citing Calibrated Explanations <../citing>`, and {doc}`Theory & Literature <advanced/theory_and_literature>` describes the scope of each study.

**Next:** {doc}`Software Evolution <software-evolution>` shows how these methods entered the library.
