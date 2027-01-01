# The architecture of training

> **In one line:** A training system moves data to expensive chips without a pause, saves its work often, and leaves behind a model that you can trace and repeat.

[Training on many GPUs](../04-deep-learning/06-training-on-many-gpus.md) explains how the *work* is split. This lesson is about the *system* around it.

## An analogy: a film shoot

The star is the GPU: by far the most expensive person on the set. Everybody else exists so that the star never waits: lights ready, costumes ready, next scene prepared. Scenes are saved every evening, because nobody wants to shoot a whole week again.

**Where the analogy breaks:** if one extra is ill, the filming goes on. If one GPU out of 1,000 fails, usually all of them stop.

## The whole picture

```mermaid
graph TD
    S["Raw data: events, tables, documents"] --> P["Prepare: clean, check, split"]
    P --> V["Versioned data set in object storage"]
    V --> L["Data loaders on CPUs"]
    Q["Scheduler: queue, priorities, quotas"] --> T
    L --> T["Training job on GPUs"]
    T <-->|"save often, resume after a failure"| C["Checkpoints"]
    T --> M["Tracking: settings, curves, costs"]
    T --> E["Evaluation on held-out data"]
    E -->|"passes the gate"| R["Model registry"]
```

Each box has one job, and one way of going wrong:

| Part | Job | What goes wrong |
| --- | --- | --- |
| **Data preparation** | Turns raw data into clean, split files | Leaks from the future, duplicates in the test set |
| **Versioned storage** | Keeps exactly what was used | "We can't make that model again" |
| **Data loaders** | Feed the GPUs | Too slow, so GPUs stand idle |
| **Scheduler** | Decides who gets the GPUs | One team takes all. Or jobs wait for each other forever |
| **Training job** | Learns | Loss explodes, a machine fails |
| **Checkpoints** | Save the state | Too rare, too slow, or never tried |
| **Tracking** | Remembers every attempt | "Which settings were those?" |
| **Evaluation and registry** | Decide whether it's good enough | Compared with the wrong thing |

## Three sizes of system

| | Tabular model | Fine-tuning an LLM | Training a large model |
| --- | --- | --- | --- |
| **Machine** | CPUs | 1 to 8 GPUs | Hundreds to many thousands |
| **Time** | Minutes | Hours | Weeks or months |
| **Bottleneck** | Preparing features | GPU memory | Network between GPUs, and failures |
| **Storage** | A table | Files of prompts and answers | Petabytes, read in parallel |
| **Main worry** | Leaks and skew | Is the data good? | One failure every few hours |
| **Typical tools** | scikit-learn, XGBoost, Airflow | PyTorch, PEFT, one Kubernetes job | PyTorch with FSDP, Megatron, Slurm or Kubernetes |

In an interview, say which of the three you're designing. Many people draw the right column when the question needs the left one.

## Keep the GPUs busy

An hour with idle GPUs costs the same as an hour with busy ones. Look for the cause in this order:

1. **Loading data.** Is the GPU waiting for the next batch? Prepare data beforehand, store it in large files rather than millions of small ones, load several batches ahead, and keep a copy on a fast local disk.
2. **Talking.** Are GPUs waiting for each other? Place them close together, and send less often.
3. **Saving.** Does training stop while a checkpoint is written? Write it in the background.
4. **Waiting to start.** Are images and weights downloaded each time? Keep them nearby.

A useful measure is **goodput**: the share of time in which the model really learns something that is kept.

```text
goodput = useful training time ÷ total time paid for
```

Work that is repeated after a crash doesn't count as useful. Neither does waiting.

## Sharing GPUs between teams

GPUs are scarce, so a training platform is largely a queue with good manners.

- **All or nothing** (*gang scheduling*): a job that needs 16 GPUs starts only when 16 are free. Otherwise two jobs can hold 8 each and wait for each other forever. Kubernetes doesn't do this by default. Kueue or Volcano add it.
- **Quotas with borrowing:** each team has a share, and may use idle GPUs of others until they're needed back.
- **Priorities and interruption** (*preemption*): an urgent job can push aside a patient one. That works only if jobs save their state.
- **Placement** (*topology*): GPUs of one job should sit on the same fast network.

Two worlds meet here. **Slurm** comes from research computing and is excellent at big batch jobs. **Kubernetes** runs everything else in the company, and needs additions for training. Both are good answers, if you say why.

## Distributed training on Kubernetes

With [Kubeflow Trainer](05-kubeflow.md), a data scientist describes only what they need. The platform team prepares the *runtime*, with the image, the network and the queue:

```yaml
apiVersion: trainer.kubeflow.org/v1alpha1
kind: TrainJob
metadata:
  name: tune-support-model
spec:
  runtimeRef:
    name: torch-distributed        # prepared by the platform team
  trainer:
    image: registry.example/support-tuning:1.4.2
    command: ["torchrun", "train.py", "--epochs=3"]
    numNodes: 4
    resourcesPerNode:
      limits:
        nvidia.com/gpu: 8
```

*(Checked against the published definition of a TrainJob in version 2.2, and not run on a cluster.)*

## Surviving failures

With 1,000 machines that each fail once in three years, something breaks about **every day**:

```text
3 years × 365 days ÷ 1,000 machines ≈ 1.1 days between failures
```

So recovery is part of the design, and not an exception:

1. Notice it: the job has made no step for some minutes.
2. Remove the bad machine, and put in a spare.
3. Load the last complete checkpoint.
4. Continue at the same place *in the data* too, or some examples are seen twice.

A checkpoint holds the weights, the optimizer's memory, the step, the position in the data, and the random state. The weights alone aren't enough. Test the restart before the long run, by killing a machine on purpose.

## Can you make it again?

Record these for each run, automatically:

- the version of the code (the Git commit)
- the version of the data
- the container image
- all settings, and the random seed
- the scores, and who started it

Exactly equal numbers are hard on GPUs, because additions happen in a different order. A *statistically* equal model is a realistic aim.

## The cost

```text
64 GPUs × 72 hours × $2.50 = $11,520 when all goes well
with 80% goodput           = $14,400
with 5 attempts            = $72,000
```

*(The price is an example.)* The cheapest improvements are small experiments first, stopping hopeless runs early, and interruptible machines with good checkpoints.

## Key points

- The GPU is the star. Design everything so that it never waits.
- Jobs start all together or not at all, and can always resume.
- Track code, data, image and settings, or you can't make the model again.

---

**Next:** [The architecture of inference](03-inference-architecture.md) · [Section overview](README.md) · [Home](../README.md)
