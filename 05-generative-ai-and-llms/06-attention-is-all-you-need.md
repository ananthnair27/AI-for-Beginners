# The paper: "Attention Is All You Need"

> **In one line:** In 2017, eight researchers threw out the part that made language models read one word at a time, and that decision led to every major LLM since.

**Read it:** [Attention Is All You Need](https://arxiv.org/abs/1706.03762) (Vaswani and seven others, June 2017). It's short, and after this page you can follow most of it.

You'll get more out of this page after [transformers and attention](02-transformers-and-attention.md).

## Why it's worth knowing

GPT, Claude, Gemini, Llama and BERT are all transformers, or close relatives. The "T" in GPT stands for the word this paper coined. And it wasn't even about chatbots. It was about **translating** English into German and French.

A little trivia: the title [plays on the Beatles song](https://en.wikipedia.org/wiki/Attention_Is_All_You_Need) "All You Need Is Love". An early design document had pictures of the Transformers toys. The paper has been cited more than 150,000 times, and all eight authors have since left Google.

## The problem: a line of people whispering

Before 2017, the best translation systems read a sentence one word after another ([RNNs](../04-deep-learning/03-types-of-network.md)). Think of the party game in which a message is whispered along a line of people.

- **It's slow.** Person 50 can't start until person 49 has finished.
- **It forgets.** By the end of the line, the beginning has become mush.

Attention already existed by then, as a helper: the last person was allowed to look back at some notes. The paper's question was bold. **What if we send the line home, and keep only the notes?**

## The idea: a round table

Put all the words around one table. Everybody can see everybody, and they all talk at once.

- Nobody waits for a turn, so it's **fast** on hardware that does many things at a time.
- The first and last words are neighbors, so **distance stops mattering**.

```mermaid
graph TD
    subgraph T["Transformer: a round table"]
        T1["The"] <--> T2["cat"]
        T2 <--> T3["sat"]
        T1 <--> T3
    end
    subgraph R["RNN: a line of whispers"]
        R1["The"] --> R2["cat"] --> R3["sat"]
    end
```

**Where the analogy breaks:** at a real table, 50 people talking at once is noise. Attention works because each word gives every other word a *weight*, and mostly listens to the few that matter. The table also has a price: with twice as many guests, there are four times as many pairs.

## The concepts in the paper, one by one

### 1. Queries, keys and values: speed dating with name tags

Each word brings three things to the table:

| | At the table | For the word "its" |
| --- | --- | --- |
| **Query** | What I'm looking for | "I need the thing I refer to" |
| **Key** | My name tag: what I can offer | "law": "I'm a thing, and I'm singular" |
| **Value** | What I tell you if we match | The meaning of "law" |

A query is compared with every name tag. The better the match, the more of that word's value gets mixed in. The paper shows a real case: in a sentence about a law, some heads link "its" sharply to "Law". Nobody taught the model grammar.

### 2. Scaled dot-product attention: turning down the volume

The match score is a **dot product**: multiply the numbers in pairs, and add them up. With long lists of numbers, scores get large. Softmax then gives nearly all the weight to one word, and learning stalls.

It's like a microphone that is turned up too far: one voice, and distortion. Dividing by the square root of the length, `√d`, turns the volume down. That is the word "scaled".

```text
Attention(Q, K, V) = softmax(Q × Kᵀ / √d) × V
```

Read it from the inside out: compare, turn down, convert to percentages, blend.

### 3. Multi-head attention: a panel of detectives

One detective looking at a scene writes one blurred summary. Eight detectives look for eight different things, such as fingerprints, times or motives, and then compare notes.

The paper used **8 heads**. Each worked with 64 numbers in place of 512, so the total cost stayed about the same. One head alone did worse in their tests, and 32 did no better than 8.

### 4. Positional encoding: seat numbers

A round table has no first or last seat. To the model, "dog bites man" and "man bites dog" would be the same guests. So every word gets a **seat number**, mixed into its embedding.

The authors used waves of different speeds (sine and cosine), a bit like the hands of a clock: the second hand tells nearby seats apart, and the hour hand shows roughly where you are. They also tried letting the model learn its own seat numbers, and it worked equally well. Today most models use a later method called [RoPE](01-tokens-and-embeddings.md).

### 5. Encoder and decoder: a reader and a writer

```mermaid
graph LR
    A["English sentence"] --> E["Encoder: 6 layers, reads everything"]
    E -->|"keys and values"| D["Decoder: 6 layers, writes"]
    P["German words written so far"] --> D
    D --> N["Next German word"]
    N --> P
```

One person reads the whole English page and makes notes. Another writes the German, one word at a time, glancing at the notes. So attention appears in **three places**:

| Where | Who looks at whom |
| --- | --- |
| In the encoder | English words look at each other |
| In the decoder | German words look at earlier German words |
| Between the two (**cross-attention**) | German words look at the English ones |

Most chat models today keep only the writer.

### 6. Masking: no peeking

In training, the decoder is shown the complete German answer. Without a rule it would simply copy the next word. The **mask** covers everything to the right, like a sheet of paper over the answers in a textbook.

### 7. Feedforward layers: thinking it over at your desk

After the meeting, each word goes back to its own desk and processes what it heard. In the paper this layer widens 512 numbers to 2,048, and narrows them again. In modern LLMs, these layers hold [most of the parameters](08-the-numbers-behind-an-llm.md).

### 8. Residual connections and normalization: keep the original

Every step *adds* to the word, and doesn't replace it. It's like comments in the margin of a document: if a comment is useless, the text is still there. Normalization keeps the numbers in a healthy range. Without these two, deep stacks are hard to train.

## The recipe and the results

| | Base model | Big model |
| --- | --- | --- |
| Layers | 6 + 6 | 6 + 6 |
| Numbers per word | 512 | 1,024 |
| Heads | 8 | 16 |
| Parameters | 65 million | 213 million |
| Training | 12 hours on 8 GPUs | 3.5 days on 8 GPUs |
| English to German ([BLEU](../09-evaluation/02-llm-metrics.md)) | 27.3 | **28.4**, the best at that time |
| English to French | 38.1 | **41.8** |

To compare: an "8B" model today has over 100 times as many parameters as the base model.

## What the authors didn't claim

- **They didn't invent attention.** It came from earlier work on translation, from 2014. Their step was to drop everything else.
- **Attention isn't literally all you need.** The model also has feedforward layers, shortcuts, normalization and positions.
- **They didn't predict ChatGPT.** They did write that they wanted to try the idea on images, audio and video. That came true.

## What changed afterward

```mermaid
graph LR
    A["2017: the paper"] --> B["2018: BERT, the reader only"]
    A --> C["2018: GPT, the writer only"]
    C --> D["2020: GPT-3, far larger"]
    D --> E["2022: ChatGPT"]
    A --> F["2020: Vision Transformer, for images"]
```

The core is still there. [How modern LLMs differ](09-how-modern-llms-differ.md) shows which parts have been replaced.

## How to read the paper

1. Look at **Figure 1**, and find the parts above.
2. Read **section 3**, with the table of analogies beside you.
3. Read **section 4** for the argument: why this beats reading in order.
4. Look at the **pictures at the end**, where you can see what single heads look at.
5. Skip the training details on a first read.

## Key points

- The breakthrough was to remove the reading in order, and keep only attention.
- Queries search, keys advertise, values deliver.
- It won because it connects distant words directly, and because all words can be processed at once.

---

**Next:** [Semantic similarity](07-semantic-similarity.md) · [Section overview](README.md) · [Home](../README.md)
