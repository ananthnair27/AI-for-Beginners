# Machine learning: two viewpoints

> **In one line:** The developer, or data scientist, makes a good model once. The platform engineer makes it possible to do so again every month.

New to the idea? [The two viewpoints](../TWO-VIEWPOINTS.md) explains who does what, and why.

## Who builds what

| Concept | Software developer | Platform engineer |
| --- | --- | --- |
| **Training** | Chooses features, model and settings | Runs training as a job that can be repeated, with the right machines |
| **Experiments** | Records what was tried and why | Runs a shared tracker, such as MLflow |
| **Splits and leakage** | Splits by time or customer | Gives access to data as it was on a past date |
| **Evaluation** | Chooses the metric and the threshold | Runs the same evaluation on each candidate, and keeps the results |
| **Serving** | Writes the prediction function and its input checks | Deploys it behind an address, with scaling and a way back |
| **Drift** | Decides which change matters | Calculates it daily and raises the alarm |
| **Recommendations** | Defines what a good suggestion is, and filters what nobody should see | Serves candidates and features in a few milliseconds, and logs what was shown |
| **Forecasts** | Compares with "same as last week" first | Runs them on time, and stores each forecast to compare it later |

## How it fits together

```mermaid
graph LR
    A["Developer: training code"] --> B["Platform: pipeline runs it"]
    B --> C["Registry: version 12"]
    C --> D["Platform: canary release"]
    D --> E["Monitoring"]
    E -->|"drift"| A
```

## The same thing, from both sides

**The developer's half: a function with a clear contract:**

```python
def predict(features: dict) -> dict:
    check(features, SCHEMA)                     # refuse bad input early
    score = MODEL.predict_proba([to_row(features)])[0][1]
    return {"score": round(score, 4), "model_version": VERSION}
```

**The platform engineer's half: retraining on a schedule:**

```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: retrain-churn
spec:
  schedule: "0 3 1 * *"            # 3 a.m. on the 1st of each month
  concurrencyPolicy: Forbid        # never two at once
  jobTemplate:
    spec:
      backoffLimit: 2
      template:
        spec:
          restartPolicy: Never
          containers:
            - name: train
              image: registry.example/churn-train:1.8.0
              args: ["--data-date", "latest", "--register-if-better"]
```

*These are sketches with invented names, to show the split. They haven't been run.*

## Agree on this first

The shape of a model package: its inputs, its outputs, its version, and the score it must beat.

---

[Section overview](README.md) · [All viewpoints](../TWO-VIEWPOINTS.md) · [Home](../README.md)
