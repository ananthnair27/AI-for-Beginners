# MLflow: the lab notebook

> **In one line:** MLflow remembers every experiment you run, and keeps track of which version of a model is the one in use.

## An analogy: a laboratory

A scientist who writes nothing down may find a cure on Tuesday, and never manage it again. MLflow is the lab notebook that writes itself: what you mixed, what came out, and the sample in a labeled jar. The **registry** is the shelf with the label "approved for patients".

**Where the analogy breaks:** a notebook doesn't stop you. Neither does MLflow. It records, and the rule that a bad model can't be approved is yours to write.

## The parts

| Part | What it does |
| --- | --- |
| **Tracking** | Stores parameters, scores and files for each **run**. Runs are grouped in **experiments** |
| **Models** | One way to package any model, with its requirements and an example input |
| **Model Registry** | Named models with versions, tags and **aliases** such as `champion` |
| **Tracing** | Records the steps of LLM applications and agents |
| **Evaluation** | Scores LLM answers with rules and judges |
| **Prompt registry** | Versions for prompts, like those for models |

The last three came with [MLflow 3](https://mlflow.org/releases/3), which grew from a tool for classic models into one for LLM applications too. So it now overlaps with [Langfuse](09-jaeger-and-langfuse.md).

```mermaid
graph TD
    A["Your training script"] -->|"parameters, scores"| T["Tracking server"]
    A -->|"model files"| S["Object storage"]
    T --> D["Database"]
    T --> R["Model registry"]
    R -->|"models:/churn@champion"| P["Serving, batch jobs"]
    U["People: compare in the browser"] --> T
```

On your laptop, all of that is one file. In a company, it's a server with a PostgreSQL database, object storage for the files, and a login.

## Try it

[labs/mlops/train.py](../labs/mlops/train.py) trains a small model that predicts which members will leave. The heart of it:

```python
with mlflow.start_run() as run:
    mlflow.log_params({"trees": args.trees, "data_version": args.data_version})
    model = HistGradientBoostingClassifier(max_iter=args.trees).fit(x_train, y_train)
    new, live = score(model, x_test, y_test), champion_score(x_test, y_test)
    mlflow.log_metric("pr_auc", new)
    info = mlflow.sklearn.log_model(model, name="model", registered_model_name="churn", ...)

    if live is None or new >= live + MUST_GAIN:
        MlflowClient().set_registered_model_alias("churn", "champion", info.registered_model_version)
```

Three runs, with 150, 5 and 600 trees:

```text
version 1: PR AUC 0.916   live model: none
promoted to champion
version 2: PR AUC 0.861   live model: 0.916
not promoted: it isn't better than the live model
version 3: PR AUC 0.922   live model: 0.916
promoted to champion
```

All three versions are kept. Only one is the champion. *(Output from MLflow 3.19, with invented data.)*

Two details matter:

- **The live model is scored again**, on the same test data as the new one. Comparing with its old score from last month would be unfair.
- **A small gain doesn't count.** `MUST_GAIN` avoids changing a live system for luck. [Is the difference real?](../09-evaluation/07-is-the-difference-real.md) shows better ways to decide. Testing many models on the same data also wears it out, so keep a fresh part back.

## Aliases: the clever bit

Programs that use the model don't ask for version 3. They ask for a name:

```python
model = mlflow.sklearn.load_model("models:/churn@champion")
```

- **Release:** move the alias to version 4.
- **Roll back:** move it to version 3. That's all.
- **Test quietly:** give version 4 the alias `challenger`, and send it a copy of the traffic.

Older articles use fixed *stages* called Staging and Production. Those are deprecated, and aliases replace them.

One trap: a running server loads the model once. After moving the alias, it still has to be told to load the new one.

## A model file can be dangerous

Python's usual way to save objects, pickle, can run *any code* when a file is opened. MLflow now saves scikit-learn models in a safer format, and refuses parts that it doesn't know. That's why the lab lists one type as trusted. Do that for models you made yourself, and never to "make the error go away" with a file from a stranger.

## Good habits

- **Log the data version and the Git commit** every time. They're what people forget, and what they need later.
- **Log failures too.** "We tried that in March" saves a week.
- **Name runs for a reason**, such as `more-trees-less-depth`, and not `test7`.
- **Save an input example and the signature**, so that wrong columns are refused early.
- **Protect the server.** Whoever can move `champion` can change your product.

## MLflow or something else?

| | Strong at | Consider it when |
| --- | --- | --- |
| **MLflow** | Open source, models and LLMs, a registry | You want one free tool, or use Databricks, where it's built in |
| **Weights & Biases** | Beautiful live charts, teamwork | Deep learning research, and you can pay |
| **Langfuse** | LLM traces, prompts, scores | You build on LLMs and train nothing |
| **A cloud's own** | Everything in one login | You already live in that cloud |

## Key points

- Tracking answers "what did we try?", and the registry answers "what is live?"
- Point programs to an alias, so that release and rollback are one small change.
- MLflow records. The gate that stops a bad model is your code.

---

**Next:** [Kubeflow: the workshop](05-kubeflow.md) · [Section overview](README.md) · [Home](../README.md)
