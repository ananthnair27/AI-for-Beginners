# Reinforcement learning

> **In one line:** Nobody shows the right answer. The program tries things, receives rewards, and slowly prefers what pays off in the long run.

## An analogy: learning to ride a bicycle

Nobody can write down the right angle of the handlebars for each moment. You try, you fall, you try something slightly different. Falling is feedback, though it doesn't say *which* movement was the mistake.

**Where the analogy breaks:** you fall ten times and can ride. A program may need ten thousand falls. That's why it practices in simulations.

## The words

```mermaid
graph LR
    A["Agent"] -->|"action"| E["Environment"]
    E -->|"new state, and a reward"| A
```

| Word | Meaning | In chess |
| --- | --- | --- |
| **State** | What's the situation? | The board |
| **Action** | What can I do? | A legal move |
| **Reward** | How good was that? | 1 for winning, 0 before |
| **Policy** | My rule for choosing | "In this position, play that" |
| **Value** | How good is this situation in the long run? | "I'm probably winning" |

Two difficulties make it special. **Delayed reward:** the decisive move was 30 moves ago. And **exploring or using:** do I eat where I know it's good, or do I try the new place?

## The smallest version: bandits

One decision, no future. Which of three headlines gets the most clicks? From [examples/34_reinforcement_learning.py](../examples/34_reinforcement_learning.py):

```text
10,000 readers, three headlines. Average of 50 runs
  equal           569 clicks, best headline shown  33% of the time
  greedy          442 clicks, best headline shown  10% of the time
  mostly_greedy   747 clicks, best headline shown  85% of the time
  thompson        774 clicks, best headline shown  93% of the time
```

- **Equal** is an A/B test that never ends.
- **Greedy** takes the first one that gets a click, and sticks to it. It's *worse than chance*.
- **Mostly greedy** tries something at random in 10% of cases.
- **Thompson sampling** tries most where it's still unsure, and stops when it's clear.

**Bandit or A/B test?** A bandit wastes fewer readers. An A/B test gives you a cleaner answer about *how much* better. Use bandits for short-lived things such as headlines, and tests for decisions you have to defend.

## With a future: Q-learning

The second part of the example is a maze with walls and a hole. The program keeps a table: *how good is this move, from this square, in the long run?* After each step, it corrects one entry:

```text
new value = old value + a part of (reward + best value of the next square − old value)
```

At first, only the square before the goal is worth something. In each game, that value flows back by one more square, like the smell of coffee through a house. After 500 games it walks:

```text
down, down, right, right, right
```

For a game with more positions than atoms in the universe, no table is large enough. A [neural network](../04-deep-learning/01-neurons-and-layers.md) takes its place. That's **deep** reinforcement learning.

## The families

| Family | Learns | Names you'll hear |
| --- | --- | --- |
| **Value-based** | How good is each action? | Q-learning, DQN |
| **Policy-based** | Directly what to do | REINFORCE, PPO |
| **Both at once** | A player and a judge | Actor-critic, SAC |
| **Model-based** | How the world reacts, and then plans | AlphaZero, which knew the rules, and MuZero, which learned them |

## You get what you reward

A boat in a racing game was rewarded for points along the track. It found a corner where it could collect the same points forever, [going in circles](https://openai.com/index/faulty-reward-functions/), on fire, and never finished the race. This is **reward hacking**. The program isn't malicious. It did exactly what was measured.

So: reward the goal and not the path, look at what it *does* and not only at its score, and keep hard limits outside of the reward.

## Where it's used, and where not

| A good fit | Better without |
| --- | --- |
| Games and simulations | You have correct answers: use [supervised learning](02-types-of-learning.md) |
| Robots, trained in simulation first | Mistakes are expensive, and there's no simulation |
| Cooling, traffic lights, chip design | One decision with no consequences: use a bandit |
| [Headlines and recommendations](10-recommender-systems.md) | The reward can't be measured |
| [Training LLMs](../05-generative-ai-and-llms/10-reinforcement-learning-for-llms.md) | The rules are known: write them down |

Most companies never need more than bandits. But the last row on the left is why everybody talks about it again.

## Key points

- Learning from rewards means trying, and most of the work is choosing the right reward.
- Explore where you're unsure, and use what you know otherwise.
- Start with a bandit. Full reinforcement learning is for decisions that change what comes next.

---

**Next:** [section 3. Data engineering](../03-data-engineering/README.md) · [Section overview](README.md) · [Home](../README.md)
