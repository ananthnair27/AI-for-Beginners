# A short history of AI

> **In one line:** AI has moved in waves of hope and disappointment, and each wave left behind something that we still use.

History helps you to judge today's headlines. Most of them have been written before.

## The path

```mermaid
timeline
    title Seventy years in short
    1950s : Turing's question : The name "artificial intelligence" : The perceptron
    1960s and 70s : ELIZA : First winter
    1980s : Expert systems : Backpropagation : Second winter
    1990s and 2000s : Machine learning at work : Deep Blue : ImageNet
    2010s : AlexNet : AlphaGo : The transformer
    2020s : GPT-3 : ChatGPT : Reasoning models : Agents
```

## Wave 1: thinking as logic (1950s to 1970s)

In 1950, **Alan Turing** asked whether a machine could imitate a person in conversation. In 1956, a summer workshop at Dartmouth College gave the field its name. The founders hoped for large progress within a generation.

Two ideas competed from the start:

- **Symbols:** thinking means following rules.
- **Connections:** thinking means many simple units that learn. In 1958, Frank Rosenblatt presented the **perceptron**, the ancestor of [today's neurons](../04-deep-learning/01-neurons-and-layers.md).

In 1966, **ELIZA** played a therapist by turning sentences around: "I'm sad about my mother." "Tell me more about your mother." It understood nothing. People still confided in it, and its maker, Joseph Weizenbaum, was alarmed. We call this the **ELIZA effect**: we see a mind wherever something answers.

Then came the disappointment. Real problems had too many possibilities, and computers were tiny. Money dried up in the 1970s: the first **AI winter**.

**What stayed:** search methods, parts of programming languages, and a warning about chatbots.

## Wave 2: bottled expertise (1980s)

**Expert systems** wrote down what specialists know as thousands of rules. Some were very successful. Companies invested billions.

But experts can't put everything into words, every new rule collided with old ones, and the world wouldn't hold still. By the end of the decade, the second winter had come.

Quietly, in 1986, a paper by Rumelhart, Hinton and Williams made **backpropagation** widely known. It is how every large model [is trained today](../04-deep-learning/02-how-networks-learn.md).

**What stayed:** rule engines. Your bank still uses them, for good reasons.

## Wave 3: learning from data (1990s to 2011)

The goal became smaller: don't write the rules, count the examples. Spam filters, recommendations, search engines and fraud detection all grew up. It was rarely called AI, since the word had a bad name.

In 1997, IBM's **Deep Blue** beat the chess world champion, Garry Kasparov. It did so mostly with enormous calculation, and it could do nothing else.

In 2009, **ImageNet** appeared: millions of labeled pictures. It seemed a dull job at the time. It turned out to be the fuel.

**What stayed:** nearly all of [section 2](../02-machine-learning/README.md).

## Wave 4: deep learning (2012 to 2021)

In 2012, **AlexNet** won the ImageNet contest by a wide margin. The ideas were decades old. New were the amount of data, and GPUs made for games.

| Year | Event |
| --- | --- |
| 2013 | **word2vec**: words as [points on a map of meaning](../05-generative-ai-and-llms/07-semantic-similarity.md) |
| 2016 | **AlphaGo** beats Lee Sedol at Go, with a move that experts first took for a mistake |
| 2017 | **[Attention Is All You Need](../05-generative-ai-and-llms/06-attention-is-all-you-need.md)** introduces the transformer |
| 2018 | **BERT** and the first **GPT** |
| 2020 | **GPT-3** learns tasks from a few examples in the prompt. **AlphaFold 2** predicts the shapes of proteins |

## Wave 5: everyone has it (2022 to today)

In November 2022, **ChatGPT** was released. The technology wasn't new. New was that anyone could simply type.

Since then, in short: models that see and hear, open models that anyone can run, **reasoning models** that think before answering (from late 2024), and **agents** that use tools. In 2024, Nobel prizes went to work on neural networks (physics) and protein structure (chemistry). [AI right now](../AI-RIGHT-NOW.md) has the current state.

## Patterns worth remembering

**1. Ideas wait for hardware and data.** Backpropagation waited 26 years for AlexNet. So "this was tried and failed" may only mean "too early".

**2. General methods that use more computing power tend to win** over clever, handmade ones. Rich Sutton called this the **bitter lesson** in 2019. Bitter, because researchers like their clever ideas.

**3. Easy is hard, and hard is easy.** Computers beat us at chess in 1997, and still find it difficult to fold laundry. What's effortless for us took evolution the longest. This is **Moravec's paradox**.

**4. What works stops being called AI.** Route planning, spam filters and face unlock were once research.

**5. Hope runs ahead.** In each wave, real progress *and* excessive promises came together. Both were true at once, and that's probably the case today.

## Is there another winter coming?

Nobody knows. An honest comparison:

| Different this time | As before |
| --- | --- |
| Hundreds of millions of people use it every day | Huge investments, based on expectations |
| It's useful for many tasks, and not just one | Demos look better than daily use |
| It earns money | Promises of human-like AI "in a few years" |

Whatever happens to the prices of shares, the useful parts will stay, as they did after every wave.

## Key points

- Progress came when methods, data and hardware were ready together.
- Each wave overpromised, and each left something useful.
- People see minds in machines easily. That was true in 1966, and it still is.

---

**Next:** [From software to a team of agents](09-from-software-to-agent-teams.md) · [Section overview](README.md) · [Home](../README.md)
