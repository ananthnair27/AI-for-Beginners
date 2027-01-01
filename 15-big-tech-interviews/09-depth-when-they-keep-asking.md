# Depth: when they keep asking why

> **In one line:** In a depth round, each answer leads to the next "why?", so learn chains of reasons and not single facts.

## An analogy: digging a well

Anyone can scratch the ground in twenty places. The interviewer wants to see one place where you reach water. They dig until you don't know any more. **That's normal**, and not a failure. What counts is how deep it was, and what you do at the bottom.

**Where the analogy breaks:** a well can be too deep to be useful. Here you can stop and say, "below this I'd be guessing."

Each ladder below starts easy. Cover the answers, and see how far you get.

```mermaid
graph TD
    A["What is it?"] --> B["Why is it built like that?"]
    B --> C["What happens without it?"]
    C --> D["What does it cost?"]
    D --> E["What do people use instead, and why?"]
    E --> F["At the bottom: I don't know, and I'd check it like this"]
```

## Ladder 1: attention

<details><summary>What does attention do?</summary>

For each word, it calculates how relevant all the others are, and mixes in their information by those weights.
</details>

<details><summary>Why divide by √d?</summary>

A dot product adds up d products, so its spread grows with √d. Large scores make softmax choose one word with nearly 100%, and then the gradients almost vanish. Dividing keeps the spread near 1, whatever the size.
</details>

<details><summary>Why several heads, and not one large one?</summary>

One softmax gives one pattern of weights. Several heads can follow several relations at once. The total cost is about the same, since each head is smaller.
</details>

<details><summary>What does it cost, and where does it hurt?</summary>

Calculating grows with the square of the length. When writing, the KV cache grows with the length, and often limits how many users fit on a GPU.
</details>

<details><summary>How do people reduce that?</summary>

FlashAttention calculates the same result without storing the full table. Grouped-query attention shares keys and values between heads, so the cache shrinks. Sliding windows and sparse attention look at only some words, and lose something. Each attacks a different cost: calculation, cache, or both.
</details>

## Ladder 2: training doesn't work

<details><summary>The loss becomes NaN after 2,000 steps. What do you check?</summary>

Learning rate and warmup first. Then the batch at that step: empty, or extremely long? Then the size of the gradients before it happened, and number formats: FP16 overflows above 65,504, while BF16 has a far larger range. Logarithm or division by zero in my own loss.
</details>

<details><summary>Why does clipping gradients help?</summary>

It limits the length of one step, and keeps its direction. One strange batch can then no longer throw the model far away. It treats the symptom, so if it clips at each step, something else is wrong.
</details>

<details><summary>Why Adam, and not plain SGD?</summary>

Adam gives each parameter its own step size, from averages of the gradient and of its square. That helps when gradients differ a lot in size, as in transformers. It costs two more numbers per parameter.
</details>

<details><summary>And what does the W in AdamW change?</summary>

Weight decay pulls weights toward zero. In plain Adam with an L2 penalty, that pull is divided by the same averages as the gradient, so weights with large gradients are hardly decayed. AdamW applies the decay separately, and equally to all.
</details>

<details><summary>You double the batch. What about the learning rate?</summary>

A common rule is to raise it too: in proportion for SGD, and often by the square root for Adam. With larger batches, the gradient is less noisy, and beyond some size there's hardly any gain. I'd treat the rule as a start, and test.
</details>

## Ladder 3: after pre-training

<details><summary>Why isn't a pre-trained model a good assistant?</summary>

It continues text. Asked a question, it may write more questions. It was never shown that answering is what's wanted.
</details>

<details><summary>How does DPO differ from RLHF with PPO?</summary>

RLHF trains a reward model from comparisons, and then improves the model against it with reinforcement learning. DPO shows that the same goal can be reached with an ordinary loss directly on the pairs. It's simpler and more stable. But it learns only from fixed pairs, and doesn't explore new answers.
</details>

<details><summary>What is reward hacking? Give an example.</summary>

The model finds a way to get a high score without what we meant: longer answers because judges like length, or tests that pass because they were changed. So mix several rewards, limit the distance from the starting model, and read samples.
</details>

<details><summary>Why did learning from checkable rewards become so important?</summary>

For math and code, a program can check the answer. That reward is hard to cheat, costs little, and never gets tired, so models can practice on millions of tasks. It's the basis of many reasoning models. It's harder where nobody can check automatically, such as for good advice.
</details>

## Ladder 4: serving

<details><summary>Why does the first token take longer than the others?</summary>

It waits in the queue, and the whole prompt must be read first. After that, each new token only needs one pass for itself, with the rest taken from the KV cache.
</details>

<details><summary>Why is writing limited by memory speed, and not by calculation?</summary>

For each token, all weights must be read from memory, and little is calculated with each. An example: 70 GB of weights at 2 TB per second allows at most about 30 passes per second, however fast the chip calculates. Batching helps, because one read serves many users.
</details>

<details><summary>How can speculative decoding be faster *without* changing the answers?</summary>

A small model suggests several tokens. The large one checks them all in one pass, which costs about as much as writing one. Accepted tokens are free time. With the right rule for accepting and rejecting, the result has exactly the same probabilities as the large model alone.
</details>

<details><summary>When does it make things slower?</summary>

When suggestions are often wrong, or when the GPU is already full. Then it's calculation that's scarce, and rejected work is wasted.
</details>

## Ladder 5: statistics and experiments

<details><summary>What is a p-value?</summary>

The chance of a result at least this extreme, *if there were no real difference*. It isn't the chance that the new version is better.
</details>

<details><summary>You look at the test each day and stop when p is below 0.05. What's wrong?</summary>

You get many chances to be lucky, so false alarms become far more frequent than 5%. Fix the length beforehand, or use methods made for repeated looking.
</details>

<details><summary>The experiment shows +1%, and after release nothing is visible. Why?</summary>

Among many tests, the winners are partly lucky, so their effects are overestimated (*winner's curse*). Or users were curious about something new, and that faded. Or the two groups influenced each other. A small group that stays on the old version for months would show the truth.
</details>

<details><summary>All parts got better, and the total got worse. Is that possible?</summary>

Yes, it's Simpson's paradox. The mix has changed, for example more new users, who have lower numbers anyway. So compare within groups, and check that the groups in the test have equal sizes.
</details>

## At the bottom

When you don't know, there's a good way: **say so, reason, and say how you'd check.**

> "I don't know how Muon handles that. It's an optimizer that works with whole matrices, so I'd expect it to treat single vectors separately. I'd look in the paper, and try it on a small model."

Making something up is the one thing that's hard to forgive, because then the interviewer doubts all your other answers too.

## Know your own project

They'll dig deepest in what's on your résumé. For each project, know: the numbers, why this model and not another, what failed, what you'd do differently, and what *you* did, as opposed to the team.

## Key points

- Prepare chains: what, why, what if not, what does it cost, what instead.
- Reaching the bottom is normal. Bluffing isn't.
- The most questions come about your own work.

---

**Next:** [Your stories, and a plan for eight weeks](10-your-stories-and-a-plan.md) · [Section overview](README.md) · [Home](../README.md)
