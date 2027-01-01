# Glossary

One line per term, with a link to the lesson that explains it.

| Term | Meaning | Lesson |
| --- | --- | --- |
| **A2A (Agent2Agent)** | An open standard that lets agents find each other and exchange tasks | [Workflows and multi-agent systems](06-agentic-ai/05-workflows-and-multi-agent.md) |
| **Activation function** | The bend applied to a neuron's output, which lets networks learn more than straight lines | [Neurons and layers](03-deep-learning/01-neurons-and-layers.md) |
| **Agent** | A system in which a model chooses actions, uses tools, and works toward a goal | [The agent loop](06-agentic-ai/01-the-agent-loop.md) |
| **AGI (artificial general intelligence)** | AI able to do most intellectual tasks a person can. There is no agreed definition | [What is AI?](01-the-big-picture/01-what-is-ai.md) |
| **Artificial intelligence (AI)** | Machines doing things that seem to need intelligence | [What is AI?](01-the-big-picture/01-what-is-ai.md) |
| **Attention** | The method by which each token gathers relevant information from others | [Transformers and attention](04-generative-ai-and-llms/02-transformers-and-attention.md) |
| **Automation bias** | Trusting a computer's suggestion too easily | [Fairness, privacy and trust](08-responsible-ai/01-fairness-privacy-and-trust.md) |
| **Backpropagation** | Working backwards from the error to find each weight's share of it | [How a network learns](03-deep-learning/02-how-networks-learn.md) |
| **Base model** | A model after pre-training, before it is taught to be an assistant | [How LLMs are trained](04-generative-ai-and-llms/03-how-llms-are-trained.md) |
| **Bias (fairness)** | Systematically worse results for some people | [Fairness, privacy and trust](08-responsible-ai/01-fairness-privacy-and-trust.md) |
| **Bias (parameter)** | A number added inside a neuron, regardless of its inputs | [Neurons and layers](03-deep-learning/01-neurons-and-layers.md) |
| **Chain of thought** | Working through the steps before answering | [Prompting](05-using-llms/01-prompting.md) |
| **Chunk** | A passage of a document, stored separately for search | [Retrieval-augmented generation (RAG)](05-using-llms/02-rag.md) |
| **Classification** | Predicting a category | [Types of learning](02-machine-learning/02-types-of-learning.md) |
| **CNN (convolutional neural network)** | A network that slides small filters across an image | [Types of network](03-deep-learning/03-types-of-network.md) |
| **Context engineering** | Choosing what information the model sees at each step | [Memory and context](06-agentic-ai/03-memory-and-context.md) |
| **Context window** | Everything a model can see at once, measured in tokens | [How LLMs write answers](04-generative-ai-and-llms/04-how-llms-write-answers.md) |
| **Cosine similarity** | A measure of how closely two embeddings point the same way | [Tokens and embeddings](04-generative-ai-and-llms/01-tokens-and-embeddings.md) |
| **Cross-validation** | Testing on a different slice of the data each time and averaging | [From data to a working model](02-machine-learning/03-from-data-to-model.md) |
| **Data leakage** | Training on information that won't be available in real use | [From data to a working model](02-machine-learning/03-from-data-to-model.md) |
| **Deep learning (DL)** | Machine learning with many-layered neural networks | [What is deep learning?](01-the-big-picture/03-what-is-deep-learning.md) |
| **Diffusion** | Creating images by removing noise step by step | [Images and multimodal models](04-generative-ai-and-llms/05-images-and-multimodal.md) |
| **Distillation** | Training a small model to imitate a large one | [Fine-tuning and shrinking models](05-using-llms/03-fine-tuning.md) |
| **DPO (direct preference optimization)** | Learning from pairs of better and worse answers, without a reward model | [How LLMs are trained](04-generative-ai-and-llms/03-how-llms-are-trained.md) |
| **Drift** | The world changing after a model was trained, so that it gets worse | [From data to a working model](02-machine-learning/03-from-data-to-model.md) |
| **Embedding** | A list of numbers that captures meaning | [Tokens and embeddings](04-generative-ai-and-llms/01-tokens-and-embeddings.md) |
| **Epoch** | One full pass through the training data | [How a model learns](02-machine-learning/01-how-a-model-learns.md) |
| **Eval** | A repeatable test of how well an AI system does a job | [Choosing and testing a model](05-using-llms/04-choosing-a-model.md) |
| **Feature** | A measurable property used as input | [What is machine learning?](01-the-big-picture/02-what-is-machine-learning.md) |
| **Few-shot prompting** | Including a few examples in the prompt | [Prompting](05-using-llms/01-prompting.md) |
| **Fine-tuning** | Training an existing model further on your examples | [Fine-tuning and shrinking models](05-using-llms/03-fine-tuning.md) |
| **Foundation model** | A large, broadly trained model that can be adapted to many tasks | [What is generative AI?](01-the-big-picture/04-what-is-generative-ai.md) |
| **Generative AI (GenAI)** | AI that creates new content | [What is generative AI?](01-the-big-picture/04-what-is-generative-ai.md) |
| **GPU** | A chip that does thousands of simple calculations at once | [Why AI runs on GPUs](03-deep-learning/04-why-gpus.md) |
| **Gradient descent** | Improving a model with small steps that reduce the loss | [How a model learns](02-machine-learning/01-how-a-model-learns.md) |
| **Guardrail** | A check that runs before or after the model | [Security and guardrails](07-production/04-security-and-guardrails.md) |
| **Hallucination** | A confident statement that is false or unsupported | [How LLMs write answers](04-generative-ai-and-llms/04-how-llms-write-answers.md) |
| **Harness** | The code around a model that runs the loop, tools and limits | [The agent loop](06-agentic-ai/01-the-agent-loop.md) |
| **Human in the loop** | A person approves actions before they happen | [Rules and oversight](08-responsible-ai/02-rules-and-oversight.md) |
| **Hyperparameter** | A setting you choose before training | [How a model learns](02-machine-learning/01-how-a-model-learns.md) |
| **Inference** | Using a trained model | [What is machine learning?](01-the-big-picture/02-what-is-machine-learning.md) |
| **KV cache** | Saved attention work, so the model doesn't reread everything for each token | [How LLMs write answers](04-generative-ai-and-llms/04-how-llms-write-answers.md) |
| **Label** | The correct answer attached to a training example | [What is machine learning?](01-the-big-picture/02-what-is-machine-learning.md) |
| **Latency** | How long one request takes | [Speed and cost](07-production/02-speed-and-cost.md) |
| **LLM (large language model)** | A foundation model trained mainly on text | [What is generative AI?](01-the-big-picture/04-what-is-generative-ai.md) |
| **LoRA** | Fine-tuning that trains a small add-on and leaves the model frozen | [Fine-tuning and shrinking models](05-using-llms/03-fine-tuning.md) |
| **Loss** | A number that says how wrong a model is | [How a model learns](02-machine-learning/01-how-a-model-learns.md) |
| **Machine learning (ML)** | Building AI that finds its own rules from data | [What is machine learning?](01-the-big-picture/02-what-is-machine-learning.md) |
| **MCP (Model Context Protocol)** | An open standard for connecting AI apps to tools and data | [Tools and MCP](06-agentic-ai/02-tools-and-mcp.md) |
| **Mixture of experts** | A model design that uses only some of its parts for each token | [Transformers and attention](04-generative-ai-and-llms/02-transformers-and-attention.md) |
| **Model** | What training produces: the learned rules | [What is machine learning?](01-the-big-picture/02-what-is-machine-learning.md) |
| **Multimodal** | Able to handle more than one kind of information, such as text and images | [Images and multimodal models](04-generative-ai-and-llms/05-images-and-multimodal.md) |
| **Neural network** | Layers of simple connected units that learn from data | [Neurons and layers](03-deep-learning/01-neurons-and-layers.md) |
| **Overfitting** | Memorizing the training data instead of learning the pattern | [Is the model any good?](02-machine-learning/04-evaluating-models.md) |
| **Parameter** | A number the model learns | [How a model learns](02-machine-learning/01-how-a-model-learns.md) |
| **Pre-training** | The first, largest stage of training, on broad data | [How LLMs are trained](04-generative-ai-and-llms/03-how-llms-are-trained.md) |
| **Precision** | Of the items flagged, the share that were right | [Is the model any good?](02-machine-learning/04-evaluating-models.md) |
| **Prompt** | The input you give a model | [Prompting](05-using-llms/01-prompting.md) |
| **Prompt injection** | Text that tricks a model into following an attacker's instructions | [Security and guardrails](07-production/04-security-and-guardrails.md) |
| **Quantization** | Storing numbers with fewer bits to save memory | [Fine-tuning and shrinking models](05-using-llms/03-fine-tuning.md) |
| **RAG (retrieval-augmented generation)** | Finding relevant passages first, then answering from them | [Retrieval-augmented generation (RAG)](05-using-llms/02-rag.md) |
| **ReAct** | An agent pattern that alternates reasoning and acting | [The agent loop](06-agentic-ai/01-the-agent-loop.md) |
| **Reasoning model** | An LLM trained to work through a problem before answering | [How LLMs are trained](04-generative-ai-and-llms/03-how-llms-are-trained.md) |
| **Recall** | Of the items that matter, the share that were found | [Is the model any good?](02-machine-learning/04-evaluating-models.md) |
| **Regression** | Predicting a number | [Types of learning](02-machine-learning/02-types-of-learning.md) |
| **Reinforcement learning** | Learning from rewards and penalties | [Types of learning](02-machine-learning/02-types-of-learning.md) |
| **RLHF** | Reinforcement learning from human feedback: training on people's preferences | [How LLMs are trained](04-generative-ai-and-llms/03-how-llms-are-trained.md) |
| **RNN (recurrent neural network)** | A network that reads a sequence one step at a time | [Types of network](03-deep-learning/03-types-of-network.md) |
| **Self-supervised learning** | Learning by predicting hidden parts of the data | [Types of learning](02-machine-learning/02-types-of-learning.md) |
| **Skill** | A folder of instructions an agent loads when a task needs it | [Tools and MCP](06-agentic-ai/02-tools-and-mcp.md) |
| **Softmax** | Turns scores into probabilities that add up to 1 | [Neurons and layers](03-deep-learning/01-neurons-and-layers.md) |
| **Supervised learning** | Learning from examples with correct answers | [Types of learning](02-machine-learning/02-types-of-learning.md) |
| **Sycophancy** | A model's tendency to agree with or flatter the user | [How LLMs are trained](04-generative-ai-and-llms/03-how-llms-are-trained.md) |
| **System prompt** | Standing instructions for a whole conversation | [Prompting](05-using-llms/01-prompting.md) |
| **Temperature** | How adventurous a model is when choosing the next token | [How LLMs write answers](04-generative-ai-and-llms/04-how-llms-write-answers.md) |
| **Throughput** | How much work is done per second in total | [Speed and cost](07-production/02-speed-and-cost.md) |
| **Token** | A chunk of text: a word, part of a word, or punctuation | [Tokens and embeddings](04-generative-ai-and-llms/01-tokens-and-embeddings.md) |
| **Tool** | A function a model can ask your code to run | [Tools and MCP](06-agentic-ai/02-tools-and-mcp.md) |
| **Trace** | A record of every step in one task | [Monitoring and tracing](07-production/03-monitoring-and-tracing.md) |
| **Training cutoff** | The date after which a model has seen no data | [How LLMs are trained](04-generative-ai-and-llms/03-how-llms-are-trained.md) |
| **Transfer learning** | Reusing a trained model for a new job | [How a network learns](03-deep-learning/02-how-networks-learn.md) |
| **Transformer** | The network design behind modern LLMs, built on attention | [Transformers and attention](04-generative-ai-and-llms/02-transformers-and-attention.md) |
| **Unsupervised learning** | Finding structure in data with no answers given | [Types of learning](02-machine-learning/02-types-of-learning.md) |
| **Vanishing gradient** | The learning signal fading away in the early layers of a deep network | [How a network learns](03-deep-learning/02-how-networks-learn.md) |
| **Vector database** | A store that quickly finds embeddings close to a given one | [Retrieval-augmented generation (RAG)](05-using-llms/02-rag.md) |
| **Weight** | A parameter that says how much an input matters | [Neurons and layers](03-deep-learning/01-neurons-and-layers.md) |
| **Workflow** | A series of AI steps fixed in advance by a developer | [Workflows and multi-agent systems](06-agentic-ai/05-workflows-and-multi-agent.md) |
