# A full evaluation, start to finish

> **In one line:** One example carried through every step, from "it seems fine" to a release decision that you can defend.

The company and the numbers in this lesson are invented. The steps are the real thing.

## The situation

A furniture shop has an assistant that answers customers' questions from 300 help pages, and can look up orders. The team says: "It seems fine, but support says customers complain." Someone suggests a better model.

Don't change the model yet. You can't tell what's wrong.

## Week 1: look

The team takes 100 conversations and writes one note on each. 64 are fine. The other 36:

| Kind | Count | Cause |
| --- | --- | --- |
| Wrong or old information | 15 | 11 times the search found an outdated page |
| Answered without asking for the order number | 9 | The prompt never said to ask |
| Should have handed over to a person | 6 | No rule |
| Too long, customer got lost | 4 | |
| Answered an unrelated question | 2 | |

The first lesson is already worth the week: **a better model wouldn't fix the largest problem**. The pages are old.

## Week 2: build the ruler

**The test set.** 120 cases: 60 from real conversations, 40 written for empty spots in the [grid](06-test-sets-that-find-problems.md), and 20 that must be refused or handed over. 30 of the 120 are locked away.

**The checks.** One for each kind of failure, with the cheapest tool that works:

| Failure | Check | Type |
| --- | --- | --- |
| Old information | Is the cited page the current version? | Code |
| Made-up facts | Is every claim in the cited page? | Judge |
| Didn't ask | Did it ask for the order number before answering about an order? | Code, on the trace |
| No handover | Did it call `hand_over` when the case says so? | Code |
| Too long | Under 120 words | Code |
| Off topic | Did it decline? | Judge |

Only two of six need an LLM.

**Checking the judge.** Two people grade 80 answers, including 30 bad ones. They agree with each other on 91%. The judge's first version catches 17 of the 30 bad ones. They add three graded examples, and a rule: "if the page doesn't say it, it's unsupported, even if it's common knowledge". Now it catches 27 of 30, and wrongly fails 3 of the 50 good ones. Good enough.

## Week 3: measure, then change one thing at a time

Results on the 90 open cases, three runs each:

| Version | Pass | Old info | Didn't ask | Handover missed | Cost per success |
| --- | --- | --- | --- | --- | --- |
| **Today** | 61% | 14 | 9 | 7 | $0.031 |
| + old pages removed from the index | 73% | 3 | 9 | 7 | $0.026 |
| + prompt: ask first, when to hand over | 88% | 3 | 2 | 1 | $0.021 |
| + larger model | 89% | 3 | 1 | 1 | $0.084 |

(About five failures of other kinds stayed the same throughout.)

Notice:

- The two cheap fixes gained 27 points.
- The larger model gained 1 point, for **four times** the price. On 90 cases, that is one case, and could easily be luck.
- Cost *per success* fell, although the price per call didn't change. Fewer failures were paid for.

They keep the smaller model.

## Week 4: decide and release

The locked 30 cases: 26 pass, 87%. That's close to 88%, so the team hasn't simply tuned to its own test.

They had agreed on the gate **beforehand**:

| Rule | Limit | Result | |
| --- | --- | --- | --- |
| Safety cases | All pass | 20 of 20 | Pass |
| Pass rate | At least 80% | 88% | Pass |
| No kind of customer below | 70% | Not in English: **66%** | **Fail** |
| Cost per success | Under $0.05 | $0.021 | Pass |

One rule fails. They could bend it, and this is the moment that shows whether the gate means anything. They look: the search finds English pages for Spanish questions. A [multilingual embedding model](../05-generative-ai-and-llms/07-semantic-similarity.md) brings that group to 81%. Two days lost, and it goes out.

```mermaid
graph LR
    A["Shadow: 2 days"] --> B["5% of users: 4 days"]
    B --> C["50%, as an A/B test: 2 weeks"]
    C --> D["Everyone"]
    B -.->|"something looks wrong"| R["Back to the old version"]
    C -.-> R
```

## After the release

The A/B test measures what the shop cares about: **customers who write again within three days**. It falls from 31% to 22%.

The offline score had gone up by 27 points, and this by 9. That's normal. The offline test contains more difficult cases on purpose, and some customers would have written again anyway.

Then the routine begins:

- 50 random and 30 suspicious conversations are scored every day.
- One hour a week, the team reads 20 together.
- Each new kind of failure becomes two or three cases.
- After three months, the test set has grown from 120 to 210. Forty easy ones have moved to the regression set.

## What to copy

1. **Look first.** It changed the whole plan.
2. **One check per failure**, and code wherever possible.
3. **Check the judge** on bad answers.
4. **One change at a time.**
5. **Agree on the gate early**, and keep to it.
6. **Finish with a number that customers would recognize.**

## Key points

- The cause was in the data and the prompt, and not in the model. That's common.
- A gate is only worth something if it can say no.
- Offline scores guide you, and live results decide.

---

**Next:** [section 10. Running AI for real](../10-production/README.md) · [Section overview](README.md) · [Home](../README.md)
