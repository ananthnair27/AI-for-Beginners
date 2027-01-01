# Interview questions: Deep learning

You rarely need the full math. You do need the intuition, and to know what breaks.

Say your answer out loud before you open each one. These are short model answers, so add an example of your own.

## Basics

<details><summary>What does a single neuron do?</summary>

It multiplies each input by a weight, adds them up with a bias, and passes the result through an activation function. Learning means adjusting the weights and the bias.

*Read more:* [Neurons and layers](01-neurons-and-layers.md)
</details>

<details><summary>Why do networks need activation functions?</summary>

Without them, any number of layers collapses into one linear layer, so the network could only learn straight-line relationships. ReLU and its relatives are common choices.

*Read more:* [Neurons and layers](01-neurons-and-layers.md)
</details>

<details><summary>Explain backpropagation without math.</summary>

After a prediction, you measure the error and work backward through the layers, finding how much each weight contributed to it. Gradient descent then adjusts every weight in proportion.

*Read more:* [How a network learns](02-how-networks-learn.md)
</details>

<details><summary>What is the difference between a CPU, a GPU and a TPU?</summary>

A CPU has a few powerful cores for varied work. A GPU has thousands of simple ones for doing the same operation on lots of data. A TPU is Google's chip, built around multiplying grids of numbers and used mainly on Google Cloud. All of them still need a CPU to run the program around the math.

*Read more:* [CPU, GPU and TPU](04-why-gpus.md)
</details>

## Going deeper

<details><summary>What is the vanishing gradient problem, and how is it addressed?</summary>

The learning signal shrinks as it passes back through many layers, so the early layers barely learn. ReLU-type activations, residual (skip) connections, normalization and careful starting weights all help.

*Read more:* [How a network learns](02-how-networks-learn.md)
</details>

<details><summary>CNN, RNN or transformer: when does each fit?</summary>

CNNs slide small filters over images and work well even with moderate data. RNNs read a sequence step by step and are now less common, though still useful for small streaming tasks. Transformers look at everything at once, train well in parallel, and lead in language and much else.

*Read more:* [Types of network](03-types-of-network.md)
</details>

<details><summary>What is transfer learning, and why does it matter?</summary>

Starting from a model trained on a broad task and adapting it to yours. You need far less data and computing. Fine-tuning an LLM is the same idea.

*Read more:* [How a network learns](02-how-networks-learn.md)
</details>

<details><summary>How much GPU memory does a 70-billion-parameter model need?</summary>

For the weights alone: 140 GB at 16 bits (2 bytes each), or about 35 GB at 4 bits. Running it needs more, mainly for the KV cache, and that grows with the context length and the number of users. Training needs several times more.

*Read more:* [CPU, GPU and TPU](04-why-gpus.md)
</details>

<details><summary>How much memory does full fine-tuning need compared with inference?</summary>

With 16-bit weights, inference needs 2 bytes per parameter plus the KV cache. Training with Adam needs about 16: weights, gradients, a 32-bit copy and two optimizer values. So 8B parameters go from 16 GB to about 128 GB, before activations. LoRA avoids most of this.

*Read more:* [Training on many GPUs](06-training-on-many-gpus.md)
</details>

<details><summary>Compare data, tensor and pipeline parallelism.</summary>

Data parallel: each GPU has the whole model and different data. Tensor parallel: each layer's matrices are split, which needs very fast links. Pipeline parallel: each GPU holds some layers, with care to avoid idle time. Sharding such as FSDP keeps the data-parallel style, and spreads out the weights and optimizer state.

*Read more:* [Training on many GPUs](06-training-on-many-gpus.md)
</details>

<details><summary>Why do large models use learning rate warmup?</summary>

At the start, gradients are large and the optimizer's averages are unreliable, so full-size steps can wreck the training. Small, growing steps let things settle. Then the rate decays, so that training ends with fine adjustments.

*Read more:* [Training in practice](05-training-in-practice.md)
</details>

## Scenarios

<details><summary>Training loss isn't going down. What do you check?</summary>

Start small: can the model memorize ten examples? If not, there's probably a bug. Then check the data and labels, the learning rate (too high jumps around, too low crawls), the scale of the inputs, and that the loss suits the task.

*Read more:* [How a network learns](02-how-networks-learn.md)
</details>

<details><summary>Training loss falls while validation loss rises. What is happening, and what do you do?</summary>

It's overfitting. Stop at the best validation point, add data or augmentation, use dropout or weight decay, or make the model smaller. Also check that both sets come from the same kind of data.

*Read more:* [Is the model any good?](../02-machine-learning/04-evaluating-models.md)
</details>

<details><summary>A training run on 1,000 GPUs keeps failing. How do you design for that?</summary>

Treat failure as normal. Save checkpoints without blocking, at a gap near the square root of 2 × saving time × time between failures. Restart automatically without the bad machine, keep spares, and detect slow GPUs. Track the share of time spent on useful work.

*Read more:* [Training on many GPUs](06-training-on-many-gpus.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
