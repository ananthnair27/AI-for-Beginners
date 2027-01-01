# Is the difference real?

> **In one line:** Before you say that version B is better, compare the two case by case and ask how often luck alone would give this result.

## An analogy: two coins

You flip two coins ten times each. One shows six heads, the other four. Is the first a better coin? Nobody would say so. Yet teams release a new prompt because it scored 84% and the old one 80%, on 50 cases. That's a difference of two cases.

**Where the analogy breaks:** coins have no memory of each other. Two versions of your system answer the *same* questions, and we can use that.

## Compare pairs, not averages

Put each case in one of four boxes:

| | B passes | B fails |
| --- | --- | --- |
| **A passes** | 142 | **8** broken by B |
| **A fails** | **22** fixed by B | 28 |

The 142 and the 28 tell you nothing about which is better. All the news is in the other two boxes: **22 fixed, 8 broken**.

[`20_compare_two_versions.py`](../examples/20_compare_two_versions.py) works through it:

```text
A: 150/200 = 75%   plausible range 69% to 80%
B: 164/200 = 82%   plausible range 76% to 87%

B fixed 22 cases and broke 8
chance of a split this uneven by luck: 0.016
gain: +7.0%   plausible range +1.5% to +12.5%
```

Look at the first two lines only, and the ranges overlap. You'd conclude "can't tell". Look at the pairs, and it's fairly clear: if the two were equally good, a split of 22 to 8 or worse would appear in only 1.6% of such tests.

- The **sign test** asks: if each changed case were a coin flip, how unusual is this? (**McNemar's test** is its close relative.)
- The **bootstrap** draws 200 cases from your 200 again and again, with repeats allowed, and watches how the gain moves. It works for nearly any metric.

Read the gain honestly: "B is better, probably by somewhere between 1.5 and 12.5 points." Not "B is 7% better".

Then **read the 8 broken cases**. If one of them is a safety problem, the statistics don't matter.

## Two kinds of randomness

```mermaid
graph TD
    A["Why would the score change if I ran it again?"] --> B["Different cases"]
    A --> C["The same case, answered differently"]
    B --> D["Cure: more cases"]
    C --> E["Cure: run each case several times"]
```

If you have budget for 600 runs, 200 cases three times each is often a good balance. Use the *average per case*. Three runs of one case aren't three independent cases, and counting them as 600 makes you far too sure of yourself.

The same trap appears when **cases belong together**: ten questions about one document, or five turns of one conversation. They tend to succeed and fail as a group. Count documents or conversations, and not questions. Statisticians call this *clustering*.

Anthropic's [guide to statistics for evals](https://www.anthropic.com/engineering/statistical-approach-to-model-evals) makes the same recommendations: report the error, compare in pairs, mind the groups, and work out the size of the test beforehand.

## Looking at many things at once

Check 20 metrics, and on average one will "improve" by pure luck at the usual 5% level. Protect yourself:

1. Choose **one** main metric before you run.
2. Choose two or three **guardrails** that must not get worse, such as safety, cost and time.
3. Treat everything else as ideas for the next test.

## Can you trust the ruler?

If an LLM judge gives the scores, its mistakes are in them too. The same script checks a judge against a person, on 100 answers:

```text
judge agrees with a person on 88% of 100 answers, kappa 0.44
but it noticed only 6 of the 15 bad answers
```

88% sounds fine. But most answers are good, so saying "pass" is usually right. **Kappa**, which removes luck, is only 0.44. And it missed 9 of 15 bad answers.

Always look at the two kinds of mistake separately:

| | Calculation | Result |
| --- | --- | --- |
| Good answers that it passes | 82 of 85 | 96% |
| Bad answers that it catches | 6 of 15 | **40%** |

### Correcting for a known error

Say this judge passes 91% of a new batch. What's the true rate? You know that it passes 96% of good answers and 60% of bad ones, so:

```text
true rate = (91% - 60%) ÷ (96% - 60%) = 86%
```

That works for an *average*, if the new batch resembles the one you checked. It can't tell you which single answers are wrong. And with a judge this weak, it's better to improve the judge.

## What to write in the report

> Prompt v14 against v13, test set v6, 200 cases, 3 runs each. 75% to 82%. Gain 7 points (plausible range 1.5 to 12.5). Fixed 22, broke 8, none of them about safety. Cost per success down 4%. Recommendation: release to 5% of users.

Five lines, and nobody has to ask a follow-up question.

## When you can skip this

- The difference is huge: 40% to 85%.
- It's a safety rule. One failure is one too many.
- You're exploring, and will test properly later.

## Key points

- Compare versions on the same cases, and count what was fixed and what was broken.
- Report a range, and not a single number.
- Check the judge on the *bad* answers. That's where it fails.

---

**Next:** [Conversations and live traffic](08-conversations-and-live-traffic.md) · [Section overview](README.md) · [Home](../README.md)
