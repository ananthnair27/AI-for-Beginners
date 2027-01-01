# Estimating out loud

> **In one line:** A rough number in one minute tells you whether you need one server or a thousand, and that decides the design.

## An analogy: packing a moving van

Nobody measures each box. You look at the flat and say "that's two trips". If you were wrong by a third, it's still two trips. If you were wrong by ten times, you ordered the wrong vehicle. Estimating protects you from being wrong by ten times.

**Where the analogy breaks:** you can see the flat. In an interview, you *choose* the numbers, so say them first and ask whether they're reasonable.

## Numbers worth remembering

| Thing | Round number |
| --- | --- |
| Seconds in a day | 86,400. **Use 100,000** |
| 1 million a day | About 12 per second. **Use 10** |
| 1 billion a day | About 12,000 per second |
| Peak against average | 2 to 3 times |
| A token | 4 characters, ¾ of an English word |
| One stored number | 4 bytes, or 2 at 16 bits, or 1 |
| Reading from memory | 100 nanoseconds |
| Reading from an SSD | 100 microseconds |
| Call within a data center | 0.5 milliseconds |
| Call across an ocean | 150 milliseconds |
| Memory of one large GPU | 80 to 200 GB or more |

## The method

1. Say the assumption. "Ten million users, each asks 8 questions a day."
2. Multiply in powers of ten.
3. Turn it into "per second", then into peak.
4. Turn that into machines, bytes or dollars.
5. **Say what it means.** "So one database is fine." This is the step that people forget.

```mermaid
graph TD
    A["Users"] -->|"× actions per day"| B["Per day"]
    B -->|"÷ 100,000"| C["Per second"]
    C -->|"× 3"| D["At peak"]
    D -->|"÷ what one machine can do"| E["Machines"]
    E -->|"÷ 0.7"| F["With room to spare"]
```

## Practice

Cover the answer. Give yourself two minutes each, and speak.

<details><summary>1. How much memory do vectors for 1 billion items need?</summary>

128 numbers each, 4 bytes: 1 billion × 512 bytes = **512 GB**, before the index.

*Meaning:* too much for one normal machine. Either split it over several, or compress each vector to 32 bytes, which makes 32 GB. With compression, check the best few hundred again with exact vectors.
</details>

<details><summary>2. A feed has 500 million daily users, who open it 10 times a day. Each time, 500 posts are scored. How many scores per second?</summary>

500 million × 10 = 5 billion a day, which is about 58,000 per second, and 116,000 at peak. Times 500 = **58 million scores per second**.

If one server does 200,000 per second, that's 290 servers, and about 420 with room to spare.

*Meaning:* feasible, but each extra millisecond per score costs real money. That's why ranking happens in stages.
</details>

<details><summary>3. What does it cost to answer 1 million support questions a month with an LLM?</summary>

3,000 tokens in and 300 out. Say $1 per million in and $5 out.

In: 3 billion × $1 per million = $3,000. Out: 300 million × $5 per million = $1,500. Together **$4,500 a month**, or about half a cent each.

*Meaning:* if a person costs several dollars per question, the model's price hardly matters. Quality does.
</details>

<details><summary>4. How many GPUs for a 70-billion-parameter model at 16 bits?</summary>

70 billion × 2 bytes = 140 GB, only for the weights. Plus memory for conversations.

*Meaning:* at least two 80 GB cards, which would leave just 20 GB, so four is comfortable. At 4 bits, the weights are 35 GB, and one card is enough, if the quality holds. Test that.
</details>

<details><summary>5. How long does it take to put 10 million documents into a search index?</summary>

10 pieces each = 100 million pieces. If one GPU embeds 2,000 per second: 50,000 seconds, or about **14 hours**. With 8 GPUs, under 2 hours.

*Meaning:* changing the embedding model is a planned job for a night, and not a quick setting.
</details>

<details><summary>6. A training run uses 512 GPUs for 30 days. What does it cost, and how often will it fail?</summary>

512 × 720 hours × $2.50 = **$920,000**. If each of the 64 machines fails once a year on average: 64 ÷ 365 × 30 = about **5 failures** during the run.

*Meaning:* automatic restart is part of the plan, and a 10% faster run saves $90,000.
</details>

<details><summary>7. Is it possible to have a person check 0.1% of 1 billion posts a day?</summary>

That's 1 million a day. At 30 seconds each and 6 productive hours, one person does 720. So about **1,400 people**, every day, without weekends.

*Meaning:* choose which posts to check very carefully. Spend people on uncertain cases with many viewers.
</details>

## A few warnings

- **Don't be exact.** 86,400 × 37 in your head helps nobody.
- **Round honestly**, and say "roughly".
- **Check with common sense.** If your chatbot needs more GPUs than a country owns, look for a mistake.
- **Don't estimate what doesn't matter.** Ask: would another number change the design?

For LLMs, [the numbers behind an LLM](../05-generative-ai-and-llms/08-the-numbers-behind-an-llm.md) has more, with a script.

## Key points

- Say the assumption, multiply in tens, and say what it means.
- Divide by 100,000 to get from a day to a second.
- Being within three times is fine. Being wrong by a hundred is a different design.

---

**Next:** [Design: a ranked feed](04-design-a-ranked-feed.md) · [Section overview](README.md) · [Home](../README.md)
