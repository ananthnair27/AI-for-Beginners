# Preparing the columns

> **In one line:** A model can only use what the columns show it, so turning raw data into helpful columns often gains more than a cleverer model.

This work is called **feature engineering**. Deep learning does much of it alone for images and text. For tables, it's still yours.

## An analogy: a kitchen before service

A cook who has to peel carrots during the evening will be slow. Everything gets washed, cut and sorted beforehand, and the same way each time.

**Where the analogy breaks:** you can taste a badly cut carrot. A badly prepared column gives no sign. The model simply gets worse, or seems *too* good.

## From raw to useful

A customer's raw data says: `joined 2024-03-11`, `last order 2026-12-02`, 14 orders. Will they leave?

| Raw | Better | Why |
| --- | --- | --- |
| Date joined | Days as a customer | A date alone means nothing to a model |
| Date of last order | Days since the last order | This is the real signal |
| 14 orders | Orders per month | Fair to new and old customers |
| Last order, orders per month | Days since the last order ÷ their usual gap | "Late *for them*" |
| Address | Distance to the nearest store | Turns text into something measurable |
| Time 23:59 and 00:01 | Position on a circle (sine and cosine) | Otherwise, they look 24 hours apart |

The fourth row is the one that wins projects. It isn't math. It comes from asking someone in the shop: "How do *you* notice that a customer is leaving?"

## Categories

Most models need numbers. "Red, green, blue" as 1, 2, 3 would claim that blue is more than red.

| Method | How | Use when |
| --- | --- | --- |
| **One-hot** | One yes or no column for each value | Few values |
| **Ordinal** | 1, 2, 3 | A real order exists: small, medium, large |
| **Target encoding** | The average result for that value | Many values, such as postal codes. **Leaks easily** |
| **Embedding** | A learned list of numbers | Very many values, neural networks |
| **Leave it** | LightGBM and CatBoost take categories directly | You use those |

Plan for a value that you've never seen. On the first day of live use, there will be one.

**Target encoding leaks** because a row's own answer goes into its own column. Calculate the average from *other* rows only, and never from test data.

## Scaling

Income runs to 200,000 and age to 100. Models that measure distances, or learn by [gradient descent](01-how-a-model-learns.md), would listen mostly to income.

- **Standardize:** subtract the average, divide by the spread. The usual choice.
- **Logarithm:** for values with a few giants, such as income or page views.

Linear models, neural networks and k-means need it. **Trees don't care.**

## Missing values

First ask **why** it's missing:

| Why | Example | What it means |
| --- | --- | --- |
| By accident | A sensor lost contact | Fill it in |
| For a reason you can see | Older forms didn't have the field | Fill in, by group |
| Because of the value itself | People with high incomes leave it blank | **The blank is information** |

So: fill in the median or "unknown", *and* add a column `income_was_missing`. Modern boosting libraries handle blanks by themselves.

## Rare events

If 1% of customers leave, a model may find it easiest to say that nobody does. In this order:

1. **Measure it properly:** [precision, recall and PR AUC](05-metrics-in-depth.md), not accuracy.
2. **Move the threshold.** This is often enough. Say a call costs $5, a saved customer is worth $200, and one call in four succeeds. Then a call pays off when 0.25 × $200 × (chance of leaving) is above $5, so from a **10%** chance. Not from 50%.
3. **Give rare cases more weight** in training.
4. **Resampling** comes last. Copying or inventing rare cases changes the base rate, so the probabilities no longer mean what they say. If you do it, do it in the training data only.

## The trap: peeking

```mermaid
graph TD
    subgraph OK["Right"]
        B1["Split"] --> B2["Learn averages from the training part"]
        B2 --> B3["Apply them to both parts"]
    end
    subgraph NO["Wrong"]
        A1["Calculate averages from ALL data"] --> A2["Split"]
        A2 --> A3["The training has seen the test"]
    end
```

Every average, scale and encoding is *learned* from data. Learn it from the training part only. Libraries have a tool for this, called a **pipeline**, which ties preparation and model together:

```python
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder

prepare = ColumnTransformer([
    ("numbers", SimpleImputer(strategy="median", add_indicator=True), ["days_since_order", "orders_per_month"]),
    ("groups", OneHotEncoder(handle_unknown="ignore", sparse_output=False), ["country", "plan"]),
])
model = make_pipeline(prepare, HistGradientBoostingClassifier(early_stopping=True))

# Inside each round, averages are learned from that round's training part only.
scores = cross_val_score(model, customers, left, cv=5, scoring="average_precision")
```

It also solves the second classic problem: live data gets prepared *exactly* as the training data was. When the two differ, it's called [training-serving skew](../03-data-engineering/09-data-for-ai.md).

## The question for every column

> **Would I have known this value at the moment of the decision?**

"Number of support calls" looks harmless. But if it counts calls *after* the customer canceled, it gives the answer away. Write a time next to every value, and only use what came before.

## Less is fine

Hundreds of columns aren't a goal. Each one can break, drift or leak. Remove a group, and measure again. If the score stays the same, leave it out. Every column you keep is one that someone must maintain.

## Key points

- Ask people who know the business. They'll name the best columns.
- Learn every average from training data only. Use a pipeline.
- For rare events, move the threshold before you touch the data.

---

**Next:** [A project, start to finish](09-a-project-start-to-finish.md) · [Section overview](README.md) · [Home](../README.md)
