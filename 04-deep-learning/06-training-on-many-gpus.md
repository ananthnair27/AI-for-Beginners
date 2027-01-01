# Training on many GPUs

> **In one line:** When one GPU is too slow or too small, you split the data, the layers or the grids of numbers, and the hard part becomes the talking in between.

Few people train a giant model. But the same ideas appear when you [fine-tune](../06-using-llms/05-how-to-fine-tune.md) a medium one, or run one that's too large for one GPU.

## Why one GPU isn't enough

Using a model at 16 bits takes 2 bytes per parameter. Training it takes far more:

| What | Bytes per parameter |
| --- | --- |
| Weights, 16-bit | 2 |
| Gradients, 16-bit | 2 |
| Exact copy of the weights, 32-bit | 4 |
| Adam's two memories, 32-bit | 8 |
| **Total** | **16** |

An 8-billion-parameter model needs 8 × 16 = **128 GB**, before storing any intermediate results. It fits on one 24 GB card when used, and on none of today's common single cards when fully trained. That's why [LoRA](../06-using-llms/04-fine-tuning.md) is so popular: almost nothing has gradients or Adam memories.

## Four ways to split the work

Think of a large restaurant kitchen.

| Method | In the kitchen | In training | Needs |
| --- | --- | --- | --- |
| **Data parallel** | Every cook makes the whole menu, for different tables | Each GPU has the full model, and a part of the batch. Gradients are averaged | The model must fit on one GPU |
| **Sharded (FSDP, ZeRO)** | As above, but each cook keeps only some of the pans, and lends them out | Weights, gradients and Adam memories are spread out, and fetched when needed | A fast connection |
| **Pipeline parallel** | Starters, mains, desserts: each dish moves down the line | Each GPU has some of the layers | Care, so that nobody stands idle |
| **Tensor parallel** | Four cooks work on one giant dish | Each layer's grid is cut up | A *very* fast connection, inside one machine |

**Where the analogy breaks:** cooks can wait a minute for each other. GPUs must agree several times per second, and the slowest one sets the pace for all.

Large trainings combine them: tensor parallel inside a machine, pipeline between neighboring machines, data parallel across everything.

```mermaid
graph TD
    subgraph N2["Machine 2"]
        C["GPUs 5 to 8: layers 17 to 32"]
    end
    subgraph N1["Machine 1"]
        A["GPUs 1 to 4: layers 1 to 16"]
    end
    A -->|"pipeline"| C
    N1 -.->|"data parallel: the same again, with other data"| N3["Machines 3 and 4"]
```

### Which one should I take?

1. Does it fit on one GPU, with LoRA or a smaller number format? **Stop here.**
2. It fits, and is too slow: **data parallel**.
3. It doesn't fit: **sharded** (FSDP in PyTorch, or DeepSpeed). This is the normal answer for fine-tuning.
4. You train a model from nothing, on hundreds of GPUs: all of them, with a specialist.

## Trading time for memory

- **Gradient checkpointing:** don't store all intermediate results. Calculate some again when needed. It saves a lot of memory, and takes perhaps a third more time.
- **Gradient accumulation:** several small batches, then one step.
- **Mixed precision:** half the bytes.

## Why twice the GPUs isn't twice the speed

```text
time per step = calculating + talking + waiting for the slowest
```

With more GPUs, each calculates less, but the talking stays. An example: 100 ms calculating and 10 ms talking on 8 GPUs, with the same total batch.

| GPUs | Calculating | Talking | Step | Speed compared with 8 | Well used |
| --- | --- | --- | --- | --- | --- |
| 8 | 100 ms | 10 ms | 110 ms | 1× | 91% |
| 16 | 50 | 12 | 62 | 1.8× | 81% |
| 64 | 12.5 | 16 | 28.5 | 3.9× | 44% |

*(The times are invented.)* At 64, you pay for eight times the GPUs, and get not quite four times the speed. That's why networks between GPUs are so expensive, and why people raise the total batch with the number of GPUs.

## Things break, all the time

Meta trained Llama 3 405B on 16,384 GPUs for 54 days. In that time there were [419 unexpected interruptions](https://datacenterdynamics.com/en/news/meta-report-details-hundreds-of-gpu-and-hbm3-related-interruptions-to-llama-3-training-run), about **one every three hours**. More than half came from the GPUs or their memory. And still, over 90% of the time was used well, and people had to step in by hand only three times.

How is that possible? Automation:

- **Checkpoints** often, and to fast storage.
- **Automatic restart** from the last one, without the broken machine.
- **Spare machines**, ready to go.
- **Health checks** that find a slow GPU before it holds up all the others.

### How often should you save?

Saving takes time, and so does repeating lost work. A well-known rule of thumb (Young's formula):

```text
best gap = √(2 × time to save × time between failures)
         = √(2 × 1 minute × 180 minutes) ≈ 19 minutes
```

With one GPU that fails once a year, every few hours is fine.

## The bill

```text
cost = GPUs × hours × price per hour ÷ share of time well used
64 × 72 × $2.50 ÷ 0.85 ≈ $13,600
```

Add failed attempts. Most projects spend more on experiments than on the final run. Before you start, answer: what will we do if it's no better than the model we could have downloaded?

For the system around the training job, see [The architecture of training](../14-mlops-and-the-ai-platform/02-training-architecture.md).

## Key points

- Training needs about 16 bytes per parameter, against 2 for using it.
- Data parallel if it fits, sharded if it doesn't.
- At scale, failure is normal, so saving and restarting must be automatic.

---

**Next:** [section 5. Generative AI and LLMs](../05-generative-ai-and-llms/README.md) · [Section overview](README.md) · [Home](../README.md)
