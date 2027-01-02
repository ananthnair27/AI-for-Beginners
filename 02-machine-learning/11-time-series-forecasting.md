# Forecasting: time series

> **In one line:** In a time series, order matters, so you predict the future only from the past, test the same way, and always say how sure you are.

## An analogy: the tide, the climate and the splash

Stand at the sea. The water level has three parts: a slow rise over the years (**trend**), the tide that comes back every day (**seasonality**), and splashes nobody can predict (**noise**). Forecasting means separating the three. Whoever tries to predict the splashes ends up wet.

**Where the analogy breaks:** the moon keeps its timetable. Customers don't. A pandemic or a new competitor changes the pattern itself.

## What's different from other data?

| Ordinary table | Time series |
| --- | --- |
| Rows can be shuffled | Order is the information |
| A random test set | Test only on what comes *later* |
| One right answer | A range that gets wider, the further you look |
| Columns are known | The weather of next Tuesday isn't |

## First, two lines to beat

- **Same as last time:** tomorrow is like today.
- **Same as last season:** next Saturday is like last Saturday.

The second is embarrassingly good. From [examples/32_forecasting.py](../examples/32_forecasting.py), a bakery:

```text
method        average error   compared with last week
last_value         73 loaves                      2.65
last_week          28 loaves                      1.00
smoothing          21 loaves                      0.75

Next Saturday: 578 loaves, plus or minus 14% on 9 days out of 10
```

The last column is called **MASE**: your error divided by the error of the simple line. Below 1, you've earned your pay. Here it's measured on the same days as the test. Many tools divide by the error on the *training* part, so look before you compare numbers.

## Testing without cheating

A random split lets the model see Thursday when it predicts Wednesday. Instead, travel back in time again and again (**backtesting**):

```mermaid
graph TD
    A["Learn from January to June"] --> B["Predict July. Compare"]
    B --> C["Learn from January to July"]
    C --> D["Predict August. Compare"]
    D --> E["Learn from January to August"]
    E --> F["Predict September. Compare"]
    F --> G["Average of all errors"]
```

**The trap that catches everybody:** a column that isn't known yet at the time of the forecast. "Sales with the actual temperature" looks great in the test. On the day itself you only have a weather *forecast*.

## The methods

| Method | Idea | Use it when |
| --- | --- | --- |
| **Exponential smoothing** (Holt-Winters, ETS) | Level, trend and season, with more weight on recent days | One series, clear pattern. Start here |
| **ARIMA** | The next value from the last values and the last errors | One series, short-term connections |
| **Boosted trees** | Turn time into columns: yesterday, a week ago, holiday, price | Many series, and causes you know |
| **Deep learning** | One network for thousands of series | Large amounts of data |
| **Foundation models** | Trained on millions of series, and needs no training on yours | A quick start, or little history |

### Foundation models for time series

They read your history as an LLM reads a prompt, and continue it. Examples are [Chronos-2, TimesFM-3, TiRex-2, Toto 2 and Timestral](https://pasqualepillitteri.it/en/news/26634/time-series-ai-compared-timesfm-chronos-timestral). Licenses differ. Chronos-2 is free to use, while the weights of TimesFM-3 aren't for commercial use.

Are they better? [One comparison in 2026](https://arxiv.org/html/2605.24381v1) found them ahead on traffic data, and boosted trees clearly ahead on energy data (error 0.57 against 1.05). The authors also warn that such models may have *seen* famous test data in training. So try one, against your two simple lines, on *your* data. *Checked January 2027.*

**And a chat model?** It's the wrong tool for the numbers. Let it explain the forecast, or write the code for it.

## Say how sure you are

"578 loaves" is nearly always wrong. "Between 500 and 660, on nine days out of ten" can be used:

- Running out is expensive? Bake toward the upper end.
- Throwing away is expensive? Toward the lower end.

Check the promise, too. Of 100 such ranges, about 90 must contain the truth.

## Metrics

| Metric | In words | Careful |
| --- | --- | --- |
| **MAE** | Average error, in loaves | Can't be compared between products |
| **RMSE** | The same, large errors count more | One odd day dominates |
| **MAPE** | Average error in percent | Breaks when a value is near zero |
| **MASE** | Compared with the simple line | Say which simple line |

## Finding the unusual

The same tools find **anomalies**. Forecast what should happen, and raise an alarm when reality leaves the range. This is how you notice a broken sensor, fraud, or [a service in trouble](../12-sre-for-ai/02-slos-and-error-budgets.md). Ask for several unusual points in a row, or the alarm will cry wolf.

## Common mistakes

- **Missing days** are silently skipped, and the weekly pattern slips.
- **Sold out looks like low demand.** You sold 40 because you had 40.
- **Time zones and clock changes.** One day a year has 23 hours.
- **Forecasting each shop alone,** and wondering why the sum doesn't match the company.
- **Never looking back.** Save each forecast, and compare it a month later.

## Key points

- Beat "same as last season" first. Many projects never do.
- Test by traveling through time, with only what was known then.
- Give a range, and check that it keeps its promise.

---

**Next:** [Cause and effect](12-cause-and-effect.md) · [Section overview](README.md) · [Home](../README.md)
