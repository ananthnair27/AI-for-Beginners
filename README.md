# AI for Beginners

Learn AI from the ground up, in plain words. Start with "what is AI?" and finish by understanding how AI agents are built, tested, defended and kept running, and how to explain all of it in an interview. Each section builds on the one before it.

**For anyone who is curious.** You don't need math, code or any background to begin. There are small Python examples along the way, and you can skip them without losing the thread.

## The path

```mermaid
graph TD
    A["1. The big picture"] --> B["2. Machine learning"]
    B --> C["3. Data engineering"]
    C --> D["4. Deep learning"]
    D --> E["5. Generative AI and LLMs"]
    E --> F["6. Using LLMs"]
    F --> G["7. RAG in depth"]
    G --> H["8. Agentic AI"]
    H --> I["9. Evaluating AI systems"]
    I --> J["10. Running AI for real"]
    J --> K["11. Guardrails and security"]
    K --> L["12. SRE for AI"]
    L --> N["14. MLOps and the AI platform"]
    N --> O["15. Interviews at big tech level"]
    A --> M["13. Responsible AI: read any time"]
```

Every section also has its **[gotchas](GOTCHAS.md)**: mistakes that are easy to make and hard to see, with the sign and the way out. Sections 1 to 14 also have:

- **[Two viewpoints](TWO-VIEWPOINTS.md):** how a software developer builds these ideas, and how a platform engineer runs them
- **[Interview questions](INTERVIEW-PREP.md)** with model answers

Want to know what's happening this month? See [AI right now](AI-RIGHT-NOW.md).

### [1. The big picture](01-the-big-picture/README.md)
What the words mean and how they fit together.
- [What is AI?](01-the-big-picture/01-what-is-ai.md)
- [What is machine learning?](01-the-big-picture/02-what-is-machine-learning.md)
- [What is deep learning?](01-the-big-picture/03-what-is-deep-learning.md)
- [What is generative AI?](01-the-big-picture/04-what-is-generative-ai.md)
- [What is agentic AI?](01-the-big-picture/05-what-is-agentic-ai.md)
- [How it all fits together](01-the-big-picture/06-how-it-fits-together.md)
- [Is AI the right tool?](01-the-big-picture/07-is-ai-the-right-tool.md): seven questions, and a calculation
- [A short history of AI](01-the-big-picture/08-a-short-history.md): five waves, and what each left behind
- [From software to a team of agents](01-the-big-picture/09-from-software-to-agent-teams.md): one picture, and AI agents against agentic AI
- [The AI stack, layer by layer](01-the-big-picture/10-the-ai-stack.md): nine layers, like the OSI model for networks, and how to find a fault with them
- [How to identify an AI use case](01-the-big-picture/11-how-to-find-an-ai-use-case.md): where to look, stop signs, points, and a one-page form

### [2. Machine learning](02-machine-learning/README.md)
How machines learn from examples, and how to measure them.
- [How a model learns](02-machine-learning/01-how-a-model-learns.md): loss and gradient descent
- [Types of learning](02-machine-learning/02-types-of-learning.md): supervised, unsupervised, reinforcement, self-supervised
- [From data to a working model](02-machine-learning/03-from-data-to-model.md): the lifecycle, leakage, drift
- [Is the model any good?](02-machine-learning/04-evaluating-models.md): overfitting, precision, recall
- [Metrics in depth](02-machine-learning/05-metrics-in-depth.md): AUC, calibration, regression, forecasting, ranking
- [Comparing models fairly](02-machine-learning/06-comparing-models-fairly.md): fair tests, slicing, releasing in steps
- [Trees, forests and boosting](02-machine-learning/07-trees-and-boosting.md): the workhorses for data in tables
- [Preparing the columns](02-machine-learning/08-preparing-the-columns.md): feature engineering, rare events, and the peeking trap
- [A project, start to finish](02-machine-learning/09-a-project-start-to-finish.md): from a wish to the third month
- [Recommender systems](02-machine-learning/10-recommender-systems.md): finding, ranking, and the loop they create
- [Forecasting: time series](02-machine-learning/11-time-series-forecasting.md): simple rules first, and testing without peeking
- [Cause and effect](02-machine-learning/12-cause-and-effect.md): experiments, and what to do without one
- [Reinforcement learning](02-machine-learning/13-reinforcement-learning.md): trying, rewards, and a robot by the cliff

### [3. Data engineering](03-data-engineering/README.md)
Where good data comes from, and why AI depends on it.
- [Why data matters](03-data-engineering/01-why-data-matters.md): garbage in, garbage out
- [Databases, warehouses, lakes and lakehouses](03-data-engineering/02-warehouses-lakes-and-lakehouses.md): where data lives
- [ETL and ELT](03-data-engineering/03-etl-and-elt.md): how pipelines work
- [Batch and streaming](03-data-engineering/04-batch-and-streaming.md): on a schedule, or as it happens
- [Organizing data for questions](03-data-engineering/05-data-modeling.md): facts, dimensions and history
- [Quality, lineage and governance](03-data-engineering/06-quality-lineage-and-governance.md): including residency and sovereignty
- [The tools](03-data-engineering/07-the-data-toolbox.md): what each one is for
- [Snowflake and Databricks](03-data-engineering/08-snowflake-and-databricks.md): why they matter more now
- [Data for AI](03-data-engineering/09-data-for-ai.md): features, labels, documents
- [Pipelines for RAG and agents](03-data-engineering/10-pipelines-for-rag-and-agents.md): keeping an index correct and fresh
- [Preparing training data](03-data-engineering/11-preparing-training-data.md): cleaning, splitting, labeling
- [Watching data for AI](03-data-engineering/12-watching-data-for-ai.md): checks, drift and alarms
- [Data terms in one place](03-data-engineering/13-data-terms.md): a reference
- [The semantic layer](03-data-engineering/14-semantic-layer.md): one definition for each number, for people and agents

### [4. Deep learning](04-deep-learning/README.md)
What is inside a neural network.
- [Neurons and layers](04-deep-learning/01-neurons-and-layers.md): weights and activation functions
- [How a network learns](04-deep-learning/02-how-networks-learn.md): backpropagation, vanishing gradients
- [Types of network](04-deep-learning/03-types-of-network.md): CNNs, RNNs, transformers
- [CPU, GPU and TPU: the chips behind AI](04-deep-learning/04-why-gpus.md): which does what, and memory
- [Training in practice](04-deep-learning/05-training-in-practice.md): reading the curves, and which knob to turn
- [Training on many GPUs](04-deep-learning/06-training-on-many-gpus.md): splitting the work, and surviving failures

### [5. Generative AI and LLMs](05-generative-ai-and-llms/README.md)
How a language model works, step by step.
- [Tokens and embeddings](05-generative-ai-and-llms/01-tokens-and-embeddings.md): text as numbers
- [Transformers and attention](05-generative-ai-and-llms/02-transformers-and-attention.md): how words share meaning
- [How LLMs are trained](05-generative-ai-and-llms/03-how-llms-are-trained.md): pre-training, RLHF, reasoning models
- [How LLMs write answers](05-generative-ai-and-llms/04-how-llms-write-answers.md): temperature, context, hallucination
- [Images and multimodal models](05-generative-ai-and-llms/05-images-and-multimodal.md): diffusion and beyond
- [The paper: "Attention Is All You Need"](05-generative-ai-and-llms/06-attention-is-all-you-need.md): each concept, with an analogy
- [Semantic similarity](05-generative-ai-and-llms/07-semantic-similarity.md): real examples, and where it goes wrong
- [The numbers behind an LLM](05-generative-ai-and-llms/08-the-numbers-behind-an-llm.md): size, memory and speed by multiplication
- [How modern LLMs differ](05-generative-ai-and-llms/09-how-modern-llms-differ.md): what has changed since 2017
- [Reinforcement learning for LLMs](05-generative-ai-and-llms/10-reinforcement-learning-for-llms.md): graders, GRPO, and how models cheat
- [Speech: how machines listen and talk](05-generative-ai-and-llms/11-speech.md): recognition, voices, and word error rate

### [6. Using LLMs](06-using-llms/README.md)
Getting reliable work out of a model.
- [Prompting](06-using-llms/01-prompting.md): the basics
- [Types of prompt engineering](06-using-llms/02-types-of-prompt-engineering.md): which technique for which problem
- [Retrieval-augmented generation (RAG)](06-using-llms/03-rag.md): answering from your documents
- [Fine-tuning and shrinking models](06-using-llms/04-fine-tuning.md): when it fits and when it doesn't, LoRA, quantization
- [How to fine-tune, step by step](06-using-llms/05-how-to-fine-tune.md): data, which models, training, testing
- [Hugging Face](06-using-llms/06-hugging-face.md): where it fits in
- [Choosing and testing a model](06-using-llms/07-choosing-a-model.md)
- [AI cloud platforms](06-using-llms/08-cloud-ai-platforms.md): Microsoft Foundry, Amazon Bedrock and Google's equivalent
- [Structured output: answers a program can use](06-using-llms/09-structured-output.md): shape and truth
- [Building an LLM application](06-using-llms/10-building-an-llm-application.md): everything around the call
- [A prompt, improved step by step](06-using-llms/11-a-prompt-step-by-step.md): six versions, one repair at a time
- [Can you change the weights, and should you?](06-using-llms/12-can-you-change-the-weights.md): twelve cases, and what is possible with open and closed models
- [Where should the model run?](06-using-llms/13-where-should-the-model-run.md): on-premises, edge, hybrid or vendor hosted, and which models fit
- [How vendors protect your data](06-using-llms/14-how-vendors-protect-your-data.md): storage, training, and how customers are kept apart
- [Thinking effort and batch jobs](06-using-llms/15-thinking-effort-and-batch-jobs.md): two settings that change the bill
- [LLM deployment models](06-using-llms/16-llm-deployment-models.md): pay per token, batch, reserved or your own endpoint, and which region

### [7. RAG in depth](07-rag/README.md)
Answering from your own documents, and measuring how well.
- [Preparing documents](07-rag/01-preparing-documents.md): parsing, chunking, embedding, indexing
- [Finding the right passages](07-rag/02-finding-the-right-passages.md): hybrid search and reranking
- [Advanced patterns](07-rag/03-advanced-patterns.md): agentic RAG, graphs, long context
- [RAG metrics](07-rag/04-rag-metrics.md): recall, faithfulness and the rest, with worked examples
- [Ragas, hands on](07-rag/05-ragas-hands-on.md): scoring a RAG system with a popular library
- [Running and fixing RAG](07-rag/06-running-and-fixing-rag.md): what to do when answers are wrong
- [Knowledge graphs](07-rag/07-knowledge-graphs.md): facts as connections, when they help, and when they are overkill
- [Building a knowledge graph](07-rag/08-building-a-knowledge-graph.md): seven steps, and the usual tools
- [Agentic RAG in depth](07-rag/09-agentic-rag-in-depth.md): five decisions, how to build it, and when it is worth it
- [RAG with PostgreSQL and pgvector](07-rag/10-rag-with-pgvector.md): tables, indexes, filters and hybrid search in PostgreSQL
- [Keeping the index fresh](07-rag/11-keeping-the-index-fresh.md): what to embed again, how often, and how to change the model
- [Semantic search](07-rag/12-semantic-search.md): how it works, and why questions and passages need the same embedding model
- [Gotchas in embeddings and RAG](07-rag/13-embedding-and-rag-gotchas.md): mistakes that raise no error, with measurements and tests
- [How embeddings capture meaning and context](07-rag/14-how-embeddings-capture-meaning.md): how the same word gets another vector in another sentence
- [Chunking in depth](07-rag/15-chunking-in-depth.md): eight ways to split, measurements, and what suits which document
- [Ranking in depth: keyword, semantic, hybrid, reranking](07-rag/16-ranking-in-depth.md): BM25, fusion and rerankers, with numbers
- [Understanding the question](07-rag/17-understanding-the-question.md): follow-ups, filters, routing, and when rewriting hurts
- [From passages to an answer](07-rag/18-from-passages-to-an-answer.md): choosing, arranging, instructing and checking
- [A RAG system from start to finish](07-rag/19-rag-from-start-to-finish.md): one question through every step, with code that runs

### [8. Agentic AI](08-agentic-ai/README.md)
From answering to doing.
- [The agent loop](08-agentic-ai/01-the-agent-loop.md): think, act, observe
- [Tools and MCP](08-agentic-ai/02-tools-and-mcp.md)
- [Memory and context](08-agentic-ai/03-memory-and-context.md)
- [Planning and reasoning](08-agentic-ai/04-planning-and-reasoning.md)
- [Workflows and multi-agent systems](08-agentic-ai/05-workflows-and-multi-agent.md)
- [What people mean by "harness"](08-agentic-ai/06-the-harness.md): everything around the model
- [Agent frameworks](08-agentic-ai/07-agent-frameworks.md): the main options, and how to choose
- [LangChain, LangGraph, LangSmith and Langfuse](08-agentic-ai/08-langchain-langgraph-langfuse.md): who does what
- [Server-side and client-side agents](08-agentic-ai/09-server-side-and-client-side-agents.md): where things run
- [Human in, on and out of the loop](08-agentic-ai/10-human-in-the-loop.md): how much freedom to give
- [Build your first agent](08-agentic-ai/11-building-your-first-agent.md)
- [Agent concepts in one place](08-agentic-ai/12-agent-concepts.md): a reference
- [Types of agent](08-agentic-ai/13-types-of-agent.md): five classic types, and those you meet today
- [MCP in depth](08-agentic-ai/14-mcp-in-depth.md): one message, what changed, and safe servers
- [A2A in depth](08-agentic-ai/15-a2a-in-depth.md): cards, tasks, and trust between companies
- [A2UI and AG-UI: agents that show screens](08-agentic-ai/16-a2ui-and-ag-ui.md): forms and live updates instead of only chat
- [Load balancing and scaling agents](08-agentic-ai/17-load-balancing-and-scaling-agents.md): where each step should run, and surviving crashes
- [Agent identity, registries and payments](08-agentic-ai/18-agent-identity-registries-and-payments.md): who is acting, for whom, and what it may spend
- [Agent workflows as graphs](08-agentic-ai/19-agent-workflows-as-graphs.md): when a graph helps, and when it is overkill
- [Deep agents](08-agentic-ai/20-deep-agents.md): a plan, files and helpers for long tasks, and one to build
- [Voice agents](08-agentic-ai/21-voice-agents.md): fast answers, interruptions, and writing for the ear
- [Building agent memory](08-agentic-ai/22-building-agent-memory.md): four kinds, each with code, and summaries that keep what matters
- [Long chats and their cost](08-agentic-ai/23-long-chats-and-their-cost.md): why the bill explodes, seven ways out, and what those cost
- [Skills: know-how on demand](08-agentic-ai/24-skills.md): what they are, when to use one, and how to write it
- [Coding agents: instructions, hooks and plans](08-agentic-ai/25-coding-agents.md): project instructions, plan mode, hooks, large codebases, and CI/CD
- [Tool calling in depth](08-agentic-ai/26-tool-calling-in-depth.md): may, must or must not, several at once, and errors that help
- [Agents by role: router, planner, executor and the rest](08-agentic-ai/27-agents-by-role.md): six jobs in a team, how to build each, and which you need
- [Agent cards in depth](08-agentic-ai/28-agent-cards.md): every field, logins, signatures, and a router that chooses by card
- [Workflow, agent or agentic AI?](08-agentic-ai/29-workflow-agent-or-agentic-ai.md): five questions, ten cases, and what each design costs

### [9. Evaluating AI systems](09-evaluation/README.md)
Knowing whether it works, instead of hoping.
- [Building an evaluation](09-evaluation/01-building-an-evaluation.md): test sets, graders, confidence
- [LLM metrics](09-evaluation/02-llm-metrics.md): which one for which task
- [LLM as a judge](09-evaluation/03-llm-as-a-judge.md): clear questions, known biases
- [Testing agents](09-evaluation/04-testing-agents.md): results, paths, reliability, a scorecard
- [Benchmarks and tools](09-evaluation/05-benchmarks-and-tools.md): reading leaderboards, choosing software
- [Test sets that find problems](09-evaluation/06-test-sets-that-find-problems.md): the grid, tags, and made-up cases
- [Is the difference real?](09-evaluation/07-is-the-difference-real.md): comparing in pairs, and checking the judge
- [Conversations and live traffic](09-evaluation/08-conversations-and-live-traffic.md): simulated users, sampling, A/B tests
- [A full evaluation, start to finish](09-evaluation/09-a-full-evaluation.md): one example through every step

### [10. Running AI for real](10-production/README.md)
From demo to something people can depend on.
- [Speed and cost](10-production/01-speed-and-cost.md)
- [Cost control and budgets](10-production/02-cost-control-and-budgets.md): limits that really stop an agent
- [Monitoring and tracing](10-production/03-monitoring-and-tracing.md)
- [Containers and Kubernetes](10-production/04-containers-and-kubernetes.md): what they are, and whether you need them

### [11. Guardrails and security](11-guardrails-and-security/README.md)
How AI systems are attacked, and how to keep them safe and on task.
- [Why AI needs guardrails](11-guardrails-and-security/01-why-ai-needs-guardrails.md): prompt injection and the root problem
- [Attack vectors](11-guardrails-and-security/02-attack-vectors.md): every way in, with real cases
- [Layers of guardrails](11-guardrails-and-security/03-layers-of-guardrails.md): what goes where
- [Input and output checks](11-guardrails-and-security/04-input-and-output-checks.md)
- [Staying on topic](11-guardrails-and-security/05-staying-on-topic.md): refusing unrelated questions, answering from the sources
- [Guardrails for agents](11-guardrails-and-security/06-guardrails-for-agents.md): tools, permissions, memory and MCP
- [Red teaming](11-guardrails-and-security/07-red-teaming.md): attacking your own system
- [Tools and measuring](11-guardrails-and-security/08-tools-and-measuring.md)
- [What guardrails cost](11-guardrails-and-security/09-what-guardrails-cost.md): every check is a model call, and how to pay less

### [12. SRE for AI](12-sre-for-ai/README.md)
Keeping AI dependable, when "up" doesn't mean "right".
- [What SRE means for AI](12-sre-for-ai/01-what-sre-means-for-ai.md)
- [SLOs and error budgets](12-sre-for-ai/02-slos-and-error-budgets.md): including quality
- [Surviving failures](12-sre-for-ai/03-surviving-failures.md): timeouts, fallbacks, losing a provider
- [Changing things safely](12-sre-for-ai/04-changing-things-safely.md): prompts, models and indexes
- [Capacity and GPUs](12-sre-for-ai/05-capacity-and-gpus.md)
- [Incidents](12-sre-for-ai/06-incidents.md): including a runbook
- [Production readiness checklist](12-sre-for-ai/07-production-readiness.md)
- [High availability and disaster recovery](12-sre-for-ai/08-high-availability-and-disaster-recovery.md): RPO, RTO, regions, and which data can be made again
- [Agents that survive failures](12-sre-for-ai/09-agents-that-survive-failures.md): saved state, no double actions, and moving to another region

### [13. Responsible AI](13-responsible-ai/README.md)
Fairness, privacy, rules and human control.
- [Fairness, privacy and trust](13-responsible-ai/01-fairness-privacy-and-trust.md)
- [Rules and oversight](13-responsible-ai/02-rules-and-oversight.md)
- [Privacy methods: learning without looking](13-responsible-ai/03-privacy-methods.md): noise, federated learning, and the rest of the toolbox
- [AI governance, day to day](13-responsible-ai/04-ai-governance.md): inventory, risk levels, roles, and proof
- [Governance frameworks: NIST, ISO and the law](13-responsible-ai/05-governance-frameworks.md): used in practice, and one set of records for all
- [Governing agents](13-responsible-ai/06-governing-agents.md): freedom in steps, limits in code, and an owner

### [14. MLOps and the AI platform](14-mlops-and-the-ai-platform/README.md)
The machinery behind AI: training, serving, gateways and observability.
- [What is MLOps?](14-mlops-and-the-ai-platform/01-what-is-mlops.md): the loop, three levels, LLMOps
- [The architecture of training](14-mlops-and-the-ai-platform/02-training-architecture.md): data, GPUs, schedulers, checkpoints
- [The architecture of inference](14-mlops-and-the-ai-platform/03-inference-architecture.md): batch and online, ranking in stages, LLM serving
- [MLflow: the lab notebook](14-mlops-and-the-ai-platform/04-mlflow.md): experiments, registry, aliases
- [Kubeflow: the workshop](14-mlops-and-the-ai-platform/05-kubeflow.md): its tools, pipelines, and when not to use it
- [One model through everything](14-mlops-and-the-ai-platform/06-one-model-through-everything.md): MLflow, Kubeflow, KServe and monitoring in one story
- [Observability: knowing what's going on](14-mlops-and-the-ai-platform/07-observability-foundations.md): signals, OpenTelemetry, the collector
- [Prometheus and Grafana](14-mlops-and-the-ai-platform/08-prometheus-and-grafana.md): PromQL, dashboards, alerts
- [Jaeger and Langfuse: two ways to see a request](14-mlops-and-the-ai-platform/09-jaeger-and-langfuse.md): with a real trace
- [The LLM gateway](14-mlops-and-the-ai-platform/10-llm-gateway.md): with a small one to run, and LiteLLM
- [Responsible AI in the gateway, and NVIDIA NeMo](14-mlops-and-the-ai-platform/11-responsible-ai-and-nemo.md): promises turned into checks
- [Observability best practices](14-mlops-and-the-ai-platform/12-observability-best-practices.md): twenty rules, and a stack to run

### [15. Interviews at big tech level](15-big-tech-interviews/README.md)
Preparing for companies such as Meta and Google.
- [How these interviews work](15-big-tech-interviews/01-how-these-interviews-work.md): rounds, levels, and why good people fail
- [A method for ML system design](15-big-tech-interviews/02-a-method-for-ml-system-design.md): step by step, with a clock
- [Estimating out loud](15-big-tech-interviews/03-estimating-out-loud.md): seven exercises
- [Design: a ranked feed](15-big-tech-interviews/04-design-a-ranked-feed.md): the best-known question, in full
- [Design: a chat assistant for millions](15-big-tech-interviews/05-design-a-chat-assistant.md): like ChatGPT, with the numbers
- [Design: an assistant for company documents](15-big-tech-interviews/06-design-a-company-assistant.md): RAG, rights and actions
- [Six more designs, in brief](15-big-tech-interviews/07-six-more-designs.md): harm, fraud, ads, gateway, training platform, coding agent
- [ML coding](15-big-tech-interviews/08-ml-coding.md): ten algorithms from memory, and find the bug
- [Depth: when they keep asking why](15-big-tech-interviews/09-depth-when-they-keep-asking.md): five ladders of questions
- [Your stories, and a plan for eight weeks](15-big-tech-interviews/10-your-stories-and-a-plan.md): behavior, a project, and eight weeks
- [Four RAG designs on real platforms](15-big-tech-interviews/11-four-rag-designs-on-real-platforms.md): pgvector, a knowledge graph, Microsoft Foundry and AWS
- [Four RAG designs with a catch](15-big-tech-interviews/12-four-rag-designs-with-a-catch.md): news, a hospital without internet, manuals offline, and a billion passages

## Where to start

| You are... | Start with |
| --- | --- |
| New to all of this | Section 1, then go in order |
| A regular user of AI tools who wants better results | Section 1, then section 6 |
| A developer who wants to build agents | Section 1 quickly, then sections 5 to 11 |
| A platform engineer or SRE | Section 1, [the two viewpoints](TWO-VIEWPOINTS.md), [the harness](08-agentic-ai/06-the-harness.md), then sections 10 to 12 and 14 |
| Responsible for security | Section 8, then section 11 |
| Working with data, or wanting to | Sections 1, 2 and 3, then [data for AI](03-data-engineering/09-data-for-ai.md) |
| Building search or a document assistant | Sections 5, 6 and 7 |
| An MLOps or ML infrastructure engineer, or becoming one | Sections 2 and 4, then 10, 12 and 14 |
| Preparing for an interview | [Interview prep](INTERVIEW-PREP.md), then [section 15](15-big-tech-interviews/README.md) |
| Wondering why something that runs is still wrong | [Gotchas](GOTCHAS.md) |
| Deciding whether your organization should use AI | Sections 1 and 13, plus [choosing a model](06-using-llms/07-choosing-a-model.md) |

## How each lesson works

Most lessons have the same parts: the idea in one line, an everyday analogy, **where that analogy breaks**, how it really works, and the key points. Analogies are good for getting started and misleading if pushed too far, so the limits are spelled out.

Each section's own page has questions to check yourself with, its gotchas, and a longer set of interview questions.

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
| [03_tiny_neural_network.py](examples/03_tiny_neural_network.py) | A neural network from scratch | [Neurons and layers](04-deep-learning/01-neurons-and-layers.md) |
| [04_next_word_model.py](examples/04_next_word_model.py) | A miniature language model with temperature | [How LLMs write answers](05-generative-ai-and-llms/04-how-llms-write-answers.md) |
| [05_self_attention.py](examples/05_self_attention.py) | How "bank" learns it's about a river | [Attention](05-generative-ai-and-llms/02-transformers-and-attention.md) |
| [06_mini_rag.py](examples/06_mini_rag.py) | Finding the right document for a question | [RAG](06-using-llms/03-rag.md) |
| [07_agent_loop.py](examples/07_agent_loop.py) | An agent with tools, limits and approval | [The agent loop](08-agentic-ai/01-the-agent-loop.md) |
| [08_classifier_metrics.py](examples/08_classifier_metrics.py) | Thresholds, AUC and calibration on a fraud model | [Metrics in depth](02-machine-learning/05-metrics-in-depth.md) |
| [09_mini_etl.py](examples/09_mini_etl.py) | A data pipeline with quality checks and safe re-runs | [ETL and ELT](03-data-engineering/03-etl-and-elt.md) |
| [10_streaming_windows.py](examples/10_streaming_windows.py) | Counting events when some arrive late | [Batch and streaming](03-data-engineering/04-batch-and-streaming.md) |
| [11_rag_metrics.py](examples/11_rag_metrics.py) | Scoring keyword, semantic and hybrid search | [RAG metrics](07-rag/04-rag-metrics.md) |
| [12_agent_budget.py](examples/12_agent_budget.py) | A budget that stops a runaway agent | [Cost control and budgets](10-production/02-cost-control-and-budgets.md) |
| [13_lora_by_hand.py](examples/13_lora_by_hand.py) | Teaching a frozen layer with a small add-on | [Fine-tuning](06-using-llms/04-fine-tuning.md) |
| [14_layered_guardrails.py](examples/14_layered_guardrails.py) | One request passing through each layer of checks | [Layers of guardrails](11-guardrails-and-security/03-layers-of-guardrails.md) |
| [15_red_team.py](examples/15_red_team.py) | Attacks scored against a weak and a stronger defense | [Red teaming](11-guardrails-and-security/07-red-teaming.md) |
| [16_error_budget.py](examples/16_error_budget.py) | How fast a service uses up its error budget | [SLOs and error budgets](12-sre-for-ai/02-slos-and-error-budgets.md) |
| [17_index_sync.py](examples/17_index_sync.py) | Keeping a search index in step with changing documents | [Pipelines for RAG and agents](03-data-engineering/10-pipelines-for-rag-and-agents.md) |
| [18_bpe_tokenizer.py](examples/18_bpe_tokenizer.py) | Building a tokenizer by merging common neighbors | [Tokens and embeddings](05-generative-ai-and-llms/01-tokens-and-embeddings.md) |
| [19_llm_numbers.py](examples/19_llm_numbers.py) | Where an LLM's parameters and memory go | [The numbers behind an LLM](05-generative-ai-and-llms/08-the-numbers-behind-an-llm.md) |
| [20_compare_two_versions.py](examples/20_compare_two_versions.py) | Whether a better score is luck, and whether a judge can be trusted | [Is the difference real?](09-evaluation/07-is-the-difference-real.md) |
| [21_boosted_trees.py](examples/21_boosted_trees.py) | Small trees repairing each other's errors | [Trees, forests and boosting](02-machine-learning/07-trees-and-boosting.md) |
| [22_structured_output.py](examples/22_structured_output.py) | Checking a model's reply, and explaining what was wrong | [Structured output](06-using-llms/09-structured-output.md) |
| [23_llm_gateway.py](examples/23_llm_gateway.py) | Keys, budgets, cache and fallback in one place | [The LLM gateway](14-mlops-and-the-ai-platform/10-llm-gateway.md) |
| [24_batching.py](examples/24_batching.py) | Why LLM servers let new requests in at any moment | [Inference](14-mlops-and-the-ai-platform/03-inference-architecture.md) |
| [25_ml_coding.py](examples/25_ml_coding.py) | Ten classic interview algorithms, tested | [ML coding](15-big-tech-interviews/08-ml-coding.md) |
| [26_where_to_run.py](examples/26_where_to_run.py) | Does a model fit, and is an own server cheaper than an API? | [Where should the model run?](06-using-llms/13-where-should-the-model-run.md) |
| [27_tenant_isolation.py](examples/27_tenant_isolation.py) | Two customers, one service, and an attempt to cross the border | [How vendors protect your data](06-using-llms/14-how-vendors-protect-your-data.md) |
| [28_agent_load_balancing.py](examples/28_agent_load_balancing.py) | Which server should take an agent's next step? | [Load balancing and scaling agents](08-agentic-ai/17-load-balancing-and-scaling-agents.md) |
| [29_knowledge_graph.py](examples/29_knowledge_graph.py) | Building a small graph, merging names, and following a path | [Knowledge graphs](07-rag/07-knowledge-graphs.md) |
| [30_agent_graph.py](examples/30_agent_graph.py) | A workflow that pauses for a person and continues later | [Agent workflows as graphs](08-agentic-ai/19-agent-workflows-as-graphs.md) |
| [31_recommender.py](examples/31_recommender.py) | Learning hidden tastes from ratings | [Recommender systems](02-machine-learning/10-recommender-systems.md) |
| [32_forecasting.py](examples/32_forecasting.py) | Simple forecasts, tested by walking forward | [Forecasting: time series](02-machine-learning/11-time-series-forecasting.md) |
| [33_causal_inference.py](examples/33_causal_inference.py) | Why a good program can look harmful | [Cause and effect](02-machine-learning/12-cause-and-effect.md) |
| [34_reinforcement_learning.py](examples/34_reinforcement_learning.py) | A robot learns to avoid a cliff | [Reinforcement learning](02-machine-learning/13-reinforcement-learning.md) |
| [35_privacy.py](examples/35_privacy.py) | Hiding one person in noise, and three hospitals learning together | [Privacy methods: learning without looking](13-responsible-ai/03-privacy-methods.md) |
| [36_agentic_rag.py](examples/36_agentic_rag.py) | Three searches that depend on each other, and a check that prevents a confident mistake | [Agentic RAG in depth](07-rag/09-agentic-rag-in-depth.md) |
| [37_guardrail_cost.py](examples/37_guardrail_cost.py) | What four checks add to the bill, and four ways to lower it | [What guardrails cost](11-guardrails-and-security/09-what-guardrails-cost.md) |
| [38_governance_gate.py](examples/38_governance_gate.py) | A record for each system, and a gate that says what is missing | [AI governance, day to day](13-responsible-ai/04-ai-governance.md) |
| [39_agent_memory.py](examples/39_agent_memory.py) | Facts, events, rules and a summary, in one small class | [Building agent memory](08-agentic-ai/22-building-agent-memory.md) |
| [40_long_chat_cost.py](examples/40_long_chat_cost.py) | Seven ways to handle a long chat, with the bill for each | [Long chats and their cost](08-agentic-ai/23-long-chats-and-their-cost.md) |
| [41_skills.py](examples/41_skills.py) | A list of skills, with the full text loaded only when needed | [Skills: know-how on demand](08-agentic-ai/24-skills.md) |
| [42_hooks.py](examples/42_hooks.py) | Code that refuses a step, or says "not finished yet" | [Coding agents: instructions, hooks and plans](08-agentic-ai/25-coding-agents.md) |
| [43_tool_calls.py](examples/43_tool_calls.py) | Calls side by side, and errors that say what to do | [Tool calling in depth](08-agentic-ai/26-tool-calling-in-depth.md) |
| [44_agent_roles.py](examples/44_agent_roles.py) | Router, planner, executor, workers, critic and supervisor in one small team | [Agents by role: router, planner, executor and the rest](08-agentic-ai/27-agents-by-role.md) |
| [45_agent_cards.py](examples/45_agent_cards.py) | Checks agent cards, and chooses a specialist by its skills | [Agent cards in depth](08-agentic-ai/28-agent-cards.md) |
| [46_agent_failover.py](examples/46_agent_failover.py) | An agent crashes during a refund: paid once, twice or never? | [Agents that survive failures](12-sre-for-ai/09-agents-that-survive-failures.md) |
| [47_llm_capacity.py](examples/47_llm_capacity.py) | Pay per token, reserve capacity, or rent GPUs? One day, hour by hour | [LLM deployment models](06-using-llms/16-llm-deployment-models.md) |
| [48_semantic_layer.py](examples/48_semantic_layer.py) | The same question, with guessed SQL and with agreed definitions | [The semantic layer](03-data-engineering/14-semantic-layer.md) |
| [49_same_embedding_model.py](examples/49_same_embedding_model.py) | What happens when questions use another embedding model | [Semantic search](07-rag/12-semantic-search.md) |
| [50_gotchas.py](examples/50_gotchas.py) | Ten traps where the numbers look fine and are wrong | [Gotchas](GOTCHAS.md) |
| [51_rag_end_to_end.py](examples/51_rag_end_to_end.py) | A whole RAG system in one file, with nine tests | [A RAG system from start to finish](07-rag/19-rag-from-start-to-finish.md) |
| [52_score_use_cases.py](examples/52_score_use_cases.py) | Six AI ideas: stop signs, points, and money | [How to identify an AI use case](01-the-big-picture/11-how-to-find-an-ai-use-case.md) |
| [53_workflow_or_agent.py](examples/53_workflow_or_agent.py) | The same requests through five designs, with the cost of each | [Workflow, agent or agentic AI?](08-agentic-ai/29-workflow-agent-or-agentic-ai.md) |

The **[labs](labs/README.md)** are larger and need packages or Docker: a full observability stack, MLflow and a Kubeflow pipeline, an LLM gateway with guardrails, agents that talk over MCP and A2A, RAG on PostgreSQL, a deep agent, and agent memory. They don't need an API key either.

## Reference

- [AI right now](AI-RIGHT-NOW.md): a dated snapshot of the field
- [The two viewpoints](TWO-VIEWPOINTS.md): software developer and platform engineer
- [Interview prep](INTERVIEW-PREP.md): questions and model answers for every section
- [Glossary](GLOSSARY.md): every term in one place
- [Resources](RESOURCES.md): papers, courses and tools worth your time
- [What's new](WHATS-NEW.md): what has been added, and when
- [Contributing](CONTRIBUTING.md): how to add or correct something

## Keeping it current

AI moves fast, but the foundations don't. Ideas in sections 1 to 5 should stay true for years. Anything likely to change is marked **Changing quickly** with the date it was last checked.

Found a mistake, or something unclear? Please open an issue.

## Credits

The structure was inspired by [Paulina Grunwald's NCP-AAI study notes](https://github.com/paulina-grunwald/nvidia-agentic-ai-NCP-AAI). The choice of LLM topics was informed by Ashish Prajapati's *Analogies Cloud* course slides for the NVIDIA NCA-GENL exam. The explanations, analogies, diagrams and code here were written for this repository. It isn't affiliated with NVIDIA.
