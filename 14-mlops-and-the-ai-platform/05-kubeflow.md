# Kubeflow: the workshop

> **In one line:** Kubeflow is a set of open source tools that run each stage of machine learning on Kubernetes, and you can take the whole set or just one.

## An analogy: a shared workshop

MLflow is the notebook. Kubeflow is the workshop: benches to work on, machines, a production line, and a counter where finished goods are handed out. Kubernetes is the building, with power and doors.

**Where the analogy breaks:** you can rent a bench in a workshop today. Kubeflow has to be built and looked after by someone who knows [Kubernetes](../10-production/04-containers-and-kubernetes.md) well.

## The tools

| Tool | For | In one line |
| --- | --- | --- |
| **Notebooks** | Trying things | Jupyter or VS Code in the browser, on the cluster's machines |
| **Pipelines** (KFP) | Automating | Steps in containers, with saved results |
| **Trainer** | Training on several machines | One `TrainJob` for PyTorch, JAX, XGBoost and others |
| **Katib** | Tuning | Tries many settings, and stops hopeless ones early |
| **Hub** | Models in one list | A registry and catalog. Was called Model Registry |
| **KServe** | Serving | A model becomes an API with one file. Now a project of its own, and usually used together |
| **Spark Operator** | Large data | Runs Spark jobs on the cluster |
| **Dashboard** | People | One website, with a private space for each team |

> **Changing quickly.** These are from the [26.03 release](https://blog.kubeflow.org/kubeflow-26.03-release/). Names have moved: *Training Operator* with its `PyTorchJob` became *Trainer* with `TrainJob`, and *KFServing* became *KServe*. Kubeflow is part of the Cloud Native Computing Foundation and has [applied for its highest level](https://www.cncf.io/blog/2026/07/28/kubeflow-unveils-new-cloud-native-innovations-to-supercharge-ai/). *Checked January 2027.*

```mermaid
graph TD
    N["Notebooks: explore"] --> P["Pipelines: automate"]
    subgraph Steps["Steps of a pipeline"]
        A["Spark: prepare data"] --> B["Katib: find settings"]
        B --> C["Trainer: train"]
        C --> D["Evaluate"]
    end
    P --> A
    D --> H["Hub, or MLflow: register"]
    H --> K["KServe: serve"]
    K8["Kubernetes: machines, GPUs, network, access"] -.-> P
    K8 -.-> K
```

## Pipelines up close

A pipeline is a set of steps with arrows. Each step is a Python function that runs in *its own container*:

```python
@dsl.component(base_image="python:3.12-slim", packages_to_install=PACKAGES)
def train_model(train: Input[Dataset], trees: int, model: Output[Model]):
    ...

@dsl.pipeline(name="churn-training")
def churn_pipeline(rows: int = 8000, trees: int = 150, needed: float = 0.80):
    data = prepare(rows=rows)
    fitted = train_model(train=data.outputs["train"], trees=trees)
    fitted.set_cpu_limit("2").set_memory_limit("2Gi").set_retry(num_retries=2)
    result = evaluate(model=fitted.outputs["model"], test=data.outputs["test"])
    release(score=result.outputs["Output"], needed=needed)
```

Nobody wrote "first this, then that". Kubeflow sees that `train_model` needs the output of `prepare`, and works out the order.

**What you gain compared with one long script:**

- **Caching:** change the last step, and the first ones aren't repeated.
- **Retries** for each step.
- **The right machine** for each step: a GPU for training only.
- **A record** of which data made which model.
- **A schedule**, without your laptop.

**What it costs:** starting a container takes seconds to minutes, so don't cut the work into fifty tiny steps. And steps share nothing in memory. They pass files.

### Try it without a cluster

The full file is [labs/mlops/pipeline.py](../labs/mlops/pipeline.py).

```bash
pip install kfp scikit-learn pandas
python labs/mlops/pipeline.py --local   # runs the steps on your computer
python labs/mlops/pipeline.py           # writes pipeline.yaml for a real Kubeflow
```

The local run prints a lot, and ends with:

```text
Task 'release' finished with status SUCCESS
Task 'release' outputs:
    Output: 'released'
Pipeline 'churn-training' finished with status SUCCESS
```

*(Shortened. Run with kfp 2.18. The file for a real cluster was created, and not run on one.)*

## Serving with KServe

```yaml
apiVersion: serving.kserve.io/v1beta1
kind: InferenceService
metadata:
  name: churn
spec:
  predictor:
    canaryTrafficPercent: 10        # a tenth of the traffic goes to the new version
    minReplicas: 2
    maxReplicas: 10
    model:
      modelFormat:
        name: mlflow
      protocolVersion: v2
      storageUri: s3://models/churn/4
```

Change the address of the model, and 10% of the requests go to it. Raise the number when the dashboards look good. In KServe's *serverless* mode, a model that nobody uses can shrink to zero copies. That saves money, and the next request waits for a cold start.

*(Checked against the published definition in KServe 0.18, and not run on a cluster.)*

## Kubeflow and MLflow: rivals or friends?

Interviewers like this one. They overlap a little, and mostly fit together:

| | MLflow | Kubeflow |
| --- | --- | --- |
| **Is mostly** | A record | A place where work runs |
| **Answers** | What did we try? Which model is live? | How does it run, where, and in which order? |
| **Runs on** | A laptop, or one server | Kubernetes |
| **Time to start** | Five minutes | Days or weeks |
| **Runs your training?** | No, it listens | Yes |
| **Needs a platform team?** | No | Yes |

**Together:** Kubeflow runs the steps, and each step reports to MLflow. [The next lesson](06-one-model-through-everything.md) does exactly that.

## Do you need Kubeflow?

| Situation | Better choice |
| --- | --- |
| One or two models, a small team | MLflow and a scheduled job |
| Already on Airflow | Keep it, and add MLflow |
| All in one cloud, no platform team | SageMaker, Vertex AI or Azure ML |
| You only use LLMs through an API | None of these. You need a [gateway](10-llm-gateway.md) and tracing |
| Many teams, own GPUs, Kubernetes skills, data that can't leave | **Kubeflow**, starting with Pipelines or KServe alone |

Saying "we wouldn't need it here, because..." is a strong interview answer.

## Key points

- Kubeflow runs the work on Kubernetes. MLflow remembers it.
- Each step is a container with files going in and out.
- Take the parts you need. The whole set needs a team to run it.

---

**Next:** [One model through everything](06-one-model-through-everything.md) · [Section overview](README.md) · [Home](../README.md)
