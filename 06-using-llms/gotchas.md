# Gotchas: Using LLMs

> **In one line:** The call is easy. What surprises people is everything that changes around it: model, prices, limits and input.

A *gotcha* is a mistake that is easy to make and hard to see. Each one here has the sign you'd notice, and a way out.

## The one that costs the most: the best of many

You try 20 prompts on 50 questions and keep the winner. Suppose all of them are equally good, and right 80% of the time:

```text
   best of  1: scores 80%
   best of  5: scores 86%
   best of 20: scores 90%
```

Ten points better, and **nothing** has improved. The winner was lucky on *these* 50 questions. (From [`50_gotchas.py`](../examples/50_gotchas.py).) Keep a second set of questions that you never look at while trying, and measure the winner there. This is also true for models, settings and examples.

## Prompts

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **A prompt mended for one case** | That case works, and three others break | Run all test cases after each change. [A prompt, improved step by step](11-a-prompt-step-by-step.md) |
| **"Don't do X"** | It does X | Say what to do instead, and show an example. [Prompting](01-prompting.md) |
| **Examples teach too much** | All answers have the length or mood of your examples | Vary what shouldn't matter. [Prompting](01-prompting.md) |
| **Rules that contradict each other** | It obeys a different one each day | Read the whole prompt aloud now and then, and delete. [A prompt, improved step by step](11-a-prompt-step-by-step.md) |
| **Text from users mixed with instructions** | A review "orders" the model around | Mark what is data, and limit what the model may do. [Building an LLM application](10-building-an-llm-application.md) |
| **Moved to another model unchanged** | Worse, though the new model is better | Test the prompt again, and simplify it first. [Choosing and testing a model](07-choosing-a-model.md) |

## Calls

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **A name without a version** | Answers change on a day without a release | Name the exact version, and note its end date. [Choosing and testing a model](07-choosing-a-model.md) |
| **A cut answer treated as complete** | Broken JSON, or half a contract | Check the reason for stopping, each time. [Structured output: answers a program can use](09-structured-output.md) |
| **Valid format, wrong content** | All fields filled, the date is invented | The format is enforced, the truth isn't. Allow "unknown". [Structured output: answers a program can use](09-structured-output.md) |
| **Retrying everything** | A bad request is sent five times | Retry only what can recover, with growing pauses. [Building an LLM application](10-building-an-llm-application.md) |
| **No time limit** | One slow call blocks a page for ten minutes | Set one for connecting and one for the whole answer. [Building an LLM application](10-building-an-llm-application.md) |
| **The key in the app or in Git** | A bill from strangers | Keep keys on the server, limit them, and change one that leaked. [Building an LLM application](10-building-an-llm-application.md) |

## Money

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Output costs more than input** | Cheap in the calculation, expensive on the bill | Calculate both, and limit the length. [Choosing and testing a model](07-choosing-a-model.md) |
| **Thinking is billed as well** | A short answer, 4,000 tokens | Look at the usage numbers. Lower the effort for easy tasks. [Thinking effort and batch jobs](15-thinking-effort-and-batch-jobs.md) |
| **Cache never hits** | A date at the start of the prompt changes each time | Fixed text first, changing text last. [Building an LLM application](10-building-an-llm-application.md) |
| **Reserved for the peak** | You pay all night | Reserve the base, and let peaks overflow. [LLM deployment models](16-llm-deployment-models.md) |

## Fine-tuning and your own models

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Fine-tuning to teach facts** | Right tone, invented facts | Facts come from search. Tuning is for behavior. [Fine-tuning and shrinking models](04-fine-tuning.md) |
| **Tuned model without comparison** | Worse than a good prompt, and nobody knows | Compare with the best prompt on the same test. [How to fine-tune, step by step](05-how-to-fine-tune.md) |
| **Wrong chat template** | A good open model talks nonsense | Use the template that came with it. [Hugging Face](06-hugging-face.md) |
| **"Open" isn't always free to use** | The lawyers stop the launch | Read the license before you build. [Hugging Face](06-hugging-face.md) |
| **Code from a model's page** | Loading a model runs unknown programs | Use safe formats, and don't switch on remote code without reading it. [Hugging Face](06-hugging-face.md) |
| **"They don't train on our data"** | True, but it's stored for 30 days, or in another region | Training, storage and place are three questions. [How vendors protect your data](14-how-vendors-protect-your-data.md) |

## Before you move on, check

- [ ] A second set of questions, untouched while trying.
- [ ] Exact versions, with an end date in the calendar.
- [ ] Every call has a time limit, and we look at why it stopped.
- [ ] The bill is calculated with output, thinking and retries.
- [ ] All test cases run after each change of the prompt.

Found another one? [Add it](../CONTRIBUTING.md).

---

[All gotchas](../GOTCHAS.md) · [Two viewpoints](two-viewpoints.md) · [Interview questions](interview-questions.md) · [Section overview](README.md) · [Home](../README.md)
