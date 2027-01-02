# How it all fits together

> **In one line:** Deep learning sits inside machine learning, which sits inside AI. Generative AI is mostly built with deep learning, and agentic AI puts generative models to work.

## The nested picture

```mermaid
graph TD
    subgraph AI["Artificial intelligence: machines doing intelligent things"]
        R["Rules and search<br/>chess engines, expert systems"]
        subgraph ML["Machine learning: learns from data"]
            C["Classic methods<br/>decision trees, regression"]
            subgraph DL["Deep learning: many-layered neural networks"]
                V["Recognition<br/>faces, speech, X-rays"]
                subgraph GEN["Generative AI: creates content"]
                    L["Large language models"]
                    I["Image and audio models"]
                end
            end
        end
    end
```

Everything inside a box is also an example of the boxes around it. An LLM is generative AI, deep learning, machine learning, and AI, all at once.

**Where is agentic AI?** It isn't another ring inside. It is a way of *using* models. An agent takes an LLM and adds tools, memory and a loop. Agents also existed long before LLMs, such as game-playing programs and robots. What changed is that LLMs made general-purpose agents practical.

```mermaid
graph LR
    L["Large language model"] --> A["AI agent"]
    T["Tools"] --> A
    M["Memory"] --> A
    O["Loop and limits"] --> A
```

## Side by side

| | AI | ML | DL | GenAI | Agentic AI |
| --- | --- | --- | --- | --- | --- |
| **Core idea** | Act intelligently | Learn from data | Learn features in layers | Create content | Pursue a goal |
| **Typical input** | Anything | Tables, measurements | Images, sound, text | A prompt | A goal |
| **Typical output** | A decision | A prediction | A label or score | New text, images, code | Completed actions |
| **Inbox example** | Block listed words | Learn what spam is | Understand the message | Draft a reply | Clear the inbox |
| **Main worry** | Brittle rules | Biased or thin data | Hard to explain | Made-up facts | Wrong actions |

Each step to the right can do more, and is also harder to predict, test and control.

## Which one do I need?

```mermaid
graph TD
    Q1{"Can you write the rules down?"} -->|Yes| A1["Ordinary code"]
    Q1 -->|No| Q2{"Do you need new content, or to work with free-form language?"}
    Q2 -->|No| Q3{"Is your data mostly tables?"}
    Q3 -->|Yes| A2["Classic machine learning"]
    Q3 -->|"No: images or audio"| A3["Deep learning"]
    Q2 -->|Yes| Q4{"Must it take several steps you can't plan ahead?"}
    Q4 -->|No| A4["Generative AI, in one call or a fixed workflow"]
    Q4 -->|Yes| A5["An agent"]
```

Real systems mix these. A support assistant might use ordinary code to check who you are, classic ML to spot fraud, an LLM to understand the question, and an agent loop to process the refund.

## Key points

- AI contains ML, which contains DL. Most modern GenAI sits inside DL.
- Agentic AI is a way of using models, not a smaller ring.
- Pick the simplest layer that solves your problem.

These are *kinds* of AI. For the *parts* of a product, from electricity to the app, see [The AI stack](10-the-ai-stack.md).

You now have the map. The next lesson helps you decide when to use AI at all, and [section 2](../02-machine-learning/README.md) starts filling in the details.

---

**Next:** [Is AI the right tool?](07-is-ai-the-right-tool.md) · [Section overview](README.md) · [Home](../README.md)
