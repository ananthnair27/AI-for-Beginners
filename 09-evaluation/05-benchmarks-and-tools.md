# Benchmarks and tools

> **In one line:** Benchmarks help you make a shortlist, your own evals make the decision, and tools save you from building the plumbing.

## What a benchmark is

A public test that many models take, so that they can be compared. Like school exams, they're useful, imperfect, and open to cramming.

Where a benchmark belongs in your decision:

```mermaid
graph LR
    A["Hundreds of models"] -->|"benchmarks"| B["A shortlist of 3 or 4"]
    B -->|"your own test set"| C["One choice"]
    C -->|"real users"| D["Proof"]
```

## Well-known ones

| Area | Benchmark | What it tests |
| --- | --- | --- |
| **Knowledge** | MMLU, MMLU-Pro | Exam questions across many subjects |
| **Expert reasoning** | GPQA, Humanity's Last Exam | Very hard questions written by specialists |
| **Abstract puzzles** | ARC-AGI | Spotting a new rule from a few examples |
| **Coding** | SWE-bench family | Fixing real issues in real projects |
| **Command line** | Terminal-Bench | Completing tasks in a terminal |
| **Customer service agents** | τ-bench family | Following a policy while using tools |
| **Computer use** | OSWorld | Operating a desktop |
| **General assistants** | GAIA | Questions needing search, files and several steps |
| **Embeddings** | MTEB | Search and similarity |
| **Human preference** | Arena-style rankings | Which of two answers people like more |

## Why you can't take scores at face value

- **Saturation.** When everyone scores 95%, the test no longer separates them.
- **Contamination.** The questions, or the answers, were in the training data.
- **Faulty questions.** Tests contain errors, so some right answers are marked wrong.
- **The harness counts.** For agents, the score belongs to the model *plus* the tools and prompts around it.
- **Self-reporting.** Companies publish the results that flatter them.

> **A telling example.** In February 2026, OpenAI [stopped reporting SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), until then the standard coding test, citing flawed tests and contamination. Later reviews found that several agent benchmarks, including GAIA and the original OSWorld set, [no longer separate the best systems](https://decodethefuture.org/en/ai-agent-benchmarks-2026/). Newer versions replace them, and will age too. *Checked January 2027.*

### Questions to ask about any score

1. Who ran it?
2. Which version of the benchmark?
3. One attempt or many? Pass@k or pass^k?
4. How big is the margin of error?
5. What did it cost to get that score?
6. Does this test look anything like my task?

## Evaluation tools

A spreadsheet and a short script are a fine start. When you outgrow them:

| Tool | Known for | Open source? |
| --- | --- | --- |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | Comparing prompts and models from the command line, and attack testing | Yes |
| [DeepEval](https://github.com/confident-ai/deepeval) | Feels like ordinary unit tests in Python | Yes |
| [Ragas](https://github.com/vibrantlabsai/ragas) | RAG metrics | Yes |
| [Inspect](https://github.com/UKGovernmentBEIS/inspect_ai) | Serious agent and safety evals in sandboxes, from the UK AI Security Institute | Yes |
| [MLflow](https://github.com/mlflow/mlflow) | Tracking experiments for classic ML *and* LLMs | Yes |
| [Langfuse](https://github.com/langfuse/langfuse) | Traces and evals together, can be self-hosted | Mostly |
| [Arize Phoenix](https://github.com/Arize-ai/phoenix) | Traces and evals built on OpenTelemetry | Source available |
| [Opik](https://github.com/comet-ml/opik) | Traces and evals | Yes |
| LangSmith, Braintrust | Polished commercial platforms | No |

> **Changing quickly.** In 2026, OpenAI [announced it was acquiring Promptfoo](https://openai.com/index/openai-to-acquire-promptfoo/), which stays open source, and Langfuse joined ClickHouse. OpenAI also [closed its own hosted evals product](https://www.evalshift.dev/blog/best-llm-evaluation-tools). Keep your test cases in plain files that you own, so that moving is easy. *Checked January 2027.*

### How to choose

- **Mostly prompts?** Promptfoo.
- **Python team that loves unit tests?** DeepEval.
- **RAG?** Ragas or DeepEval.
- **Need traces from live use as well?** Langfuse, Phoenix, Opik, or a commercial platform.
- **Already using Databricks or MLflow?** Start there.

## Key points

- Use benchmarks to shortlist, never to decide.
- Ask who ran it, which version, and how many attempts.
- Own your test data. Tools come and go.

---

**Next:** [Test sets that find problems](06-test-sets-that-find-problems.md) · [Section overview](README.md) · [Home](../README.md)
