# Trees, forests and boosting

> **In one line:** For data in tables, many small decision trees working together are still one of the strongest and most practical methods there is.

LLMs get the headlines. Meanwhile, prices, credit risks, deliveries and fraud are mostly handled by the methods on this page.

## One tree: a game of twenty questions

A **decision tree** asks yes or no questions, one after another:

```mermaid
graph TD
    A{"Size over 67 square meters?"} -->|Yes| B{"Within 22 minutes of the center?"}
    A -->|No| C{"Within 22 minutes of the center?"}
    B -->|Yes| B1["Rent about 1,700"]
    B -->|No| B2["Rent about 1,150"]
    C -->|Yes| C1["Rent about 1,050"]
    C -->|No| C2["Rent about 725"]
```

**How does it choose the questions?** It tries every column and every cut point, and keeps the one that leaves the *purest* groups. For numbers, that means the smallest error. For categories, it means groups with mostly one answer, measured by **Gini impurity** or **entropy**. Then it repeats inside each group.

| Good | Bad |
| --- | --- |
| Anyone can read it | Left alone, it memorizes the data |
| No scaling needed, and copes with odd values | Change a few rows, and you may get a different tree |
| Finds combinations by itself: "large *and* central" | Can't go beyond what it has seen: a mansion gets the rent of the largest flat |

A single tree is easy to explain and rarely the most accurate. The trick is to use many.

## Forest: ask a crowd

A **random forest** grows hundreds of trees and averages their answers. But if all trees saw the same data, they'd all be the same. So each one gets:

- a random draw of the rows, and
- a random choice of columns at each question.

**Analogy: guessing the weight of a cow.** One visitor at a fair is badly off. The average of 800 visitors is remarkably close, because some guess too high and some too low. It only works if they don't copy each other. That's why the trees are made different on purpose.

**Where the analogy breaks:** if all visitors are fooled by the same thing, such as a very woolly cow, the average is fooled too.

## Boosting: a relay of repairers

In a forest, the trees work independently. In **gradient boosting**, they work in turn, and each one repairs what's left over from those before.

**Analogy: golf.** The first shot goes toward the hole. The second starts where the first one landed. Each shot is shorter and corrects the remaining distance.

[`21_boosted_trees.py`](../examples/21_boosted_trees.py) predicts the rent of six apartments, with one question per tree:

```text
start: always guess 1067, average miss 283
tree  1: size <= 67.5? yes -179, no +358   average miss now 226
tree  2: minutes <= 22.5? yes +200, no -200   average miss now 160
tree  3: size <= 42.5? yes -202, no +101   average miss now 125
tree  4: minutes <= 22.5? yes +100, no -100   average miss now 93
tree 10: size <= 32.5? yes -65, no +13   average miss now 36
tree 30: size <= 67.5? yes -2, no +4   average miss now 4
```

Read the first lines aloud: "Guess the average. Large flats cost more, so add 358 (but only half of it, to be careful). Central ones cost more, so add 200." Nobody told it that location matters.

Be suspicious of the last line, though. A miss of 4 on six apartments isn't wisdom. It has **memorized** them. With real data, you'd watch the error on [separate data](03-from-data-to-model.md), and stop when it no longer falls.

## Forest or boosting?

| | Random forest | Gradient boosting |
| --- | --- | --- |
| **Trees** | Deep, independent | Shallow, one after another |
| **Main risk** | Large and slow to use | Overfitting, if you let it run |
| **Effort** | Good with standard settings | Better with some tuning |
| **Use it** | As a first strong baseline | When you want the best result |

The popular libraries for boosting are **XGBoost**, **LightGBM** (very fast on large data) and **CatBoost** (handles categories well).

### The settings that matter

| Setting | Too low | Too high |
| --- | --- | --- |
| **Learning rate** (how much of each repair to accept) | Needs many trees | Unsteady, overfits |
| **Number of trees** | Not finished | Overfits. Use *early stopping* and let the data decide |
| **Depth** | Misses combinations | Memorizes. 3 to 8 is typical |
| **Smallest group size** | Memorizes single rows | Too crude |

A sound start: learning rate 0.05, depth 6, many trees, and early stopping on validation data.

## And neural networks?

On tables, they were behind for years. The gap has closed. In [TabArena](https://arxiv.org/html/2506.16791v4), a benchmark of tables with 500 to 250,000 rows, boosted trees remain strong contenders, well-tuned neural networks match them when several are combined, and **foundation models for tables** such as TabPFN do very well on small data with no tuning at all. The best results came from combining different kinds.

In practice: start with boosting. It trains in seconds or minutes, on an ordinary computer.

> **Changing quickly.** Foundation models for tables are developing fast, and had limits on rows and columns when that study was made. *Checked January 2027.*

**And LLMs?** Don't paste a table of 50,000 customers into a prompt and ask who will leave. It's slow, expensive and usually worse. Do use an LLM to *create columns*: turn a complaint into "topic: delivery, tone: angry", and give that to the trees.

## Explaining the result

"Which columns mattered?" has several answers:

- **Built-in importance:** quick, and favors columns with many different values.
- **Permutation importance:** shuffle a column, and see how much worse it gets. More honest.
- **SHAP:** why did *this* customer get *this* score?

If two columns say nearly the same thing, they share the credit, and each looks unimportant. And importance isn't cause: see [comparing models fairly](06-comparing-models-fairly.md).

## Key points

- Forests average independent trees. Boosting lets each tree repair the last ones.
- For tables, try gradient boosting first.
- Use early stopping, because boosting will memorize if you let it.

---

**Next:** [Preparing the columns](08-preparing-the-columns.md) · [Section overview](README.md) · [Home](../README.md)
