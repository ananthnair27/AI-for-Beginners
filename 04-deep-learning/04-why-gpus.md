# CPU, GPU and TPU: the chips behind AI

> **In one line:** Neural networks are mostly huge grids of numbers being multiplied. A CPU does a few things at a time, a GPU does thousands, and a TPU is built for almost nothing else.

## An analogy: stamping envelopes

Suppose you have 10,000 envelopes to stamp.

- A **CPU** is a few brilliant professors. Each can solve any problem quickly, but there are only a handful, and they stamp one envelope at a time.
- A **GPU** is a stadium full of volunteers. None of them is a genius, but everyone can stamp an envelope, and they all do it at once.
- A **TPU** is an envelope-stamping factory. It's superb at this one job, and no use for writing a letter.

For a legal argument, you want the professors. For stamping envelopes, you want the stadium or the factory. Neural networks are envelope stamping.

**Where the analogy breaks:** volunteers don't need the professors, but a GPU or TPU does. A CPU always sits beside it, preparing the data and giving the orders.

## Side by side

| | CPU | GPU | TPU | NPU |
| --- | --- | --- | --- | --- |
| **Stands for** | Central processing unit | Graphics processing unit | Tensor processing unit | Neural processing unit |
| **Cores** | A few to a few hundred, powerful | Thousands, simple | A few large grids that multiply | Small multiplying grids |
| **Good at** | Varied tasks with many decisions | The same operation on lots of data | Multiplying grids of numbers | Small models on little power |
| **Flexibility** | Anything | Many things: games, science, AI | Neural networks | A limited set of models |
| **Found in** | Every computer | Gaming PCs, data centers | Mainly Google Cloud | Phones, laptops |
| **Made by** | Intel, AMD, Arm-based designs | NVIDIA, AMD, Intel | Google | Apple, Qualcomm, Intel and others |
| **In AI** | Loading data, running the application, small models | Training and running most models | Training and running very large models | Private, offline features |

A **tensor** is simply a grid of numbers with any number of dimensions, which is where the TPU gets its name.

### How a TPU is different

In a CPU or GPU, each calculation fetches numbers from memory and puts the result back. That traffic costs more time and energy than the math. A TPU has a **systolic array**: a grid of multipliers that pass numbers directly to their neighbors, like a bucket brigade passing water along a line without returning to the well each time.

The price is flexibility. Work that doesn't fit the grid runs poorly.

### Which one should I use?

| You want to | Choose |
| --- | --- |
| Learn, or use classic machine learning on tables | CPU |
| Train or fine-tune a neural network | GPU. Most tutorials and software assume an NVIDIA one |
| Train something huge, or serve it at scale, on Google Cloud | Compare TPU and GPU on your own model |
| Run a small model privately on a laptop or phone | NPU or the built-in GPU |
| Call a model through an API | None. It's the provider's problem |

Compare the **cost of finishing your job**, and not the price per hour or the peak speed in an advertisement.

> **Changing quickly.** In April 2026, Google [split its eighth TPU generation in two](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/): TPU 8t for training and TPU 8i for inference. That shows how different those two jobs have become. Amazon (Trainium, Inferentia) and Microsoft (Maia) also design AI chips of their own. *Checked January 2027.*

## Why it's all multiplication

Recall that [a neuron](01-neurons-and-layers.md) multiplies inputs by weights and adds them up. Do that for a whole layer and you have a matrix multiplication. Each output can be computed without waiting for the others, so all of them can run side by side.

This is the difference in picture form:

```mermaid
graph LR
    subgraph G["GPU: many at once"]
        G1["Task 1"]
        G2["Task 2"]
        G3["Task 3"]
        G4["Task 4, and thousands more"]
    end
    subgraph C["CPU: a few, one after another"]
        C1["Task 1"] --> C2["Task 2"] --> C3["Task 3"]
    end
```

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

Using fewer bits per number is called **quantization**. It is like rounding prices to the nearest dollar: you lose a little precision and save a lot of space. It is how a model built for a data center can run on a laptop. More in [fine-tuning and shrinking models](../06-using-llms/04-fine-tuning.md).

## Training and inference need different things

| | Training | Inference |
| --- | --- | --- |
| What happens | Learns the weights | Uses the weights |
| How often | Occasionally | Every request |
| Duration | Hours to months | Milliseconds to minutes |
| Priority | Total throughput | Quick response and cost per request |
| Hardware | Many GPUs linked by fast networks | From one phone to many GPUs |

When a model is too big for one GPU, it is split across several, and the connection between them becomes the bottleneck. That is why AI data centers invest so heavily in networking.

## The software side

- **CUDA** is NVIDIA's platform for running general computation on its GPUs. So much software is written for it that it's a big reason people stay with NVIDIA. AMD's equivalent is **ROCm**.
- **PyTorch**, **TensorFlow** and **JAX** are frameworks that let you write a network in Python and run it on a GPU or TPU without thinking about the details. PyTorch is the most widely used in research. JAX comes from Google and is at home on TPUs.

## Do I need a GPU to learn?

No. Every example in this repository runs on any computer with Python. For larger experiments, free notebook services such as Google Colab and Kaggle offer limited GPU time.

## Key points

- CPU for variety, GPU for the same operation many times, TPU for neural networks only.
- Parameters × bytes per parameter tells you whether a model fits.
- Training needs raw throughput, while inference needs fast, cheap responses.

---

**Next:** [section 5. Generative AI and LLMs](../05-generative-ai-and-llms/README.md) · [Section overview](README.md) · [Home](../README.md)
