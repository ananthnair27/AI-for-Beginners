# 14. MLOps and the AI platform

How models are trained, served, watched and protected, as one system. This is the section to read if you want to *build the machinery* behind AI, or explain it in an interview.

**You need:** [section 10](../10-production/README.md), and the basics of [containers and Kubernetes](../10-production/04-containers-and-kubernetes.md). Sections [11](../11-guardrails-and-security/README.md) and [12](../12-sre-for-ai/README.md) help.

```mermaid
graph TD
    A["MLOps: the habits"] --> B["Training"]
    A --> C["Inference"]
    B --> D["MLflow remembers, Kubeflow runs"]
    C --> E["Gateway: one door, with responsible AI"]
    D --> F["Observability: Prometheus, Grafana, Jaeger, Langfuse"]
    E --> F
```

## Lessons

1. [What is MLOps?](01-what-is-mlops.md)
2. [The architecture of training](02-training-architecture.md)
3. [The architecture of inference](03-inference-architecture.md)
4. [MLflow: the lab notebook](04-mlflow.md)
5. [Kubeflow: the workshop](05-kubeflow.md)
6. [One model through everything](06-one-model-through-everything.md)
7. [Observability: knowing what's going on](07-observability-foundations.md)
8. [Prometheus and Grafana](08-prometheus-and-grafana.md)
9. [Jaeger and Langfuse: two ways to see a request](09-jaeger-and-langfuse.md)
10. [The LLM gateway](10-llm-gateway.md)
11. [Responsible AI in the gateway, and NVIDIA NeMo](11-responsible-ai-and-nemo.md)
12. [Observability best practices](12-observability-best-practices.md)

Interested in observability only? Lessons 7 to 9 and 12 stand on their own.

## Labs

[The labs](../labs/README.md) contain everything you need to try this on your own computer, without an API key.

## Check yourself

<details><summary>What does continuous training add to CI and CD?</summary>

New models are made automatically when data or quality changes, even if nobody has changed the code.
</details>

<details><summary>In one sentence each: what do MLflow and Kubeflow do?</summary>

MLflow records experiments and knows which model version is live. Kubeflow runs the steps of machine learning on Kubernetes.
</details>

<details><summary>Why shouldn't a user ID be a label in Prometheus?</summary>

Each value makes a new series to store. With a million users, Prometheus runs out of memory. Put the ID in traces.
</details>

<details><summary>What can a gateway not check?</summary>

Whether this user may see that piece of data. It only sees text. Rights belong in the application and its tools.
</details>

## What goes wrong?

The [gotchas of this section](gotchas.md): mistakes that are easy to make and hard to see, how you notice them, and what to do.

## How is it built?

[Two viewpoints](two-viewpoints.md) shows how these ideas look to a software developer and to a platform engineer.

## Going to an interview?

Try the [interview questions for this section](interview-questions.md). They go further than the ones above.
