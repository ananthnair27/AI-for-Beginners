# From data to a working model

> **In one line:** Training is one short step in a longer process, and most of the work and most of the mistakes are in the data.

## The lifecycle

```mermaid
graph LR
    A["Define the problem"] --> B["Collect data"]
    B --> C["Explore and clean"]
    C --> D["Split"]
    D --> E["Train"]
    E --> F["Evaluate"]
    F -->|"not good enough"| C
    F -->|"good enough"| G["Deploy"]
    G --> H["Monitor"]
    H -->|"the world changed"| B
```

It is a loop, not a line. Expect to go round several times.

### 1. Define the problem

Start with the decision you want to improve. "Use AI on our customer data" isn't a problem. "Predict which customers will cancel next month, so that we can call them" is one. Also decide what a good result would be, and what you do today, so you have something to beat.

### 2. Collect data

Ask where it came from, whether you're allowed to use it, and who is missing from it.

[Section 3](../03-data-engineering/README.md) explains how data gets collected, moved and looked after.

### 3. Explore and clean

Look at the data before you model it. This is called **exploratory data analysis (EDA)**. Typical findings:

- **Missing values.** Is the age blank because nobody asked, or because the person refused?
- **Outliers.** A customer aged 212 is a typing error. A very large order might be real.
- **Duplicates.** The same record twice counts double.
- **Imbalance.** 99% of one class and 1% of the other.

### 4. Split

Never test on data the model has trained on. Divide it first:

| Set | Typical share | Used for | Like... |
| --- | --- | --- | --- |
| **Training** | 70 to 80% | Learning the parameters | Homework |
| **Validation** | 10 to 15% | Choosing settings, comparing models | Mock exam |
| **Test** | 10 to 15% | One final honest score | The real exam |

If you keep adjusting the model after looking at the test score, the test set has become another mock exam, and your score can't be trusted.

With little data, use **cross-validation**: cut the data into, say, five parts, train on four, check on the fifth, and rotate until each part has had a turn. Then average the scores.

### 5. Train, evaluate, deploy, monitor

Training was covered in [the first lesson](01-how-a-model-learns.md), and evaluation is [the next one](04-evaluating-models.md). Deployment puts the model where people can use it. Then you watch it, because models go stale.

## Two problems that catch everyone

### Data leakage

Leakage means the model sees information in training that it won't have in real use. It looks brilliant in testing and then fails.

> A hospital model predicts pneumonia very well. It turns out the scans carry a mark showing which hospital took them, and one hospital treats sicker patients. The model learned to read the mark, not the lungs.

Ask of every input: **would I really know this at the moment of prediction?** If the score looks too good to be true, suspect leakage first.

### Drift

The world moves and the model doesn't.

- **Data drift:** the inputs change. Your app launches in a new country.
- **Concept drift:** the meaning changes. Spammers invent new tricks, so what counts as spam shifts.

The cure is monitoring and regular retraining.

## Key points

- Better data usually beats a cleverer algorithm.
- Keep the test set locked away until the end.
- A model starts ageing the day it is deployed.

---

**Next:** [Is the model any good?](04-evaluating-models.md) · [Section overview](README.md) · [Home](../README.md)
