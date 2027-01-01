# Why AI runs on GPUs

> **In one line:** Neural networks are mostly huge grids of numbers being multiplied, and a GPU does thousands of those multiplications at the same time.

## CPU and GPU

Suppose you have 10,000 envelopes to stamp.

- A **CPU** is a few brilliant professors. Each can solve any problem quickly, but there are only a handful, and they stamp one envelope at a time.
- A **GPU** is a stadium full of volunteers. None of them is a genius, but everyone can stamp an envelope, and they all do it at once.

For writing a legal argument, you want the professors. For stamping envelopes, you want the stadium. Neural networks are envelope stamping.

| | CPU | GPU |
| --- | --- | --- |
| Cores | A few to a few hundred, powerful | Thousands, simple |
| Good at | Varied tasks with many decisions | The same operation on lots of data |
| In AI | Loading data, running the application | Training, and running large models |

Other chips do the same job. Google's **TPUs** are designed specifically for neural networks, and many phones and laptops contain an **NPU** for running small models.

## Why it's all multiplication

Recall that [a neuron](01-neurons-and-layers.md) multiplies inputs by weights and adds them up. Do that for a whole layer and you have a matrix multiplication. Each output can be computed without waiting for the others, so all of them can run side by side.

## Memory is often the real limit

A model has to fit in the GPU's own fast memory. The arithmetic is simple:

```text
memory for weights = parameters × bytes per parameter
```

| Model size | 16-bit (2 bytes) | 8-bit (1 byte) | 4-bit (half a byte) |
| --- | --- | --- | --- |
| 7 billion | 14 GB | 7 GB | 3.5 GB |
| 70 billion | 140 GB | 70 GB | 35 GB |

That covers the weights alone. Running the model needs extra for its working memory, and training needs several times more.

Using fewer bits per number is called **quantization**. It is like rounding prices to the nearest dollar: you lose a little precision and save a lot of space. It is how a model built for a data center can run on a laptop. More in [fine-tuning and shrinking models](../05-using-llms/03-fine-tuning.md).

## Training and inference need different things

| | Training | Inference |
| --- | --- | --- |
| What happens | Learns the weights | Uses the weights |
| How often | Occasionally | Every request |
| Duration | Hours to months | Milliseconds to minutes |
| Priority | Total throughput | Quick response and cost per request |
| Hardware | Many GPUs linked by fast networks | From one phone to many GPUs |

When a model is too big for one GPU, it is split across several, and the connection between them becomes the bottleneck. That is why AI data centres invest so heavily in networking.

## The software side

- **CUDA** is NVIDIA's platform for running general computation on its GPUs.
- **PyTorch**, **TensorFlow** and **JAX** are frameworks that let you write a network in Python and run it on a GPU without thinking about the details. PyTorch is very widely used in research.

## Do I need a GPU to learn?

No. Every example in this repository runs on any computer with Python. For larger experiments, free notebook services such as Google Colab and Kaggle offer limited GPU time.

## Key points

- GPUs win because the work can be done in parallel.
- Parameters × bytes per parameter tells you whether a model fits.
- Training needs raw throughput, while inference needs fast, cheap responses.

---

**Next:** [section 4. Generative AI and LLMs](../04-generative-ai-and-llms/README.md) · [Section overview](README.md) · [Home](../README.md)
