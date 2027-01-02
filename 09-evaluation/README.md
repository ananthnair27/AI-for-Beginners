# 9. Evaluating AI systems

How do you know it works? Not "it looked good when I tried it", but *know*. Teams that can measure quality improve quickly, and teams that can't argue about opinions.

**You need:** [is the model any good?](../02-machine-learning/04-evaluating-models.md), and [section 8](../08-agentic-ai/README.md) for the agent parts.

## Lessons

1. [Building an evaluation](01-building-an-evaluation.md): test sets, graders, and how sure you can be
2. [LLM metrics](02-llm-metrics.md): what each one measures, and when to use it
3. [LLM as a judge](03-llm-as-a-judge.md): using a model to grade a model
4. [Testing agents](04-testing-agents.md): results, paths and reliability
5. [Benchmarks and tools](05-benchmarks-and-tools.md): reading leaderboards, choosing software
6. [Test sets that find problems](06-test-sets-that-find-problems.md): the grid, tags, and made-up cases
7. [Is the difference real?](07-is-the-difference-real.md): comparing in pairs, and checking the judge
8. [Conversations and live traffic](08-conversations-and-live-traffic.md): simulated users, sampling, A/B tests
9. [A full evaluation, start to finish](09-a-full-evaluation.md): one example through every step

## Where each kind of evaluation lives

| You're evaluating | Go to |
| --- | --- |
| A classifier, a forecast, a recommender | [Metrics in depth](../02-machine-learning/05-metrics-in-depth.md) |
| Whether a new ML model beats the old one | [Comparing models fairly](../02-machine-learning/06-comparing-models-fairly.md) |
| A RAG system | [RAG metrics](../07-rag/04-rag-metrics.md) |
| LLM answers in general | This section, lessons 1 to 3 |
| An agent | [Testing agents](04-testing-agents.md) |
| A live system | [Monitoring and tracing](../10-production/03-monitoring-and-tracing.md) |

## Check yourself

<details><summary>Why test an agent several times on the same task?</summary>

Its behavior varies from run to run. One success could be luck, so what you want is a success rate.
</details>

<details><summary>Version A passes 41 of 50 tests, version B passes 44. Is B better?</summary>

You can't tell yet. With 50 tests, a difference of 3 is well within the range of chance. Look at which cases changed, and use more tests.
</details>

<details><summary>Why is a high BLEU score not proof of a good summary?</summary>

BLEU counts shared word sequences. A summary can share many words and get a key fact backward, or use different words and be excellent.
</details>

<details><summary>What must you do before trusting an LLM judge?</summary>

Compare its grades with those of people on a sample, and check that they agree often enough for your purpose.
</details>

## What goes wrong?

The [gotchas of this section](gotchas.md): mistakes that are easy to make and hard to see, how you notice them, and what to do.

## How is it built?

[Two viewpoints](two-viewpoints.md) shows how these ideas look to a software developer and to a platform engineer.

## Going to an interview?

Try the [interview questions for this section](interview-questions.md). They go further than the ones above.
