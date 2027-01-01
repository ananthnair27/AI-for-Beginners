# Training in practice

> **In one line:** Training a network is mostly watching two curves, changing one thing at a time, and knowing which knob belongs to which problem.

[How a network learns](02-how-networks-learn.md) explained the principle. This lesson is about what people do all day.

## An analogy: learning to cook one dish

You cook it, taste it, and change *one* thing: more salt, less heat. If you change five things at once and it tastes better, you don't know why. And you keep a notebook.

**Where the analogy breaks:** you taste a dish in a second. A training run may take a day and cost hundreds of dollars, so you try ideas on a small version first.

## The loop, in code

```python
for epoch in range(epochs):
    model.train()
    for inputs, answers in training_batches:
        guesses = model(inputs)               # forward
        loss = loss_function(guesses, answers)
        optimizer.zero_grad()                 # forget the last step's gradients
        loss.backward()                       # backward
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()                      # change the weights
        schedule.step()                       # change the learning rate

    model.eval()                              # switches dropout off
    with torch.no_grad():
        check(model, validation_batches)
```

*(A sketch in PyTorch, showing the order of the steps.)* Two classic bugs hide here: forgetting `zero_grad()`, so that gradients pile up, and forgetting `eval()`, so that the test scores are wrong.

## Reading the curves

Plot the loss on training and validation data. They tell you nearly everything:

| What you see | Meaning | Do |
| --- | --- | --- |
| Both fall, close together | Healthy, not finished | Go on |
| Both flat and high | Not learning | Higher learning rate, larger model, look for a bug |
| Training falls, validation **rises** | Overfitting | Stop at the lowest point. More data, more regularization |
| Jumps up and down | Steps are too large | Lower learning rate, larger batch |
| Suddenly `NaN` | Numbers have exploded | Lower the learning rate, clip gradients, look at the data |
| Validation is **better** than training | Often normal, since dropout is off. Or a leak | Check for duplicates |
| Perfect after a minute | Too easy, or a leak | Look at the data |

## The learning rate

If you can tune only one thing, tune this.

```mermaid
graph LR
    A["Warm up: small steps, growing"] --> B["Full speed"]
    B --> C["Slow down, along a curve"]
    C --> D["Tiny steps to finish"]
```

It's like driving: gently out of the parking space, fast on the highway, slowly into the garage. Large models nearly always have a **warmup** and then a **decay**, often along a cosine curve. The [transformer paper](../05-generative-ai-and-llms/06-attention-is-all-you-need.md) warmed up for 4,000 steps.

To find a good value, try 0.1, 0.01, 0.001 and so on for a short time each, and take one that's a bit below the point where it becomes unstable.

## Optimizers

Plain gradient descent takes the same kind of step everywhere. Better ones remember:

| Optimizer | Idea | Use |
| --- | --- | --- |
| **SGD with momentum** | Like a rolling ball: keeps its direction, and isn't thrown off by each bump | Image networks |
| **Adam** | A separate step size for each weight | A safe first choice |
| **AdamW** | Adam, with weight decay done properly | The standard for transformers |
| **Muon** | Treats whole grids of weights as a unit | Newer. Used for some large models, such as [Kimi K2 and GLM-5](https://developer.nvidia.com/blog/advancing-emerging-optimizers-for-accelerated-llm-training-with-nvidia-megatron/) |

Start with AdamW.

## Batch size

- **Larger:** smoother, makes better use of the GPU, needs more memory.
- **Smaller:** noisier, less memory. The noise can even help.
- Change the batch size, and the best learning rate changes too. Larger batches usually allow larger steps.

If 32 doesn't fit in memory, take 8 and add up the gradients of four rounds before each step. This is **gradient accumulation**.

## Number formats

| Format | Bytes | Use |
| --- | --- | --- |
| **FP32** | 4 | Exact, slow |
| **FP16** | 2 | Fast. Small values can vanish, so the loss gets scaled up |
| **BF16** | 2 | As wide a range as FP32, with fewer digits. Today's usual choice |
| **FP8** | 1 | Newest GPUs, for very large trainings |

**Mixed precision** calculates with the small format, and keeps the sensitive parts in the large one. It's often about twice as fast, for one line of code.

## When it doesn't learn

Work through these in order. The first two find most bugs.

1. **Look at the data as the model gets it**, after all preparation. Labels shifted by one? Pictures all black?
2. **Overfit a single batch on purpose.** Ten examples, with no regularization. The loss must go to almost zero. If not, there's a bug, and no amount of training will help.
3. **Check the first loss.** With 10 classes, a network that knows nothing should start near 2.3, because -ln(1/10) = 2.3. A very different number points to a mistake.
4. **Compare with something simple**, such as a linear model.
5. Only now change the network.

## Small habits that save weeks

- Save a checkpoint regularly, and **test loading it**.
- Write down the data version, code version and settings of each run. Use a [tracker](../02-machine-learning/06-comparing-models-fairly.md).
- Fix the random seed while you look for bugs. Vary it when you compare, because two runs with different seeds can differ more than your two ideas.
- Try ideas on 1% of the data first.
- Look at whether the GPU is busy. If it sits at 30%, loading the data is the problem, and not the network.

## Key points

- Two curves tell you what's wrong. The learning rate is the first knob.
- Overfit one batch before you train on everything.
- Change one thing at a time, and write it down.

---

**Next:** [Training on many GPUs](06-training-on-many-gpus.md) · [Section overview](README.md) · [Home](../README.md)
