# What is generative AI?

> **In one line:** Generative AI (GenAI) creates new content, such as text, images, audio, video or code, instead of only labeling or predicting.

## Judging and making

Most of the AI in the earlier lessons *judges*. It takes something complicated and returns something simple: spam or not, cat or dog, a price. This is called **discriminative** AI.

Generative AI *makes*. It returns something complicated: a paragraph, a picture, a working function.

| | Discriminative | Generative |
| --- | --- | --- |
| Question it answers | "What is this?" | "What would one of these look like?" |
| Photo of a dog | "Dog, 97% likely" | Draws a dog that never existed |
| Email | "Spam" | Writes the reply |

```mermaid
graph LR
    A["Photo"] --> B["Discriminative model"] --> C["Label: cat"]
    D["The words: a cat on a sofa"] --> E["Generative model"] --> F["A new picture"]
```

## An analogy: the critic and the musician

A music critic can hear four bars and say "that's blues". A blues musician can play a new solo that nobody has heard before, yet everyone recognizes as blues.

Both learned from listening to a lot of music. The critic learned where the boundaries between styles are. The musician learned the patterns well enough to produce more.

**Where the analogy breaks:** a musician means something by a solo. A generative model produces what is *likely* given its training and your request. Likely is often useful and correct, but it isn't the same as true. That gap is where hallucinations come from.

## How can a machine make something new?

The main idea is simpler than the results suggest.

**For text,** the model repeatedly predicts the next small piece:

```text
The capital of France is  →  Paris
The capital of France is Paris  →  .
```

Do that one piece at a time and you get a sentence, an essay, or a program.

**For images,** many models start with random static, like an untuned television, and remove the noise step by step until a picture matching your description appears. This is called *diffusion*.

It is not copying and pasting from a database. The model stores patterns in its parameters. It can still sometimes reproduce passages it saw often in training, which is one reason copyright and privacy questions matter. See [section 11](../13-responsible-ai/README.md).

## Two terms you'll hear constantly

**Foundation model.** A large model trained on broad data that can be adapted to many jobs. Older AI was one model per task. A foundation model is more like a well-educated new hire, who can be pointed at many tasks with a short briefing.

**Large language model (LLM).** A foundation model trained mainly on text. GPT, Claude, Gemini and Llama are families of LLMs. Many now accept images or audio as well, which makes them *multimodal*.

The **model** and the **product** are different things. ChatGPT is a product, and the GPT models are what run inside it. The product adds the chat window, memory, search, and safety checks.

## What it is good and bad at

| Good at | Weak at |
| --- | --- |
| Drafting, rewriting, summarizing | Knowing when it is wrong |
| Explaining a topic at different levels | Facts after its training cutoff, unless it can search |
| Writing and explaining code | Giving the same answer every time |
| Turning messy text into structured data | Exact arithmetic and counting, unless it uses a tool |
| Brainstorming | Reliable citations, unless it is given sources |

## The inbox example

The filter could only sort your mail. A generative model can read a long thread, summarize it in two lines, and draft a polite reply in your style. You still press send.

## Common mix-ups

- **"GenAI replaced the other kinds."** It sits beside them. Your bank still uses ordinary ML for fraud, because it is faster, cheaper and easier to check.
- **"It looked it up."** By default an LLM answers from patterns learned in training. It only looks something up if it has been connected to search or documents.
- **"It sounded sure, so it must be right."** Fluency and accuracy are separate. Check anything that matters.

## Key points

- Discriminative AI judges, and generative AI makes.
- Text models work by predicting the next piece, over and over.
- Output is *plausible* first. Whether it is true needs checking.

[Section 5](../05-generative-ai-and-llms/README.md) explains how LLMs work inside.

---

**Next:** [What is agentic AI?](05-what-is-agentic-ai.md) · [Section overview](README.md) · [Home](../README.md)
