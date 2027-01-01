# Metrics in depth

> **In one line:** Each kind of prediction has its own measures, and the right one depends on what you'll do with the prediction.

This continues from [is the model any good?](04-evaluating-models.md), which covers precision, recall and overfitting. Use it as a reference.

## Classification

### The threshold is your choice

Most classifiers return a *score*, such as 0.72, not a yes or no. You pick the cut-off. [`08_classifier_metrics.py`](../examples/08_classifier_metrics.py) tries several on the same fraud model:

```text
threshold  accuracy  precision  recall    F1
      0.3       75%        44%    100%  0.62
      0.5       80%        50%     75%  0.60
     0.65       90%        75%     75%  0.75
      0.9       90%       100%     50%  0.67
      1.0       80%         0%      0%  0.00
ROC AUC 0.94  (random guessing: 0.50)
PR AUC  0.83  (random guessing: about 0.20)
Brier   0.106  (always saying 0.20: 0.160)
```

Look at the last threshold. It catches no fraud at all and is still 80% accurate, because 80% of the transactions are fine.

The default of 0.5 is rarely best. Choose the cut-off on **validation** data, using what each mistake costs. If a missed fraud costs $500 and a false alarm costs $5, accept many false alarms.

### Measuring across all thresholds

- **ROC AUC:** pick one fraud and one normal case at random. How often does the fraud score higher? 0.5 is a coin toss, 1.0 is perfect.
- **PR AUC** (*average precision*): focuses on the rare class. Its baseline is the share of positives, 0.20 here. **When positives are rare, prefer it.** ROC AUC can look great simply because there are so many easy negatives.

Notice that the same model gets 0.94 on one and 0.83 on the other. Neither is wrong, they answer different questions.

### More than two classes

- **Macro average:** every class counts equally. Use when small classes matter.
- **Micro average:** every example counts equally, so big classes dominate.
- **Weighted average:** classes count by size.

### Other useful measures

| Metric | Use |
| --- | --- |
| **Specificity** | Of the normal cases, how many were correctly left alone? |
| **F-beta** | Like F1, leaning toward recall (F2) or precision (F0.5) |
| **MCC** (Matthews correlation) | One balanced number that uses all four boxes, good for uneven classes |
| **Balanced accuracy** | The average recall over classes |

## Are the probabilities honest?

On days when the forecast says "70% chance of rain", it should rain about 70% of the time. That's **calibration**. A model can rank cases perfectly and still give misleading percentages.

It matters whenever you use the number itself, for example to compute expected cost.

- **Reliability plot:** predicted probability against what happened. The diagonal is perfect.
- **Brier score:** the average squared gap between the probability and the outcome. Lower is better.
- **Log loss:** punishes confident mistakes very hard.
- **Fixing it:** *Platt scaling* and *isotonic regression* adjust the scores afterward.

## Regression: predicting numbers

Errors of 1, 1, 1 and 9:

| Metric | Result here | Says |
| --- | --- | --- |
| **MAE** | 3.0 | The average miss |
| **RMSE** | 4.6 | Similar, with big misses punished more |
| **Median absolute error** | 1.0 | The typical miss, ignoring outliers |
| **MAPE** | Depends | The average miss in percent. Breaks when true values are near zero |
| **R²** | Depends | The share of variation explained. 1 is perfect, 0 is no better than the average, and it can go below zero |

RMSE far above MAE tells you there are a few very large errors. Go and look at them.

**Plot the errors**, too. If they grow with the prediction, or form a curve, the model is missing something.

## Forecasting over time

- **Never shuffle.** Train on the past and test on the future. Use **backtesting**: repeat this at several points in time.
- **Compare with a naive forecast**, such as "the same as last week". It's embarrassingly hard to beat.
- **MASE** is your error divided by the naive error. Below 1 means you beat it.

## Ranking and recommendations

What counts is whether good items are near the top: **precision@k**, **recall@k**, **MRR**, **MAP** and **nDCG**. They're explained with a worked example in [RAG metrics](../07-rag/04-rag-metrics.md), because retrieval is a ranking problem too.

For recommendations, also check **coverage** (how much of the catalog is ever shown), **diversity** and **novelty**. Showing everyone the ten bestsellers scores well and helps nobody.

## Clustering: no right answers

- **Silhouette score:** from -1 to 1. Are items closer to their own group than to the next?
- **Davies-Bouldin index:** lower is better.
- **Adjusted Rand index:** if you do have true groups, how well do they match?
- **The human test:** can you describe each group in a sentence, and would you treat them differently?

## Images

- **IoU** (intersection over union): how much the predicted box overlaps the real one.
- **mAP:** the standard score for object detection.
- **FID:** how similar a set of generated images is to a set of real ones. Lower is better.

## Quick chooser

| Situation | Start with |
| --- | --- |
| Balanced classes | Accuracy and F1 |
| Rare positives | PR AUC, and recall at a precision you can accept |
| You use the probability itself | Brier score, calibration plot |
| Predicting amounts | MAE, and RMSE if big misses hurt |
| Forecasting | MASE, with backtesting |
| Search, recommendations | nDCG@k, recall@k |
| Clustering | Silhouette, and a human look |

The same choice as a picture:

```mermaid
graph TD
    A{"What does it predict?"} -->|"A category"| B{"Are the classes balanced?"}
    B -->|Yes| B1["F1, ROC AUC"]
    B -->|"No, one is rare"| B2["Precision, recall, PR AUC"]
    A -->|"A number"| C{"Are big misses much worse?"}
    C -->|Yes| C1["RMSE"]
    C -->|No| C2["MAE"]
    A -->|"An order"| D["nDCG, MRR"]
    A -->|"Groups, no answers"| E["Silhouette score, and your own eyes"]
```

## Key points

- The threshold is a business decision, not a default.
- For rare events, PR AUC tells you more than ROC AUC.
- Always compare with a simple baseline.

---

**Next:** [Comparing models fairly](06-comparing-models-fairly.md) · [Section overview](README.md) · [Home](../README.md)
