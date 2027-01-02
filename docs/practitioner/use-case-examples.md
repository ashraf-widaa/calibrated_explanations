# Use Case Examples

:::{div} ce-lead
These scripts from the CE repository show complete workflows in different application areas. They illustrate how to use CE. They are not evidence of a validated deployment.
:::

| Example | Mode | Data | What to look for |
|---|---|---|---|
| [Financial risk assessment](https://github.com/Moffran/calibrated_explanations/blob/v1.1.3/examples/use_cases/financial_risk_assessment.py) | Probabilistic regression | Synthetic | Event probabilities for one threshold and for a range of values |
| [Fraud detection](https://github.com/Moffran/calibrated_explanations/blob/v1.1.3/examples/use_cases/fraud_detection.py) | Binary classification | Synthetic | A calibrated probability with its bounds |
| [Healthcare benchmark](https://github.com/Moffran/calibrated_explanations/blob/v1.1.3/examples/use_cases/healthcare_diagnosis.py) | Binary classification | Public benchmark (breast cancer) | Factual rules together with alternatives |
| [Manufacturing quality](https://github.com/Moffran/calibrated_explanations/blob/v1.1.3/examples/use_cases/manufacturing_quality.py) | Interval regression | Synthetic | A value with an interval in target units |
| [Iris, all classes](https://github.com/Moffran/calibrated_explanations/blob/v1.1.3/examples/use_cases/iris_multiclass_all_classes.py) | Multiclass classification | Public benchmark (Iris) | Explanations for every class (experimental) |

## Run an example

Each script uses data from scikit-learn or generates its own, so no download is needed. Save the file, then run it in an environment with CE installed:

```bash
python fraud_detection.py
```

Most scripts print JSON with the prediction, its range and a table of rules. All five ran without errors with CE 1.1.3 on 2 January 2027.

## Read the results with care

- **Synthetic data has no domain meaning.** Feature names such as `f0` are placeholders, and the fraud and manufacturing scripts use generated numbers.
- **The healthcare script is a benchmark example.** It is not clinical decision support.
- **Financial risk: match the probability with its bounds.** With `threshold=t`, column 1 and the returned bounds describe `Y <= t`. The script prints column 0, the probability of *exceeding* the threshold, next to the bounds for not exceeding it. To compare them, use `1 - high` and `1 - low` as the bounds for exceeding.
- **Iris: check the class names.** In the version checked, the text narratives for all classes can show the name of another class. Use the class index that the script prints.

## Adapt an example

Replace the data, keep the three separate data sets and choose the mode that fits your question. {doc}`Integrate CE with Your Models, Data and Applications <integrate-ce>` gives the full procedure, and {doc}`Evaluate CE on your own data <evaluate_ce>` shows how to check the result.

To reproduce published research instead, use the {doc}`replication workflow <../researcher/replication/index>`.
