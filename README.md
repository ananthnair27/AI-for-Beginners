# AI for Beginners

Learn AI from the ground up, in plain words. Start with "what is AI?" and finish by understanding how AI agents are built, tested and kept safe. Each section builds on the one before it.

**For anyone who is curious.** You don't need math, code or any background to begin. There are small Python examples along the way, and you can skip them without losing the thread.

## The path

```mermaid
graph TD
    A["1. The big picture"] --> B["2. Machine learning"]
    B --> C["3. Deep learning"]
    C --> D["4. Generative AI and LLMs"]
    D --> E["5. Using LLMs"]
    E --> F["6. Agentic AI"]
    F --> G["7. Running AI for real"]
    A --> H["8. Responsible AI: read any time"]
```

### [1. The big picture](01-the-big-picture/README.md)
What the words mean and how they fit together.
- [What is AI?](01-the-big-picture/01-what-is-ai.md)
- [What is machine learning?](01-the-big-picture/02-what-is-machine-learning.md)
- [What is deep learning?](01-the-big-picture/03-what-is-deep-learning.md)
- [What is generative AI?](01-the-big-picture/04-what-is-generative-ai.md)
- [What is agentic AI?](01-the-big-picture/05-what-is-agentic-ai.md)
- [How it all fits together](01-the-big-picture/06-how-it-fits-together.md)

### [2. Machine learning](02-machine-learning/README.md)
How machines learn from examples.
- [How a model learns](02-machine-learning/01-how-a-model-learns.md): loss and gradient descent
- [Types of learning](02-machine-learning/02-types-of-learning.md): supervised, unsupervised, reinforcement, self-supervised
- [From data to a working model](02-machine-learning/03-from-data-to-model.md): the lifecycle, leakage, drift
- [Is the model any good?](02-machine-learning/04-evaluating-models.md): overfitting, precision, recall

### [3. Deep learning](03-deep-learning/README.md)
What is inside a neural network.
- [Neurons and layers](03-deep-learning/01-neurons-and-layers.md): weights and activation functions
- [How a network learns](03-deep-learning/02-how-networks-learn.md): backpropagation, vanishing gradients
- [Types of network](03-deep-learning/03-types-of-network.md): CNNs, RNNs, transformers
- [Why AI runs on GPUs](03-deep-learning/04-why-gpus.md): hardware and memory

### [4. Generative AI and LLMs](04-generative-ai-and-llms/README.md)
How a language model works, step by step.
- [Tokens and embeddings](04-generative-ai-and-llms/01-tokens-and-embeddings.md): text as numbers
- [Transformers and attention](04-generative-ai-and-llms/02-transformers-and-attention.md): how words share meaning
- [How LLMs are trained](04-generative-ai-and-llms/03-how-llms-are-trained.md): pre-training, RLHF, reasoning models
- [How LLMs write answers](04-generative-ai-and-llms/04-how-llms-write-answers.md): temperature, context, hallucination
- [Images and multimodal models](04-generative-ai-and-llms/05-images-and-multimodal.md): diffusion and beyond

### [5. Using LLMs](05-using-llms/README.md)
Getting reliable work out of a model.
- [Prompting](05-using-llms/01-prompting.md)
- [RAG](05-using-llms/02-rag.md): answering from your documents
- [Fine-tuning and shrinking models](05-using-llms/03-fine-tuning.md): LoRA, quantization, distillation
- [Choosing and testing a model](05-using-llms/04-choosing-a-model.md)

### [6. Agentic AI](06-agentic-ai/README.md)
From answering to doing.
- [The agent loop](06-agentic-ai/01-the-agent-loop.md): think, act, observe
- [Tools and MCP](06-agentic-ai/02-tools-and-mcp.md)
- [Memory and context](06-agentic-ai/03-memory-and-context.md)
- [Planning and reasoning](06-agentic-ai/04-planning-and-reasoning.md)
- [Workflows and multi-agent systems](06-agentic-ai/05-workflows-and-multi-agent.md)
- [Frameworks and a first project](06-agentic-ai/06-building-your-first-agent.md)

### [7. Running AI for real](07-production/README.md)
From demo to something people can depend on.
- [Testing agents](07-production/01-testing-agents.md)
- [Speed and cost](07-production/02-speed-and-cost.md)
- [Monitoring and tracing](07-production/03-monitoring-and-tracing.md)
- [Security and guardrails](07-production/04-security-and-guardrails.md)

### [8. Responsible AI](08-responsible-ai/README.md)
Fairness, privacy, rules and human control.
- [Fairness, privacy and trust](08-responsible-ai/01-fairness-privacy-and-trust.md)
- [Rules and oversight](08-responsible-ai/02-rules-and-oversight.md)

## Where to start

| You are... | Start with |
| --- | --- |
| New to all of this | Section 1, then go in order |
| A regular user of AI tools who wants better results | Section 1, then section 5 |
| A developer who wants to build agents | Section 1 quickly, then sections 4, 5, 6 and 7 |
| Deciding whether your organization should use AI | Sections 1 and 8, plus [choosing a model](05-using-llms/04-choosing-a-model.md) |

## How each lesson works

Most lessons have the same parts: the idea in one line, an everyday analogy, **where that analogy breaks**, how it really works, and the key points. Analogies are good for getting started and misleading if pushed too far, so the limits are spelled out.

Each section's own page has questions to check yourself with.

## Run the examples

They need Python 3.9 or later and nothing else: no packages, no API keys.

```bash
git clone https://github.com/ananthnair27/AI-for-Beginners.git
cd AI-for-Beginners
python examples/01_rules_vs_learning.py
```

| Example | Shows | Lesson |
| --- | --- | --- |
| [01_rules_vs_learning.py](examples/01_rules_vs_learning.py) | A hand-written spam rule against a learned one | [Machine learning](01-the-big-picture/02-what-is-machine-learning.md) |
| [02_gradient_descent.py](examples/02_gradient_descent.py) | Learning a line from five points | [How a model learns](02-machine-learning/01-how-a-model-learns.md) |
| [03_tiny_neural_network.py](examples/03_tiny_neural_network.py) | A neural network from scratch | [Neurons and layers](03-deep-learning/01-neurons-and-layers.md) |
| [04_next_word_model.py](examples/04_next_word_model.py) | A miniature language model with temperature | [How LLMs write answers](04-generative-ai-and-llms/04-how-llms-write-answers.md) |
| [05_self_attention.py](examples/05_self_attention.py) | How "bank" learns it's about a river | [Attention](04-generative-ai-and-llms/02-transformers-and-attention.md) |
| [06_mini_rag.py](examples/06_mini_rag.py) | Finding the right document for a question | [RAG](05-using-llms/02-rag.md) |
| [07_agent_loop.py](examples/07_agent_loop.py) | An agent with tools, limits and approval | [The agent loop](06-agentic-ai/01-the-agent-loop.md) |

## Reference

- [Glossary](GLOSSARY.md): every term in one place
- [Resources](RESOURCES.md): papers, courses and tools worth your time
- [What's new](WHATS-NEW.md): what has been added, and when
- [Contributing](CONTRIBUTING.md): how to add or correct something

## Keeping it current

AI moves fast, but the foundations don't. Ideas in sections 1 to 4 should stay true for years. Anything likely to change is marked **Changing quickly** with the date it was last checked.

Found a mistake, or something unclear? Please open an issue.

## Credits

The structure was inspired by [Paulina Grunwald's NCP-AAI study notes](https://github.com/paulina-grunwald/nvidia-agentic-ai-NCP-AAI). The choice of LLM topics was informed by Ashish Prajapati's *Analogies Cloud* course slides for the NVIDIA NCA-GENL exam. The explanations, analogies, diagrams and code here were written for this repository. It isn't affiliated with NVIDIA.
