# Comparing models fairly

> **In one line:** A higher score is only a better model if the comparison was fair, the difference isn't luck, and it holds up in real use.

## An analogy: two runners

One runs 100 meters in 11.8 seconds, the other in 11.9. Is the first faster? Not if they had the wind behind them, or if it was one race. You'd want the same track, the same day, and several runs.

## Make it a fair race

- **Same data, same split.** Two models tested on different data can't be compared.
- **Same effort.** Don't tune your favorite for a week and the other for an hour.
- **Split the way you'll use it:**

| If your data has... | Split by |
| --- | --- |
| Time | Date: train on the past, test on the future |
| Several rows per person | Person, so that nobody is in both sets |
| A rare class | Class share (**stratified**), so that each set has some |

- **Include a baseline.** Always guessing the average, last week's value, or the current rule.

## Is the difference real?

Scores move around by chance. Three ways to check:

1. **Cross-validation.** Five scores instead of one. If A gets 0.81 ± 0.02 and B gets 0.82 ± 0.02, you can't separate them.
2. **Bootstrap.** Resample your test set a thousand times and see how much the score varies.
3. **A paired test.** Compare the models on the *same* examples. McNemar's test does this for classifiers.

A difference can also be real and not matter. An improvement of 0.1% may not be worth a model that costs ten times as much.

## Find out *where* it fails

One number hides the interesting part. **Slice** the results:

- by customer group, region, language or device
- by new and old customers
- by time of year

A model at 92% overall might be at 60% for new customers, the ones you most want to keep. Slicing is also how you find [unfair treatment](../13-responsible-ai/01-fairness-privacy-and-trust.md).

Then read 50 mistakes yourself. You'll often find that some of the *labels* are wrong.

## Tune without fooling yourself

**Hyperparameter tuning** tries different settings.

- **Grid search:** every combination. Slow.
- **Random search:** random combinations. Usually better for the same effort.
- **Bayesian optimization:** uses past results to choose what to try next. [Optuna](https://github.com/optuna/optuna) is popular.

Try enough settings and one will win by luck. That's why the final score must come from a **test set you never used for choosing**.

## Why did it decide that?

- **Permutation importance:** shuffle one column. If the score drops a lot, that column mattered.
- **SHAP:** how much each input pushed one particular prediction up or down.
- **Partial dependence:** how predictions change as one input changes.

These explain the *model*, not the world. "Umbrella sales predict rain" doesn't mean umbrellas cause it. They're also great at finding [leakage](03-from-data-to-model.md): if one odd column does all the work, be suspicious.

## From the lab to real life

```mermaid
graph LR
    A["Offline test"] --> B["Shadow mode<br/>runs silently beside the old one"]
    B --> C["Canary<br/>1 to 5% of users"]
    C --> D["A/B test<br/>compare real outcomes"]
    D --> E["Everyone"]
    C -.->|"trouble"| F["Roll back"]
    D -.->|"trouble"| F
```

- **Shadow mode** makes predictions and doesn't use them. Zero risk, real traffic.
- **A/B test:** decide the measure, and how long to run, *before* you start. Stopping as soon as it looks good is a classic way to fool yourself.
- **Guardrail metrics:** things that must not get worse, such as complaints or page speed.

## After launch

| Watch | Because |
| --- | --- |
| **Inputs** | Customers and sensors change (data drift). The **population stability index (PSI)** is a common measure |
| **Predictions** | A sudden shift usually means a broken pipeline |
| **Outcomes** | The real score, though the truth may arrive weeks later |
| **Business result** | The reason you built it |

## Keep a record

In three months someone will ask which data and settings produced the live model. Record the data version, code version, settings, scores and who approved it. **Experiment trackers** do this for you: [MLflow](https://github.com/mlflow/mlflow) is a widely used open source one, and its **model registry** tracks which version is live. Weights & Biases is a popular commercial choice.

Running ML reliably with these habits is called **MLOps**.

## Key points

- Same data, same effort, and a baseline, or it isn't a comparison.
- Slice the results. The average hides the problem.
- Release in steps, and keep measuring.

---

**Next:** [section 3. Data engineering](../03-data-engineering/README.md) · [Section overview](README.md) · [Home](../README.md)
