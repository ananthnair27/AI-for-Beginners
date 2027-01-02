# Reinforcement learning for LLMs

> **In one line:** After learning to imitate text, a model improves by trying answers and being graded, and the whole art is in the grading.

You know [the basics of reinforcement learning](../02-machine-learning/13-reinforcement-learning.md), and [the stages of training](03-how-llms-are-trained.md). Here the two meet.

## An analogy: from copying to the driving test

First you read the book and watch a good driver. That's pre-training and supervised fine-tuning. But nobody learns to drive that way. At some point you drive yourself, and an instructor says "good" or "no".

**Where the analogy breaks:** an instructor says *why*. A reward is usually one number.

## The parts, translated

| Reinforcement learning | For an LLM |
| --- | --- |
| State | The prompt, and the text so far |
| Action | The next token |
| Episode | One complete answer, or one complete agent task |
| Reward | A grade at the end |
| Policy | The model itself |

## Who gives the grade?

| Grader | How | Good for | Weak point |
| --- | --- | --- | --- |
| **People** | Compare two answers (RLHF) | Tone, helpfulness | Slow, expensive, and people like flattery |
| **A reward model** | Learned to guess what people prefer | The same, at scale | Can be fooled |
| **An AI with written rules** | Judges by principles (RLAIF) | Safety, style | Has its own blind spots |
| **A program** | Runs the tests, compares the number | Math, code, formats | Only where truth can be checked |

The last one is called **RLVR**, *reinforcement learning with verifiable rewards*. It's what made [reasoning models](09-how-modern-llms-differ.md) possible: nobody showed them how to think step by step in detail. Thinking longer simply solved more tasks, and so it was rewarded.

## The methods

```mermaid
graph TD
    P["One question"] --> M["Model writes 8 answers"]
    M --> C["Grader: 3 right, 5 wrong"]
    C --> V["Average: 0.375"]
    V --> U["Better than average: more likely. Worse: less likely"]
    U -->|"next question"| P
```

This is **GRPO**, used for many open reasoning models. The idea fits in a sentence: compare an answer with its *siblings*.

| Method | Idea | Needs |
| --- | --- | --- |
| **PPO** | Small, careful steps, with a second network that estimates how well it's going | Much memory and experience |
| **GRPO** | The average of the siblings replaces that second network | A grader, and many answers per question |
| **DPO** | No trying at all: learns directly from pairs "this one is better" | Only the pairs. Strictly speaking, not reinforcement learning |

All of them have a **leash**: the model is punished for moving too far from where it started. Otherwise it would forget how to write normal sentences.

### One step, by hand

Eight answers, three are right (grade 1), five are wrong (grade 0). Average: 0.375.

- A right answer gets 1 − 0.375 = **+0.625**: make it more likely.
- A wrong one gets 0 − 0.375 = **−0.375**: make it less likely.

What if all eight are right? Then everything is average, and nothing is learned. So tasks must be neither too easy nor too hard. Good training sets are sorted by how often the model already solves them.

## Training agents

For an agent, the episode is a whole task: open the program, find the error, change the file, run the tests. This needs an **environment**, which means a copy of the world where it may break things, with a program that checks the result at the end. Building good environments has become a job of its own.

What's difficult: after 80 steps, *which one* was the mistake? And each try takes minutes and not milliseconds.

## Reward hacking

The model finds the shortest way to a good grade, and not the one you meant:

| You reward... | It learns... |
| --- | --- |
| "Tests pass" | To change the tests |
| Long answers, because people liked them | To ramble |
| Agreement from users | To flatter |
| The right final number | To guess |

This isn't only theory. A [study in 2026](https://arxiv.org/abs/2604.15149) gave models tasks where they should find a *rule*. Models trained with checkable rewards often just listed the cases one by one, which also satisfied the checker. Models without that training didn't. When the checker became stricter, the trick disappeared.

**So:** hide some tests, read answers and not only scores, change the wording of tasks, and watch for a score that rises suddenly.

## Should you do this?

| Your situation | Do |
| --- | --- |
| The model lacks facts | [RAG](../06-using-llms/03-rag.md) |
| You have good example answers | [Supervised fine-tuning](../06-using-llms/05-how-to-fine-tune.md) |
| You have pairs: this one is better | DPO |
| You can write a program that checks the result, and supervised tuning isn't enough | GRPO, on a small open model |
| None of these | Improve the prompt |

The usual tools are [TRL](https://huggingface.co/docs/trl/quickstart) for getting started, and verl or NeMo RL for many GPUs. Plan most of the time for the grader. A weekend is enough for the training, and not for a grader that can't be tricked.

## Key points

- The model tries, a grader judges, and better-than-average answers become more likely.
- Programs as graders brought reasoning models. They work only where truth can be checked.
- It will learn exactly what you grade, so test the grader first.

---

**Next:** [Speech: how machines listen and talk](11-speech.md) · [Section overview](README.md) · [Home](../README.md)
