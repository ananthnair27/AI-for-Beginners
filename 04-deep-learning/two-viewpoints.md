# Deep learning: two viewpoints

> **In one line:** The developer thinks in layers and losses. The platform engineer thinks in GPUs, memory and failed machines.

New to the idea? [The two viewpoints](../TWO-VIEWPOINTS.md) explains who does what, and why.

## Who builds what

| Concept | Software developer | Platform engineer |
| --- | --- | --- |
| **Network design** | Chooses the architecture and the loss | Says which hardware is available, and what it costs per hour |
| **Training loop** | Writes it, and saves checkpoints | Restarts it from the last checkpoint when a machine fails |
| **Many GPUs** | Uses a library that splits the work | Provides machines with fast links, placed close together |
| **Memory** | Lowers precision or batch size | Shows real memory use for each job |
| **GPU sharing** | Asks for only what's needed | Runs queues and fair shares, and cuts up GPUs for small jobs |
| **Speed** | Finds slow code with a profiler | Makes sure data arrives fast enough to keep GPUs busy |

## How it fits together

```mermaid
graph LR
    A["Developer: I need 4 GPUs for 6 hours"] --> B["Queue, with fair shares"]
    B --> C["GPU machines"]
    C --> D["Checkpoints, every 20 minutes"]
    C -->|"machine fails"| B
    D --> E["Finished model"]
```

## The same thing, from both sides

**The developer's half: resume instead of starting again:**

```python
start = 0
if latest := find_latest("checkpoints/"):
    start = load(latest, model, optimizer) + 1
for step in range(start, TOTAL_STEPS):
    train_one(step)
    if step % 500 == 0:
        save(f"checkpoints/{step}", model, optimizer, step)
```

**The platform engineer's half: a job that gets a GPU:**

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: train-vision
  labels:
    kueue.x-k8s.io/queue-name: research    # waits for its turn (Kueue)
spec:
  suspend: true                            # the queue starts it
  backoffLimit: 4
  template:
    spec:
      restartPolicy: OnFailure
      containers:
        - name: train
          image: registry.example/vision-train:0.9
          resources:
            limits:
              nvidia.com/gpu: 4
```

*These are sketches with invented names, to show the split. They haven't been run.*

## Agree on this first

How often to save a checkpoint. It decides how much work a failure can destroy.

---

[Section overview](README.md) · [All viewpoints](../TWO-VIEWPOINTS.md) · [Home](../README.md)
