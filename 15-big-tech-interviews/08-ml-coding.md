# ML coding

> **In one line:** Write small ML algorithms from memory, explain each line, and test them before anybody asks.

Most companies also ask ordinary programming questions: arrays, hash maps, trees, graphs, searching. They count as much as ML. Practice those elsewhere. This lesson is about the ML part.

## An analogy: cooking an omelet

A chef who applies for a job is often asked for a simple omelet. It's not about the omelet. It shows how they hold the knife, whether they taste, and what they do when it sticks. K-means is the omelet.

**Where the analogy breaks:** the chef may cook in silence. You have to talk.

## The list

All ten are in [examples/25_ml_coding.py](../examples/25_ml_coding.py), in plain Python, each with a test. Cover them, and write your own first.

| # | Write | The detail they wait for |
| --- | --- | --- |
| 1 | **Softmax** | Subtract the largest score, or large numbers overflow |
| 2 | **Attention, with a mask** | Divide by √d. The mask comes *before* the softmax |
| 3 | **Logistic regression** | The gradient is simply (prediction − truth) × input |
| 4 | **K-means** | What if a group is empty? When do you stop? |
| 5 | **Top-p sampling** | Include the token that crosses the limit, then make the sum 1 again |
| 6 | **Beam search** | Add logarithms instead of multiplying. Finished sentences stay |
| 7 | **AUC** | Equal scores share a rank. O(n log n), and not O(n²) |
| 8 | **NDCG** | Divide by the best possible order |
| 9 | **Non-maximum suppression** | No overlap must give 0, and not a negative area |
| 10 | **LRU cache** | Reading also counts as use. O(1) |

```text
1  softmax                 works with huge scores
2  attention               the first word sees only itself
3  logistic regression     the border is between 1 and 2
4  k-means                 two groups of two
5  top-p                   keeps a and b
6  beam search             width 3 finds a likelier sentence than width 1
7  AUC                     0.75, and 0.5 for a tie
8  NDCG                    1.0 for the perfect order
9  non-maximum suppression three boxes become two
10 LRU cache               forgets b, keeps a
```

**More to practice:** k nearest neighbors, a decision tree's best split, precision and recall at k, a [tokenizer](../examples/18_bpe_tokenizer.py), a small [network with backpropagation](../examples/03_tiny_neural_network.py), dropout, layer normalization, LoRA, choosing k random items from a stream, and a rate limiter.

## The same in NumPy

Interviewers often prefer this. Know the shapes, and write them as comments:

```python
def attention(x, W_q, W_k, W_v, heads):
    n, d = x.shape                                  # words, size
    def split(m):                                   # -> (heads, n, d / heads)
        return m.reshape(n, heads, d // heads).transpose(1, 0, 2)
    q, k, v = split(x @ W_q), split(x @ W_k), split(x @ W_v)
    scores = q @ k.transpose(0, 2, 1) / np.sqrt(d // heads)   # (heads, n, n)
    scores = np.where(np.tril(np.ones((n, n), bool)), scores, -np.inf)
    weights = np.exp(scores - scores.max(-1, keepdims=True))
    weights /= weights.sum(-1, keepdims=True)
    return (weights @ v).transpose(1, 0, 2).reshape(n, d)     # put heads together
```

## Thirty-five minutes, one problem

```mermaid
graph TD
    A["Repeat the task, ask about limits: 3 min"] --> B["Small example by hand: 2 min"]
    B --> C["Say the plan and its cost: 3 min"]
    C --> D["Write, and talk: 15 min"]
    D --> E["Walk through with the small example: 5 min"]
    E --> F["Edge cases, then faster: 7 min"]
```

**Good questions first:** How large is the input? Can it be empty? Equal values? May I use NumPy?

**Always know the cost.** Attention is O(n² × d) in time. K-means is O(steps × n × k × d).

**Edge cases, nearly always the same:** empty, one element, all equal, very large numbers, division by zero.

## Find the bug

A popular form: you get training code that runs and learns nothing. The usual suspects:

| Code | What's wrong |
| --- | --- |
| `loss.backward()` and `optimizer.step()`, without `zero_grad()` | Gradients add up from all steps |
| `CrossEntropyLoss()(softmax(x), y)` | Softmax twice. This loss wants raw scores |
| No `model.eval()` when testing | Dropout is still on, so results are worse and change |
| Scaling *before* splitting the data | The test data leaks into training |
| Mask after the softmax | The weights no longer sum to 1, and the future has already influenced them |
| `x.view(heads, n, -1)` instead of reshape and transpose | Right shape, mixed-up contents. Nothing complains |
| Labels shuffled without the inputs | Learns nothing at all |
| Inputs equal to targets, without shifting by one | The language model copies, and the loss is wonderful |

**How to search:** try to overfit ten examples. If the loss doesn't go near zero, it's a bug, and not the data. Say this, because it's what experienced people do.

## When you're stuck

- Say where: "I know that I need the ranks. I'm not sure about ties."
- Solve the simple, slow way first. A working O(n²) is better than half an O(n log n).
- Take the hint, and build on it.

## Key points

- Ten small algorithms, from memory, with their cost and edge cases.
- Write the shapes next to the code.
- Test without being asked. "Overfit ten examples" is your best tool.

---

**Next:** [Depth: when they keep asking why](09-depth-when-they-keep-asking.md) · [Section overview](README.md) · [Home](../README.md)
