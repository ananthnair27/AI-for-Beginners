# One model through everything

> **In one line:** Follow one churn model from a question at a gym to a Monday morning alarm, and see what each tool adds.

**The wish:** a chain of gyms wants to call members who are likely to leave, *before* they do. The team has 200 calls a week. It's the same problem as in [A project, start to finish](../02-machine-learning/09-a-project-start-to-finish.md), seen here from the system side.

## The map

```mermaid
graph TD
    subgraph Data
        A["Visits, payments, contracts"] --> B["Nightly job: checked features, with a date"]
    end
    subgraph Training["Training: Kubeflow Pipelines, every Sunday"]
        C["Check the data"] --> D["Train"]
        D --> E["Compare with the champion"]
    end
    subgraph Memory["Memory: MLflow"]
        F["Runs and scores"]
        G["Registry: churn@champion"]
    end
    subgraph Use
        H["Weekly batch: 200 names"]
        I["KServe: score on the website"]
    end
    B --> C
    D -.-> F
    E -->|"better"| G
    G --> H
    G --> I
    H -.-> J["Prometheus and Grafana"]
    I -.-> J
    J -->|"alarm"| K["A person looks, and perhaps retrains"]
```

## Week by week

### 1. Explore: notebook and MLflow

Ana, the data scientist, tries 40 ideas in a notebook. Each is an MLflow run. After three days she sorts by score and sees that "days since the last visit" matters more than anything else.

*Without MLflow:* a file called `final_v3_REALLY.ipynb`.

### 2. Automate: Kubeflow Pipelines

What worked moves from the notebook into [four steps](../labs/mlops/pipeline.py). The first one protects all the others:

```python
assert len(table) >= 1000, "too few rows, so something is wrong upstream"
assert 0.05 < table.left.mean() < 0.30, "the share of leavers is unusual"
```

If a source system sends nothing one night, training stops *here*, and not in the product.

*Without a pipeline:* Ana is on vacation, and the model is four months old.

### 3. Decide: the gate

The pipeline trains a **challenger**, and compares it with the champion on members from the most recent weeks:

| Check | Champion | Challenger | |
| --- | --- | --- | --- |
| Leavers among the top 200 | 92 | 101 | Better |
| Same, members under 25 | 14 | 6 | **Worse** |
| Time for one score | 8 ms | 11 ms | Fine |

Better in total, and much worse for one group. So the gate says no, although the average says yes. Ana finds that a sign-up campaign for students has changed the data. *(Invented numbers.)*

### 4. Register: MLflow

A week later the repaired model passes. It becomes version 7, with its data version, code version and scores. The alias `champion` moves from version 6 to 7.

### 5. Use it: batch first

The calls are planned weekly, so a **batch** job every Monday at 6 is enough. It loads `models:/churn@champion`, scores everyone, and writes 200 names into the call list. No server, and nothing that can be down.

Two months later, the website should show an offer to people at risk *while they're looking at the cancel button*. Now an answer is needed at once, so the same version goes to **KServe** too. One model, two ways of using it, one registry.

### 6. Watch: Prometheus and Grafana

| What | Measure | When |
| --- | --- | --- |
| **Service** | Errors, P95 time | At once |
| **Data** | Missing values, average days since last visit | The same day |
| **Predictions** | Average score, share above the limit | The same day |
| **Truth** | How many of last month's top 200 really left? | After 30 days |
| **Money** | Members kept, compared with a group that got no call | Each quarter |

### 7. Monday, 7:10 a.m.

An alarm: *average score 0.41, normally 0.12.* The service is green, without one error.

- Grafana shows that it began on Sunday at 2 a.m.
- The data panel: "days since last visit" is 30 days higher for everyone.
- The cause: the entrance system at 12 gyms had an update, and sent no visits.
- The repair: switch back to last week's list, fix the source, run the job again.

The model wasn't wrong. It did the right thing with wrong data. This is the most common kind of ML incident, and no error log ever shows it.

**Afterward** they add a check, *visits per gym must not fall by more than half*, at the top of the pipeline.

## Who used what?

| Question on that Monday | Answered by |
| --- | --- |
| Is something wrong? | Prometheus alert |
| Since when, and where? | Grafana |
| Which model is live, and what was it trained on? | MLflow |
| What ran on Sunday, and with which data? | Kubeflow Pipelines |
| How do we get back? | Alias, or last week's list |

## The same system, for an LLM assistant

| Here | For an assistant |
| --- | --- |
| Features | Documents and a search index |
| Training every Sunday | New prompt or model, when somebody wants a change |
| PR AUC | An [evaluation](../09-evaluation/README.md) with a judge |
| MLflow registry | A prompt registry, in MLflow or Langfuse |
| KServe | An [LLM gateway](10-llm-gateway.md) |
| Average score | Quality on a sample, refusals, tokens, cost |
| True answers after 30 days | Thumbs down, and repeated questions |

## Start smaller

If you build this at home, don't begin with the whole map:

1. A script with MLflow. *(One evening. [The lab](../labs/mlops/train.py) is a start.)*
2. A scheduled job with a data check and a gate.
3. A small API, and a dashboard.
4. Kubernetes and Kubeflow, when you want to learn *them*.

A finished step 2 with a good story in the README impresses more than a half-finished step 4.

## Key points

- Each tool answers a different question. Learn the question, and the name comes easily.
- A gate looks at groups, and not only at the average.
- Most ML incidents are data incidents, with every light on green.

---

**Next:** [Observability: knowing what's going on](07-observability-foundations.md) · [Section overview](README.md) · [Home](../README.md)
