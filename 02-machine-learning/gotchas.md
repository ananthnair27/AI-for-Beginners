# Gotchas: Machine learning

> **In one line:** In machine learning, a result that looks too good usually is.

A *gotcha* is a mistake that is easy to make and hard to see. Each one here has the sign you'd notice, and a way out.

## The one that costs the most: peeking

We made a table of pure noise: 40 rows, 1,000 random columns, and labels from coin flips. Nobody can beat 50% here. Then we picked the ten "best" columns in two ways:

```text
   chosen with all rows      accuracy 93%
   chosen in training only   accuracy 52%
```

The first one is worthless, and looks excellent. The test rows helped to choose the columns. **Everything that learns from data belongs after the split:** choosing columns, filling gaps, scaling, balancing. See [Preparing the columns](08-preparing-the-columns.md#the-trap-peeking). The numbers are from [`50_gotchas.py`](../examples/50_gotchas.py).

## Data

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **The answer hides in a column** | One column does nearly all the work, such as "account closed on" | For each column, ask: would I know this at the moment of the prediction? [A project, start to finish](09-a-project-start-to-finish.md) |
| **The same person on both sides of the split** | Great in the test, poor with new customers | Split by person, device or patient, and not by row. [From data to a working model](03-from-data-to-model.md) |
| **Random split for data with dates** | The model knows the future | Train on the past, test on the time after it. [Forecasting: time series](11-time-series-forecasting.md) |
| **Balanced before the split** | Copies of rare cases are in the test too | Split first, and balance only the training part. [Preparing the columns](08-preparing-the-columns.md) |
| **Labels that mean something else** | "No fraud" really means "nobody checked" | Ask how each label came about. [From data to a working model](03-from-data-to-model.md) |
| **Gaps filled with 0** | A missing age becomes a baby | Mark "missing" as a fact of its own. [Preparing the columns](08-preparing-the-columns.md) |

## Measuring

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Accuracy with rare events** | 99.5% right, and 0% of the fraud found | Precision, recall, and the cost of each mistake. [Is the model any good?](04-evaluating-models.md) |
| **The default limit of 0.5** | Good ranking, bad decisions | Choose the limit from the costs. [Metrics in depth](05-metrics-in-depth.md) |
| **Probabilities taken literally** | "90% sure" is right in 60% of cases | Check calibration. [Metrics in depth](05-metrics-in-depth.md) |
| **One average for everybody** | Good overall, terrible for one group | Look at each group. [Comparing models fairly](06-comparing-models-fairly.md) |
| **The test set used again and again** | It slowly becomes training data | Keep one part that you open once. [Comparing models fairly](06-comparing-models-fairly.md) |
| **No simple rule to compare with** | A complex model that loses to "same as last week" | Build the baseline on the first day. [A project, start to finish](09-a-project-start-to-finish.md) |

## Use

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Prediction taken for cause** | Customers with a discount leave more often, so you stop discounts | A model shows what goes together. Test the change. [Cause and effect](12-cause-and-effect.md) |
| **The model changes its own data** | It only learns from what it showed | Keep a small random share. [Recommender systems](10-recommender-systems.md) |
| **Calculated differently in production** | Good offline, bad live, no error | One piece of code for both. [Preparing the columns](08-preparing-the-columns.md) |
| **Wrong reward** | The numbers rise, and people are unhappy | Watch a second number that the model doesn't optimize. [Reinforcement learning](13-reinforcement-learning.md) |

## Before you move on, check

- [ ] Split first, and everything else afterwards.
- [ ] A simple rule is in the comparison.
- [ ] The result holds for each group, and for a later month.
- [ ] I can explain the strongest column, and it's known at the right time.
- [ ] If it's too good to be true, I've looked for a leak for a whole day.

Found another one? [Add it](../CONTRIBUTING.md).

---

[All gotchas](../GOTCHAS.md) · [Two viewpoints](two-viewpoints.md) · [Interview questions](interview-questions.md) · [Section overview](README.md) · [Home](../README.md)
