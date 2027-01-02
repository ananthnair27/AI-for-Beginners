# Images and multimodal models

> **In one line:** Diffusion models make images by removing noise step by step, and multimodal models handle text, images and sound together.

## Diffusion

### An analogy: shapes in the clouds

You look at a random cloud, and a friend says "I see a rabbit". Now you see it too: that bump could be an ear. If you could push the cloud around a little at a time, each push making it slightly more rabbit-like, you would end up with a rabbit.

A diffusion model does that with random pixels, and your text prompt is the friend.

### How it learns

1. Take a real image and add a little random noise. Keep adding until only static is left. This needs no learning.
2. Train a network to look at a noisy image and predict the noise that was added.

```mermaid
graph LR
    A["Clear photo"] -->|"add noise"| B["Grainy photo"] -->|"add noise"| C["Pure static"]
    C -.->|"remove noise"| D["Blurry shapes"] -.->|"remove noise"| E["New image"]
```

### How it creates

Start with pure static. Predict the noise, remove some of it, and repeat, often for a few dozen steps. Each random start gives a different picture, which is why the same prompt gives different results.

The text prompt steers every step. Many models also work on a compressed version of the image, called a **latent**, because that is much faster than working on full-size pixels.

**Where the analogy breaks:** you imagine the rabbit, because you know what rabbits are. The model has only learned which pixel patterns tend to go with which words. That's why early models drew hands with six fingers: they knew what hands look like, not how hands work.

## How text and images got connected

**CLIP** (2021) learned from hundreds of millions of image and caption pairs. It places pictures and words on the same [map of meaning](01-tokens-and-embeddings.md), so a photo of a dog lands near the words "a photo of a dog". That shared map made it possible to steer images with text, and to search photos by description.

## Multimodal models

A **modality** is a kind of information: text, image, audio, video. A **multimodal** model handles more than one.

The trick is to turn everything into tokens. An image is cut into small squares, each square becomes an embedding, and the transformer processes it alongside the words. To the model, a picture is another kind of sentence.

| Task | In | Out |
| --- | --- | --- |
| Describe a photo, read a chart | Image and text | Text |
| Create an illustration | Text | Image |
| Transcribe a meeting | Audio | Text |
| Read an article aloud | Text | Audio |
| Live voice conversation | Audio | Audio |

Not every image generator uses diffusion. Some models generate images as a sequence of tokens, much as an LLM writes text, and some combine the two.

For sound, see [Speech: how machines listen and talk](11-speech.md).

## Worth being careful about

- **Reading mistakes.** Vision models can misread small text, count wrongly, or mix up left and right. Check numbers taken from a chart.
- **Deepfakes.** Realistic fake images, voices and videos are easy to produce. Get consent before using a real person's likeness, and label generated media.
- **Hidden instructions.** An image can contain text meant to manipulate a model. This matters once an agent can act on what it sees. See [security](../11-guardrails-and-security/01-why-ai-needs-guardrails.md).

## Key points

- Diffusion learns to remove noise, then uses that to turn static into pictures.
- Multimodal models turn every kind of input into tokens or embeddings.
- Seeing isn't the same as understanding, so verify the details.

---

**Next:** [The paper: "Attention Is All You Need"](06-attention-is-all-you-need.md) · [Section overview](README.md) · [Home](../README.md)
