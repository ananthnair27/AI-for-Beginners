# What is MLOps?

> **In one line:** MLOps is the set of habits and tools that gets a model out of a notebook, into a product, and keeps it correct after that.

## An analogy: a restaurant recipe

A chef invents a wonderful dish on a quiet Sunday. That's the notebook. Serving it 300 times a night, in five towns, with a new supplier for the tomatoes, is another job. You need written recipes, checked ingredients, tasting before plates leave the kitchen, and someone who notices when guests stop finishing their food.

**Where the analogy breaks:** a recipe stays good for years. A model gets worse while nobody touches it, because the world it learned from changes.

## Why normal DevOps isn't enough

Ordinary software changes when somebody changes the code. A machine learning system changes when *any of three things* changes:

| | Software | Machine learning |
| --- | --- | --- |
| **What can change** | Code | Code, **data** and **model** |
| **What you test** | Does it do what we wrote? | Also: is the data normal, and is the model good *enough*? |
| **How it fails** | An error | Often with a confident, wrong answer |
| **What you release** | A program | A program, a model, and the pipeline that makes the model |
| **After release** | Stable until the next change | Can slowly get worse by itself |

So MLOps adds one idea to *continuous integration* (CI, test every change) and *continuous delivery* (CD, release safely): **continuous training** (CT), which means making a new model automatically when it's needed.

## The loop

```mermaid
graph TD
    A["Data: collect, check, version"] --> B["Experiment: try ideas, record each one"]
    B --> C["Pipeline: the same steps, automatically"]
    C --> D["Evaluate: better than the live model?"]
    D -->|"no"| B
    D -->|"yes"| E["Registry: store and approve the model"]
    E --> F["Deploy: shadow, then a few users, then all"]
    F --> G["Monitor: service, data, quality"]
    G -->|"the world has changed"| A
```

## Three levels

Google's [well-known guide](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning) describes three levels. They're good interview material, because they give you a way to say where a team is and what comes next.

| Level | In one sentence | How you recognize it |
| --- | --- | --- |
| **0. Manual** | A person trains in a notebook and hands over a file | A few releases a year. "Which data was this trained on?" has no answer |
| **1. The pipeline is automated** | You release *the pipeline*, and it trains and delivers models itself | New data leads to a new model without handwork. Data and models are checked automatically |
| **2. Changes to the pipeline are automated too** | New code is tested, built and released by CI/CD | Many pipelines, and people try new ideas every day |

**Don't climb for the sake of it.** One model, retrained twice a year, is fine at level 0 with good notes. Move up when the handwork hurts: many models, frequent retraining, or mistakes at handover.

## What you need, and a tool for each

| Need | Question it answers | Example tools |
| --- | --- | --- |
| **Data versions** | What exactly did it learn from? | DVC, lakeFS, Delta Lake or Iceberg |
| **Feature store** | Is this column calculated the same way in training and live? | Feast, Databricks, Vertex AI |
| **Experiment tracking** | Which of my 200 attempts was best, and why? | [MLflow](04-mlflow.md), Weights & Biases |
| **Pipelines** | Can it run without me? | [Kubeflow Pipelines](05-kubeflow.md), Airflow, Dagster, Metaflow |
| **Model registry** | Which version is live, and who approved it? | MLflow, Kubeflow Hub |
| **Serving** | How do other programs ask it? | KServe, vLLM, Ray Serve, BentoML |
| **Monitoring** | Is it still good? | [Prometheus, Grafana](08-prometheus-and-grafana.md), Evidently |

You won't need all of these on day one. A sensible order is: tracking, then a registry, then a pipeline, then monitoring of quality, and a feature store last.

## Training-serving skew

This is the classic MLOps bug, and a favorite question. The model learned from columns calculated one way, and gets them live calculated another way.

*Example:* in training, "purchases in the last 30 days" came from a nightly table. Live, a developer calculated it again in another language, and counted refunds as purchases. No error appears anywhere. The model is just quietly worse.

**Ways out, best first:**

1. Share one piece of code for both.
2. Use a feature store, which does the same as a service.
3. Write down the features used live, and train on *those*.
4. At the very least, compare both for the same customer every day.

## When should a model be retrained?

| Trigger | Good for | Watch out |
| --- | --- | --- |
| **On a schedule** | A steady rhythm, such as weekly | May train for nothing, or too late |
| **New data has arrived** | Labels that come in batches | Check the data first |
| **Quality has dropped** | The best reason | You need true answers, which may take weeks |
| **Inputs have drifted** | An early warning | Drift doesn't always hurt. Look before you train |

Automatic *training* is fairly safe. Automatic *release* needs a gate: the new model must beat the live one on the same fresh test data, in every important group, and there must be a quick way back.

## LLMOps: what changes with language models?

Most teams using LLMs don't train. So the "model" they release is something else:

| MLOps | LLMOps |
| --- | --- |
| You version the data and the model | You version the **prompt**, the model's name, the search index and the tools, *together* |
| One clear score, such as AUC | [Graders, judges and human review](../09-evaluation/README.md) |
| Cost is mostly training | Cost is mostly use, per token |
| Drift in the data | Also: the provider retires or changes the model |
| Features | Context: documents, memory, tool results |
| Ask it privately | Needs [guardrails](../11-guardrails-and-security/README.md), since strangers write the input |

The loop is the same. You still record, test against the live version, release in steps, and watch.

## Who does what?

- **Data scientist or ML engineer:** ideas, features, training, measuring.
- **Data engineer:** reliable, checked data.
- **MLOps or platform engineer:** the paved road that all the others drive on.
- **SRE:** keeps the live service healthy.

In a small company, this is one tired person. Automate what tires them most.

## Key points

- Code, data and model all change, so version and test all three.
- Release the *pipeline*, and let it make the models.
- A gate before release and a way back matter more than any tool.

---

**Next:** [The architecture of training](02-training-architecture.md) · [Section overview](README.md) · [Home](../README.md)
