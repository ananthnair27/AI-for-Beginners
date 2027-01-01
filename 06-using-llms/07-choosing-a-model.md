# Choosing and testing a model

> **In one line:** The best model is the cheapest and fastest one that passes *your* test, so build the test first.

This page names no "best model" on purpose. Any such list would be out of date within months, while the method stays useful.

## An analogy: buying a vehicle

Nobody asks "what's the best vehicle?" It depends on whether you're moving house or commuting. You write down your needs, shortlist a few, compare the specifications, and take a test drive on *your* roads.

## The steps

1. **Write down the need.** What goes in, what should come out, how fast, how private, how much can it cost?
2. **Shortlist three or four.** Include at least one small model.
3. **Read the model cards.** A **model card** is a model's information sheet: what it was built for, its limits, its license, and its test results.
4. **Test on your own examples.**
5. **Choose the cheapest one that passes.** Then repeat when new models appear.

```mermaid
graph LR
    A["Write down the need"] --> B["Shortlist 3 or 4"]
    B --> C["Read the model cards"]
    C --> D["Test on your examples"]
    D --> E{"Which pass?"}
    E --> F["Take the cheapest and fastest one"]
    F -.->|"when new models appear"| B
```

## What to compare

| Question | Why it matters |
| --- | --- |
| Quality on your task | The one that counts most |
| Speed: time to first token, and tokens per second | People notice delays |
| Price for input and output tokens | Output usually costs more |
| Context window | Must fit your documents |
| Modalities | Do you need images or audio? |
| Tool calling | Essential for agents |
| Languages | Quality varies a lot |
| Hosting and privacy | Where does your data go, and is it kept? |
| License | Is commercial use allowed? |

## Small or large?

**Small language models (SLMs)**, usually up to roughly 10 billion parameters, can run on a laptop or phone. They're fast, cheap and private, and do well on narrow tasks. **Large models** handle broad knowledge and harder reasoning.

You can use both. **Routing** sends easy requests to a small model and hard ones to a large model.

## Benchmarks: useful, with care

Public benchmarks help with a shortlist, but:

- **Contamination:** the test questions may have been in the training data.
- **Saturation:** when every model scores 95%, the test no longer separates them.
- **Mismatch:** passing a law exam says little about writing your support replies.

**Arena-style rankings**, in which people vote between two anonymous answers, measure what people *like*. That isn't always what is correct.

## Build your own test

You need a set of realistic inputs and a way to score the outputs. This is called an **eval**.

1. Collect 20 to 50 real examples. Include easy, hard and strange ones.
2. Write down what a good answer must contain.
3. Score each model on all of them.
4. Keep the set, and run it again whenever you change the model or the prompt.

### Ways to score

| Method | Good for | Watch out for |
| --- | --- | --- |
| **Exact match, or code checks** | Labels, numbers, JSON, working code | Too strict for free text |
| **BLEU and ROUGE** | Translation and summaries. They count shared word sequences | A good paraphrase scores badly |
| **Embedding similarity** | Same meaning in different words | "Is allowed" and "is not allowed" can look very close |
| **LLM as a judge** | Tone, helpfulness, faithfulness | It has biases, such as favoring longer answers. Check it against people |
| **Human review** | The final word | Slow and costly |

Use code checks wherever you can, an LLM judge where you can't, and people to check the judge.

**Perplexity** is another measure you'll see. It says how surprised a model is by real text, and lower is better. It's useful while training, and says little about how helpful the answers are.

[Section 9](../09-evaluation/README.md) turns this into a full method.

**Where it will run** narrows the choice as well. See [Where should the model run?](13-where-should-the-model-run.md)

## Key points

- Define the job before looking at models.
- Twenty of your own examples tell you more than any leaderboard.
- Keep the test, because you'll change models again.

---

**Next:** [AI cloud platforms: Microsoft, Amazon and Google](08-cloud-ai-platforms.md) · [Section overview](README.md) · [Home](../README.md)
