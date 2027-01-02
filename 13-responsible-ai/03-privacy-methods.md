# Privacy methods: learning without looking

> **In one line:** Leaving out names isn't enough, so there are methods that blur results, train where the data lives, or calculate on data that nobody can see.

## An analogy: an embarrassing survey

You ask 1,000 people whether they've ever stolen something. Nobody will admit it. So: "Flip a coin in secret. Heads, say yes. Tails, tell the truth." Now a "yes" proves nothing about a person. But if 600 people say yes, you can calculate: about 500 said it because of the coin, so 100 of the other 500 stole something, or about 20%. You've learned about the *crowd*, and nothing about *anyone*.

**Where the analogy breaks:** ask the same person the same question 50 times, and the truth shows through. Real methods have to count how often somebody asks.

## Why deleting names isn't enough

Zip code, date of birth and sex: this combination is unique for most people. Researchers have found people again in "anonymous" medical and film data, by comparing it with public lists.

Totals give things away too. From [examples/35_privacy.py](../examples/35_privacy.py), two harmless questions: the sum of all salaries, and the sum of all salaries without the boss.

```text
Total with the boss minus total without the boss:
  exact: 250
  epsilon 10: [98, 87, 108, 125, 87]
  epsilon 1: [100, 321, 96, 128, 229]

The average of 100,000 people, epsilon 1:
  exact 59.998, blurred 59.997
```

Exactly: the boss earns 250. Blurred: you can't tell. And for a large crowd, the blur hardly changes the average.

## Differential privacy

That was it already: **add so much noise that the result would look about the same without you.** Whoever sees the result can't tell whether you took part.

| Part | Meaning |
| --- | --- |
| **Limit each person's influence** | In the example, nobody counts for more than 100. Otherwise one billionaire needs a mountain of noise |
| **Add noise** | Fitting that limit |
| **Epsilon (ε)** | How much may leak? Small is more private. Around 1 is strong. At 10 and above, little is promised |
| **Budget** | Every question uses some of it up. When it's empty, it's over |

Small groups suffer: noise that vanishes among 100,000 people destroys the result for 20.

**For training models** there's **DP-SGD**: limit the influence of each example on each step, and add noise. It costs quality. Google's [VaultGemma](https://arxiv.org/html/2510.15001v1), trained like this with ε of at most 2, was about as good as ordinary models from five years earlier.

## Federated learning

Don't bring the data to the model. Bring the model to the data:

```mermaid
graph TD
    S["Server: shared model"] -->|"model"| A["Hospital A trains with its data"]
    S -->|"model"| B["Hospital B trains with its data"]
    S -->|"model"| C["Hospital C trains with its data"]
    A -->|"only changes"| M["Average of the changes"]
    B -->|"only changes"| M
    C -->|"only changes"| M
    M --> S
```

In the example, three hospitals learn together, and come nearly as far as with all data in one place:

```text
Recovery days = a x dose + b. The truth is a = 2, b = 5
  first hospital alone   a = 1.83, b = 5.03
  all data in one place  a = 2.00, b = 4.91
  federated              a = 2.01, b = 4.87
```

**It isn't private by itself.** The changes to the model can give away parts of the data. So it's combined with differential privacy, and with **secure aggregation**, where the server can see only the sum.

| Across devices | Across organizations |
| --- | --- |
| Millions of phones, often offline | 3 to 100 hospitals or banks |
| Next-word suggestions on a keyboard | Finding tumors, or money laundering |
| Difficult: different devices, little power | Difficult: contracts, and different ways of storing data |

**What's hard:** the data differs from place to place, nobody can look at it to find mistakes, and one participant can poison the model on purpose.

The newest step: for Google's keyboard, the calculation [moved from the phones into sealed computers](https://www.marktechpost.com/2026/10/04/google-research-moves-federated-learning-into-tees-gboard-now-trains-with-externally-verifiable-differential-privacy/) in the cloud. They prove which program they're running, and release only the blurred model. *Checked January 2027.*

## The whole toolbox

| Method | Idea | Price | Ready? |
| --- | --- | --- | --- |
| **Collect less** | What you don't have can't leak | Nothing | Always the first step |
| **Masking** | Replace names before they reach the model | Small. Misses some | Yes |
| **Differential privacy** | Noise hides the individual | Accuracy, above all for small groups | Yes, for statistics. For models, with losses |
| **Federated learning** | Data stays where it is | Much coordination | Yes, with a good reason |
| **[Confidential computing](../06-using-llms/14-how-vendors-protect-your-data.md)** | Sealed computers, whose operator can't look in | Little time. Trust in the chip's maker | Yes |
| **Synthetic data** | Invented people with realistic patterns | Can copy real people, if made carelessly | For tests, yes |
| **Homomorphic encryption** | Calculating with encrypted numbers | Thousands of times slower, or more | For small tasks. Not for LLMs |
| **Secure multi-party computation** | Several parties calculate together, and nobody sees the others' data | Much network traffic | For special cases |

## For LLMs in particular

- **Models remember rare things.** What appears once, and is unusual, can sometimes be drawn out again. Remove duplicates, and take personal data out *before* training.
- **Deleting from a model** is hard. It's called **unlearning**, and it's still research. Another reason to keep personal facts in [a database](../07-rag/06-running-and-fixing-rag.md), and not in the weights.
- **Membership attacks:** "Was this text in the training data?" can sometimes be answered from outside. In medicine, the answer alone is a secret.
- **The boring leak is more common:** prompts in logs, and a [search index without rights](../06-using-llms/14-how-vendors-protect-your-data.md).

## Which one do I need?

1. Can I do without the data? *Then do.*
2. Can I mask it? *Usually enough, when you use a finished model.*
3. Do I publish numbers about people? *Differential privacy.*
4. May the data not leave its place, and do several parties want to learn together? *Federated learning, plus noise.*
5. Don't I trust the operator of the computer? *Confidential computing.*

Most teams are done after step 2. [Flower](https://flower.ai/docs/) and NVIDIA FLARE are well-known tools for federated learning, and [Opacus](https://opacus.ai/) for training with differential privacy.

## Key points

- Data without names isn't anonymous, and totals can give away a person.
- Differential privacy hides the individual in noise, and federated learning leaves data where it is. Together they're strong, and alone each has gaps.
- Start with less data and masking. They solve most cases.

---

**Next:** [section 14. MLOps and the AI platform](../14-mlops-and-the-ai-platform/README.md) · [Section overview](README.md) · [Home](../README.md)
