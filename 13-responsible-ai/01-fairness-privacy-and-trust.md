# Fairness, privacy and trust

> **In one line:** AI repeats the patterns in its data, including the unfair ones, so somebody has to look for the harm on purpose.

## Bias

A model is like a mirror held up to its data. If the past was unfair, the reflection is too, and it can look objective because a computer produced it.

> **A real case.** Amazon tested a hiring tool trained on ten years of resumes, most of them from men. It learned to mark down resumes containing the word "women's", as in "women's chess club captain". According to a [2018 Reuters report](https://www.cnbc.com/2018/10/10/amazon-scraps-a-secret-ai-recruiting-tool-that-showed-bias-against-women.html), the company dropped the project.

### Where it gets in

| Source | Example |
| --- | --- |
| **History** | Past decisions were unfair, and the model copies them |
| **Who is missing** | Few photos of darker skin, so more mistakes for darker skin |
| **The label** | Using *money spent on care* to stand for *how ill someone is*, which underrates people with less access to care |
| **Use** | A tool built for one country, used in another |

### What helps

- Compare error rates across groups, not just the overall score.
- Ask who isn't in the data.
- Look for **proxies**, such as a ZIP code standing in for ethnicity.
- Include people who will be affected, early on.
- Decide what "fair" means here. Different mathematical definitions can conflict, so it's a choice about values, not only a calculation.

Bias can enter at each step, and then it feeds itself:

```mermaid
graph LR
    A["The world, as it was"] --> B["Data: who is missing?"]
    B --> C["Labels: whose opinion?"]
    C --> D["Goal: what do we reward?"]
    D --> E["Use: who decides, and who can appeal?"]
    E -->|"its decisions become new data"| A
```

## Privacy

- **Collect less.** Data you don't have can't leak.
- **Know where it goes.** Before pasting something into an AI tool, check whether it is stored or used for training.
- **Models can remember.** A model can sometimes repeat rare text it saw in training, including personal details.
- **Mask it.** Remove names and numbers before sending data to a model, when they aren't needed.

Techniques for going further include **differential privacy**, which adds carefully measured noise so that no individual stands out, and **federated learning**, which trains on people's devices so that raw data never leaves them. [Privacy methods](03-privacy-methods.md) shows both with numbers.

## Transparency and explanations

People affected by a decision deserve to know that AI was involved, and why it went the way it did.

- **Simple models** such as a small decision tree can be read directly.
- **Complex models** need tools. **SHAP** and **LIME** estimate how much each input influenced one prediction.
- **LLMs** can write an explanation of their answer, but it may not reflect what really happened inside. Treat it as a claim to check.

**Model cards** and **data sheets** record what a model is for, what it was trained on, and where it fails.

## Truth and misuse

- **Misinformation:** convincing false text, images and voices are cheap to make. Label generated media, and be skeptical of surprising content.
- **Copyright:** whether training on protected work is allowed, and who owns the output, depends on the country and is still being fought over in court.
- **Overreliance:** people tend to accept a computer's suggestion, which is known as **automation bias**. Show uncertainty and sources, and make checking easy.

## People and planet

- **Work:** AI often changes some of the tasks in a job before it replaces the whole job. The effects aren't shared equally, and forecasts vary widely.
- **Hidden labor:** people label data and review disturbing content, sometimes for low pay.
- **Energy and water:** training and running large models uses both. Choosing a smaller model that does the job is good for the bill and the planet.

## Key points

- Bias comes from data, labels, and the way a system is used.
- Measure results group by group.
- An explanation from an LLM isn't proof.

---

**Next:** [Rules and oversight](02-rules-and-oversight.md) · [Section overview](README.md) · [Home](../README.md)
