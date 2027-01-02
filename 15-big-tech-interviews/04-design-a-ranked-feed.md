# Design: a ranked feed

> **In one line:** Choose ten posts out of millions in a fifth of a second, so that people are glad they came, and not merely unable to stop.

**The task:** "Design the system that orders the home feed of a social app."

This is the best-known ML design question, and the same skeleton answers videos, products, jobs and ads. Try it alone for 45 minutes first. Then compare. This is *one* good answer, and there are others.

New to this? Read [Recommender systems](../02-machine-learning/10-recommender-systems.md) first.

## 1. Clarify

| Question | Assumed answer |
| --- | --- |
| What's the goal? | People find it worth their time, and return |
| Where do posts come from? | Friends, groups, and recommended strangers |
| Scale? | 500 million daily users, 10 visits each |
| Time? | 200 ms at P99 for the ranking |
| Must never happen? | Harmful posts spread. New users see an empty page |

About 58,000 requests per second, twice that at peak ([calculated here](03-estimating-out-loud.md)).

## 2. The ML task

For a pair of user and post, predict the chance of several actions: like, comment, share, long view, *hide*, *report*. Combine them:

```text
score = 1 × P(like) + 5 × P(comment) + 10 × P(share) − 50 × P(hide) − 500 × P(report)
```

The weights are a **product decision**, and not learned. Find them with experiments and surveys. Say aloud: "If we count comments too highly, we promote arguments."

## 3. The whole picture

```mermaid
graph TD
    subgraph Offline
        L["Logs: shown, and what people did"] --> T["Training: every day, or all the time"]
        T --> E["Evaluate"]
        E --> R["Registry"]
    end
    subgraph Online
        U["User opens the app"] --> C["Candidates: 2,000 posts"]
        C --> F["Filter: blocked, seen, harmful"]
        F --> P["Small ranker: 500 left"]
        P --> K["Large ranker: several predictions"]
        K --> Z["Final order: variety, freshness, ads"]
        Z --> S["Screen"]
    end
    R --> P
    R --> K
    S -->|"what was shown, and where"| L
    X["Feature store"] --> P
    X --> K
```

## 4. Data and features

**Labels** come from behavior, so they have faults. Name them before the interviewer does:

| Fault | Repair |
| --- | --- |
| **Position bias:** the top is clicked because it's at the top | Give the position to the model in training, and set it to the same value for all when serving |
| **Selection bias:** we only know reactions to what we showed | Show a small share at random, and learn from that |
| **Few positives** | Keep all positives, sample the negatives, and correct the predicted chance afterward |
| **Delay:** a comment may come an hour later | Wait for a set time before labeling |

**Features:**

- **User:** language, what they liked lately, how active they are
- **Post:** type, age, embeddings of text and image, early reactions
- **Both together:** how often this user reacts to this author. *Often the strongest of all*
- **Context:** time, device, connection

Some must be fresh within seconds, such as what the person just did. Those come from a stream. Others are calculated nightly.

## 5. The models

**Candidates** come from several sources at once: friends' new posts, groups, and a **two-tower model**. One network turns the user into a vector, another turns the post into one, and a [vector index](../05-generative-ai-and-llms/07-semantic-similarity.md) finds close pairs.

*Why two towers?* Post vectors can be calculated beforehand. Only the user's is made live. *What's the price?* The two never meet before the end, so it can't see fine combinations. Good for a rough choice, and not for the final order.

**Ranking:**

1. **Baseline:** newest first, then logistic regression.
2. **Solid:** one network with a shared part and one output for each action (*multi-task learning*). Rare actions, such as shares, profit from what's learned from common ones.
3. **Next:** a transformer over the person's last hundreds of actions.

Loss: log loss for each output, added up with weights. Since we add up chances, they must be **calibrated**: of the posts with 5%, about 5% should get a like.

**Final order:** not three posts from one author in a row, some from new authors, and limits for borderline content. Rules are fine here.

## 6. Evaluate

- **Offline:** AUC and log loss for each action, NDCG for the order, and calibration. Train on days 1 to 14, test on day 15. Also by country, new users, and small creators.
- **Online:** an A/B test for two weeks or more. Main metric: people who return, or a survey, "was this worth your time?" Guardrails: hides, reports, speed, and variety of authors.
- **Trap:** friends influence each other, so the groups in the test aren't independent (*network effects*). Then test by whole regions or groups of friends.

## 7. Serve and watch

| Step | Time at P99 |
| --- | --- |
| Candidates, all sources at the same time | 40 ms |
| Features for 2,000 posts | 40 ms |
| Small ranker | 20 ms |
| Large ranker, in batches on GPUs | 60 ms |
| Rules | 10 ms |
| Spare | 30 ms |

- **If the large ranker is late:** use the order of the small one. Nobody will notice.
- **Watch:** score averages by model, missing features, share of sources, and calibration.
- **Retrain** daily, with a gate. Fresh models matter here, because topics change in hours.

## 8. Questions that will follow

<details><summary>A new user arrives. What do you show?</summary>

Popular posts for their country and language, with variety, so you learn quickly. Ask for some interests at sign-up. Use context such as language. After ten or twenty actions, the user vector starts to help. For *new posts*: rely on content embeddings and the author, and give each a small guaranteed audience.
</details>

<details><summary>Offline AUC rose by 1%, and the A/B test shows nothing. Why?</summary>

In the order I'd check: are features the same live as in training? Did the page get slower? Is AUC measuring order *across* users, while what matters is order *within* one? Is the gain in posts that the later rules remove? Are logs biased toward the old model? And was the test large enough to see an effect of that size?
</details>

<details><summary>People spend more time, and say they're less happy. What do you do?</summary>

Believe them. Time is a stand-in, and it has stopped standing for what we want. I'd add the survey answer as a target, predict it for everybody, raise the weight of negative signals, and keep a small group of users on the old version for months to see long-term effects.
</details>

<details><summary>How would you put an LLM into this?</summary>

Not in the live ranking of 2,000 posts, since it's too slow and expensive. Offline: to describe posts by topic and quality as features, to label data for a small model, and to explain why something is shown.
</details>

## The same skeleton elsewhere

| System | What changes |
| --- | --- |
| **Short videos** | Fewer friends, more strangers. Watch time relative to length |
| **Products** | Buying is rare and late. Price and stock matter |
| **Places nearby** | First filter by distance, with a map grid. Opening hours |
| **Ads** | Chance × bid, so calibration is money. Budgets that must last the day |
| **Notifications** | The best choice is often *nothing*. Limit how many per person |

## Key points

- Many, some, few: candidates, ranking, rules.
- Predict several actions, and choose the weights with care.
- Talk about biased logs before you're asked.

---

**Next:** [Design: a chat assistant for millions](05-design-a-chat-assistant.md) · [Section overview](README.md) · [Home](../README.md)
