# Interview questions: MLOps and the AI platform

For ML, platform and infrastructure roles. Draw while you talk, and say what you would leave out.

Say your answer out loud before you open each one. These are short model answers, so add an example of your own.

## Basics

<details><summary>What is MLOps, and how does it differ from DevOps?</summary>

It's the practice of getting models into use and keeping them good. DevOps handles changes in code. In ML, data and the model change too, and quality can fall while nobody changes anything. So MLOps adds data checks, model versions, evaluation gates, continuous training and watching quality.

*Read more:* [What is MLOps?](01-what-is-mlops.md)
</details>

<details><summary>What is the difference between MLflow and Kubeflow?</summary>

MLflow remembers: runs, scores, and which model version is live. Kubeflow runs: notebooks, pipelines, training and tuning on Kubernetes. They work well together, when each pipeline step reports to MLflow. A small team often needs only MLflow and a scheduler.

*Read more:* [Kubeflow: the workshop](05-kubeflow.md)
</details>

<details><summary>Batch or online inference: how do you choose?</summary>

Ask how soon somebody needs the answer, and whether the inputs change in between. Weekly emails are batch: simple, cheap and easy to repeat. Fraud checks are online. A mix is common, such as calculating candidates at night and ordering them live.

*Read more:* [The architecture of inference](03-inference-architecture.md)
</details>

<details><summary>What are metrics, logs and traces for?</summary>

Metrics say that something is wrong and since when. Traces show where in the path of one request. Logs say exactly what happened. For AI, add evaluations, which say whether the answer was right, because the other three can be perfect while it's wrong.

*Read more:* [Observability: knowing what's going on](07-observability-foundations.md)
</details>

<details><summary>What is an LLM gateway, and why have one?</summary>

One door between all applications and all models. It handles keys, budgets, rate limits, fallback, caching, safety checks and tracing once, instead of in each application. The price is a single point of failure that holds every key, so it needs several copies and strict protection.

*Read more:* [The LLM gateway](10-llm-gateway.md)
</details>

## Going deeper

<details><summary>What is training-serving skew, and how do you prevent it?</summary>

A feature is calculated one way in training and another way live, so the model is quietly worse. Share the code, or use a feature store, or train on the features that were logged live. Compare both for the same customers regularly.

*Read more:* [What is MLOps?](01-what-is-mlops.md)
</details>

<details><summary>How do you make a training job survive failures?</summary>

Save complete checkpoints: weights, optimizer, step, position in the data and random state. Notice a stuck job automatically, replace the bad machine, and resume. Choose the saving interval from the time to save and the time between failures. And test it by killing a machine before the long run.

*Read more:* [The architecture of training](02-training-architecture.md)
</details>

<details><summary>What is gang scheduling?</summary>

A job with many workers starts only when all of them can get their GPUs. Without it, two jobs can each hold half of what they need and wait for each other forever. Kubernetes doesn't do it by default. Kueue and Volcano add it.

*Read more:* [The architecture of training](02-training-architecture.md)
</details>

<details><summary>How does continuous batching improve LLM serving?</summary>

Answers have very different lengths. With static batching, the group waits for its longest answer. With continuous batching, a finished request leaves after any token and a waiting one takes its place. So the GPU stays full, and the average wait falls.

*Read more:* [The architecture of inference](03-inference-architecture.md)
</details>

<details><summary>Why would you split prefill and decode?</summary>

Reading a prompt is limited by calculation, and writing by memory speed. On shared machines, a long prompt makes other people's answers stutter. Separate groups can be scaled and tuned separately. The costs are moving the KV cache over a fast network and more complexity, so it pays off only at large scale.

*Read more:* [The architecture of inference](03-inference-architecture.md)
</details>

<details><summary>What is high cardinality, and why does it hurt Prometheus?</summary>

Each combination of label values is stored as its own series. A label such as the user's ID makes millions of them, and memory runs out. Keep labels to a few known values, limit samples per service, and put details into traces.

*Read more:* [Prometheus and Grafana](08-prometheus-and-grafana.md)
</details>

<details><summary>Why can't you average P95 values from several servers?</summary>

A percentile depends on the whole distribution. A server with ten requests would count as much as one with a million. Add up the histogram buckets of all servers, and calculate the percentile once.

*Read more:* [Prometheus and Grafana](08-prometheus-and-grafana.md)
</details>

<details><summary>Head or tail sampling for traces?</summary>

Head sampling decides at the start, so it's cheap, and it throws away most errors. Tail sampling decides when the trace is complete, so you can keep all errors and slow requests. It needs memory, and all spans of a trace must reach the same collector.

*Read more:* [Observability: knowing what's going on](07-observability-foundations.md)
</details>

<details><summary>When do you need Langfuse if you already have Jaeger?</summary>

Jaeger shows where time went across all services. Langfuse understands model calls: prompts and answers, tokens and cost, scores, prompt versions and test sets. Both accept OpenTelemetry, so a collector can feed both. With one small LLM app, Langfuse alone may do.

*Read more:* [Jaeger and Langfuse: two ways to see a request](09-jaeger-and-langfuse.md)
</details>

## Scenarios

<details><summary>A new model is better in total, and you still refuse to release it. Why?</summary>

It may be worse for an important group, slower, more expensive, or better only by luck. I'd look at the gate's results by group, and check the size of the difference against the noise. Then repair the data for that group, or release only where it's better.

*Read more:* [One model through everything](06-one-model-through-everything.md)
</details>

<details><summary>All dashboards are green, and the business says the predictions are nonsense. Where do you look?</summary>

At the data. Compare today's inputs with last week's: missing values, averages, number of rows per source. Then the distribution of predictions, and which model version is live. Go back to the last good output first, and search for the cause afterward. Finally, add a check for it at the start of the pipeline.

*Read more:* [One model through everything](06-one-model-through-everything.md)
</details>

<details><summary>How would you enforce responsible AI across 50 teams?</summary>

Put rules for everybody into the gateway, on by default: masking private data, checks for attacks and harm, logs with rule versions, budgets and an off switch. Leave product rules to the teams, with templates and tests. Keep rights in the tools, since the gateway only sees text. Then measure: how often each rule fires, how often wrongly, and what the red team still gets through.

*Read more:* [Responsible AI in the gateway, and NVIDIA NeMo](11-responsible-ai-and-nemo.md)
</details>

<details><summary>Your main model provider has an outage. What should happen?</summary>

The gateway notices timeouts, stops asking after a few failures, and uses a second provider. That works only if the second was evaluated with our prompts before, and has enough quota. Users may see slightly different answers. An alert informs us, and a dashboard shows the share of fallbacks.

*Read more:* [The LLM gateway](10-llm-gateway.md)
</details>

<details><summary>You start with nothing. What do you build in the first month for a team with three models?</summary>

Tracking and a registry, so we know what's live and how it was made. One scheduled pipeline with data checks and a gate. A dashboard with errors, time and the distribution of predictions, and two or three alerts. No Kubeflow and no feature store yet. I'd say which pain would make me add each of them.

*Read more:* [What is MLOps?](01-what-is-mlops.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
