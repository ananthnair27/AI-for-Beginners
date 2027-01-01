# Is the model any good?

> **In one line:** A good model does well on data it has never seen, judged by a measure that matches what mistakes cost you.

## Overfitting and underfitting

Think of three students preparing for an exam:

- **The crammer** memorizes every past paper word for word. They score full marks on those papers and are lost when a question is rephrased. This is **overfitting**.
- **The skimmer** reads only the chapter titles. They do badly on everything. This is **underfitting**.
- **The learner** understands the ideas, and copes with new questions. This is **generalizing**, which is what we want.

| | Training score | New-data score | What to try |
| --- | --- | --- | --- |
| Underfitting | Low | Low | A bigger model, better features, longer training |
| Good fit | High | Nearly as high | Ship it |
| Overfitting | Very high | Much lower | More data, a simpler model, regularization, stopping earlier |

**Regularization** means discouraging the model from becoming needlessly complicated, for instance by penalizing very large weights.

Compare two scores to see which problem you have:

```mermaid
graph TD
    A{"Good on the training data?"} -->|No| B["Underfitting: a stronger model, better features"]
    A -->|Yes| C{"Good on new data too?"}
    C -->|No| D["Overfitting: more data, a simpler model, stop earlier"]
    C -->|Yes| E["Good: now check the kinds of mistake"]
```

## Why accuracy misleads

Accuracy is the share of answers that are right. It sounds like all you need, until one class is rare. If 1 in 1,000 transactions is fraud, a "model" that always says "fine" is 99.9% accurate and catches nobody.

So split the results into four boxes, called a **confusion matrix**. Take 1,000 emails, 100 of them spam:

| | Model says spam | Model says fine |
| --- | --- | --- |
| **Really spam** | 80 caught (true positive) | 20 missed (false negative) |
| **Really fine** | 10 wrongly blocked (false positive) | 890 left alone (true negative) |

Now you can ask better questions:

- **Precision:** of the messages it blocked, how many were spam? 80 ÷ (80 + 10) = **89%**
- **Recall:** of all the spam, how much did it catch? 80 ÷ (80 + 20) = **80%**
- **F1 score:** one number that is high only when both are high: 2 × (0.89 × 0.80) ÷ (0.89 + 0.80) = **84%**
- **Accuracy:** (80 + 890) ÷ 1,000 = **97%**, which hides the 20 that got through

### Precision or recall?

Picture fishing with a net. A huge net catches nearly all the fish, along with boots and seaweed: high recall, low precision. A spear hits only fish but misses most of them: high precision, low recall.

Improving one usually costs you the other, so ask which mistake hurts more:

| Situation | Worse mistake | Favor |
| --- | --- | --- |
| Screening for a serious disease | Missing a sick patient | Recall |
| Spam filter | Blocking a job offer | Precision |
| Fraud alerts | Depends on the cost of each | A balance |

## Measures for predicted numbers

- **Mean absolute error (MAE):** the average size of the miss, in the original units. "Off by $4,000 on average" is easy to explain.
- **Root mean squared error (RMSE):** similar, but punishes big misses more.

## Three checks that matter as much as the score

1. **Beat a simple baseline.** Compare with always guessing the average, or with the rule you use today.
2. **Break the score down by group.** 95% overall can hide 70% for one group of people.
3. **Test it in real use.** In an **A/B test**, some users get the new model and the rest keep the old one. A better score offline doesn't always mean a better result for people.

For AUC, calibration, forecasting, ranking and more, see [metrics in depth](05-metrics-in-depth.md).

## Key points

- Judge a model on unseen data only.
- For rare events, use precision and recall, not accuracy.
- Choosing the measure means choosing which mistakes you can live with.

---

**Next:** [Metrics in depth](05-metrics-in-depth.md) · [Section overview](README.md) · [Home](../README.md)
