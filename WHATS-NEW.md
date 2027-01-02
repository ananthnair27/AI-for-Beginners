# What's new

Newest first. Add a line whenever you add or update something.

## January 2027: nineteenth update

- **[How to identify an AI use case](01-the-big-picture/11-how-to-find-an-ai-use-case.md)**: where to look, stop signs, points, a calculation, and a form to fill in.
- **[Workflow, agent or agentic AI?](08-agentic-ai/29-workflow-agent-or-agentic-ai.md)**: five questions, ten cases, when each is overkill, and what five designs cost.
- Two new examples, and 287 interview questions in total.
- Nothing was renumbered.

## January 2027: eighteenth update

- **[The AI stack, layer by layer](01-the-big-picture/10-the-ai-stack.md)**: nine layers, compared with the OSI model, and how to find a fault with them.
- **[How embeddings capture meaning and context](07-rag/14-how-embeddings-capture-meaning.md)**: how "bank" gets another vector beside a river than beside a loan, in a real model.
- **[Chunking in depth](07-rag/15-chunking-in-depth.md)**: eight ways to split, and measurements on this repository.
- **[Ranking in depth: keyword, semantic, hybrid, reranking](07-rag/16-ranking-in-depth.md)**: BM25, fusion and rerankers, with numbers.
- **[Understanding the question](07-rag/17-understanding-the-question.md)**: follow-ups, filters, and when rewriting hurts.
- **[From passages to an answer](07-rag/18-from-passages-to-an-answer.md)**: difficult cases, citations, and checks in code.
- **[A RAG system from start to finish](07-rag/19-rag-from-start-to-finish.md)**: one question through every step, with [code that runs](examples/51_rag_end_to_end.py).
- "Semantic search" and "keyword search" are now the terms everywhere. Two new [measurements](labs/README.md#embeddings-measured), and 282 interview questions in total.
- Nothing was renumbered.

## January 2027: seventeenth update

- **[Gotchas](GOTCHAS.md)** for every section: 286 mistakes that are easy to make and hard to see, each with the sign you'd notice and a way out.
- The seven families behind them, and a short list to check at the end of each page.
- A [new example](examples/50_gotchas.py) that measures ten of them.
- Nothing was renumbered.

## January 2027: sixteenth update

- **[The semantic layer](03-data-engineering/14-semantic-layer.md)**: one definition for each number, for people and agents.
- **[Semantic search](07-rag/12-semantic-search.md)**: how it works, and why questions and passages need the same embedding model.
- **[Gotchas in embeddings and RAG](07-rag/13-embedding-and-rag-gotchas.md)**: mistakes that raise no error, with measurements and tests.
- Two new examples, a [lab](labs/README.md#embeddings-measured) that measures three real embedding models, and 274 interview questions in total.
- Nothing was renumbered.

## January 2027: fifteenth update

- **[LLM deployment models](06-using-llms/16-llm-deployment-models.md)**: pay per token, batch, reserved or your own endpoint, and which region.
- A new example that compares them for a whole day, and 268 interview questions in total.
- Nothing was renumbered.

## January 2027: fourteenth update

- **[RAG with PostgreSQL and pgvector](07-rag/10-rag-with-pgvector.md)**: tables, indexes, filters and hybrid search in PostgreSQL.
- **[Keeping the index fresh](07-rag/11-keeping-the-index-fresh.md)**: what to embed again, how often, and how to change the model.
- **[High availability and disaster recovery](12-sre-for-ai/08-high-availability-and-disaster-recovery.md)**: RPO, RTO, regions, and which data can be made again.
- **[Agents that survive failures](12-sre-for-ai/09-agents-that-survive-failures.md)**: saved state, no double actions, and moving to another region.
- **[Four RAG designs on real platforms](15-big-tech-interviews/11-four-rag-designs-on-real-platforms.md)**: pgvector, a knowledge graph, Microsoft Foundry and AWS.
- **[Four RAG designs with a catch](15-big-tech-interviews/12-four-rag-designs-with-a-catch.md)**: news, a hospital without internet, manuals offline, and a billion passages.
- A [lab](labs/README.md) with a real PostgreSQL, a new example, and 265 interview questions in total.
- Nothing was renumbered.

## January 2027: thirteenth update

- **[Agents by role: router, planner, executor and the rest](08-agentic-ai/27-agents-by-role.md)**: six jobs in a team, how to build each, and which you need.
- **[Agent cards in depth](08-agentic-ai/28-agent-cards.md)**: every field, logins, signatures, and a router that chooses by card.
- [Types of agent](08-agentic-ai/13-types-of-agent.md) now names these roles too.
- Two new examples, a [lab](labs/README.md) that signs a real card, and 257 interview questions in total.
- Nothing was renumbered.

## January 2027: twelfth update

- **[Skills: know-how on demand](08-agentic-ai/24-skills.md)**: what they are, when to use one, and how to write it.
- **[Coding agents: instructions, hooks and plans](08-agentic-ai/25-coding-agents.md)**: project instructions, plan mode, hooks, large codebases, and CI/CD.
- **[Tool calling in depth](08-agentic-ai/26-tool-calling-in-depth.md)**: may, must or must not, several at once, and errors that help.
- **[Thinking effort and batch jobs](06-using-llms/15-thinking-effort-and-batch-jobs.md)**: two settings that change the bill.
- [Human in, on and out of the loop](08-agentic-ai/10-human-in-the-loop.md) now says when an agent should hand a case to a person, and how.
- Three new examples, [two small skills](examples/skills/release-notes/SKILL.md) to copy, and 249 interview questions in total.
- Nothing was renumbered.

## January 2027: eleventh update

- **[Building agent memory](08-agentic-ai/22-building-agent-memory.md)**: four kinds, each with code, and summaries that keep what matters.
- **[Long chats and their cost](08-agentic-ai/23-long-chats-and-their-cost.md)**: why the bill explodes, seven ways out, and what those cost.
- **[AI governance, day to day](13-responsible-ai/04-ai-governance.md)**: inventory, risk levels, roles, and proof.
- **[Governance frameworks: NIST, ISO and the law](13-responsible-ai/05-governance-frameworks.md)**: used in practice, and one set of records for all.
- **[Governing agents](13-responsible-ai/06-governing-agents.md)**: freedom in steps, limits in code, and an owner.
- A [template](templates/ai-system-record.md) for recording an AI system, a [lab](labs/README.md) on memory, three new examples, and 241 interview questions in total.
- Nothing was renumbered.

## January 2027: tenth update

- **[Recommender systems](02-machine-learning/10-recommender-systems.md)**: finding, ranking, and the loop they create.
- **[Forecasting: time series](02-machine-learning/11-time-series-forecasting.md)**: simple rules first, and testing without peeking.
- **[Cause and effect](02-machine-learning/12-cause-and-effect.md)**: experiments, and what to do without one.
- **[Reinforcement learning](02-machine-learning/13-reinforcement-learning.md)**: trying, rewards, and a robot by the cliff.
- **[Reinforcement learning for LLMs](05-generative-ai-and-llms/10-reinforcement-learning-for-llms.md)**: graders, GRPO, and how models cheat.
- **[Speech: how machines listen and talk](05-generative-ai-and-llms/11-speech.md)**: recognition, voices, and word error rate.
- **[Agentic RAG in depth](07-rag/09-agentic-rag-in-depth.md)**: five decisions, how to build it, and when it is worth it.
- **[Deep agents](08-agentic-ai/20-deep-agents.md)**: a plan, files and helpers for long tasks, and one to build.
- **[Voice agents](08-agentic-ai/21-voice-agents.md)**: fast answers, interruptions, and writing for the ear.
- **[What guardrails cost](11-guardrails-and-security/09-what-guardrails-cost.md)**: every check is a model call, and how to pay less.
- **[Privacy methods: learning without looking](13-responsible-ai/03-privacy-methods.md)**: noise, federated learning, and the rest of the toolbox.
- The [cost lesson](10-production/02-cost-control-and-budgets.md) now counts the model calls that guardrails make.
- A [lab](labs/README.md) with a deep agent that really runs, seven new examples, and 233 interview questions in total.
- Nothing was renumbered.

## January 2027: ninth update

- **[Types of agent](08-agentic-ai/13-types-of-agent.md)**: five classic types, and those you meet today.
- **[MCP in depth](08-agentic-ai/14-mcp-in-depth.md)**: one message, what changed, and safe servers.
- **[A2A in depth](08-agentic-ai/15-a2a-in-depth.md)**: cards, tasks, and trust between companies.
- **[A2UI and AG-UI: agents that show screens](08-agentic-ai/16-a2ui-and-ag-ui.md)**: forms and live updates instead of only chat.
- **[Load balancing and scaling agents](08-agentic-ai/17-load-balancing-and-scaling-agents.md)**: where each step should run, and surviving crashes.
- **[Agent identity, registries and payments](08-agentic-ai/18-agent-identity-registries-and-payments.md)**: who is acting, for whom, and what it may spend.
- **[Agent workflows as graphs](08-agentic-ai/19-agent-workflows-as-graphs.md)**: when a graph helps, and when it is overkill.
- **[Knowledge graphs](07-rag/07-knowledge-graphs.md)**: facts as connections, when they help, and when they are overkill.
- **[Building a knowledge graph](07-rag/08-building-a-knowledge-graph.md)**: seven steps, and the usual tools.
- A [lab](labs/README.md) that really runs MCP and A2A, three new examples, and 219 interview questions in total.
- Nothing was renumbered.

## January 2027: eighth update

- **[Can you change the weights, and should you?](06-using-llms/12-can-you-change-the-weights.md)**: when to fine-tune and when not to, in twelve cases, and what's possible with very large and closed models.
- **[Where should the model run?](06-using-llms/13-where-should-the-model-run.md)**: on-premises, edge, hybrid and vendor hosted, with models that fit each.
- **[How vendors protect your data](06-using-llms/14-how-vendors-protect-your-data.md)**: how data is protected, how customers are kept apart, and fifteen questions for a vendor.
- Two new runnable examples, and 209 interview questions in total.
- Nothing was renumbered.

## January 2027: seventh update

- **[From software to a team of agents](01-the-big-picture/09-from-software-to-agent-teams.md)**: a one-page illustration of software, chatbot, RAG, agent and multi-agent system, and the difference between an AI agent and agentic AI.
- One more interview question on that difference, so 202 in total.

## January 2027: sixth update

- New section on **[MLOps and the AI platform](14-mlops-and-the-ai-platform/README.md)**: the architecture of training and inference, MLflow, Kubeflow, and one model followed through all of it.
- **Observability in depth** there: OpenTelemetry, Prometheus, Grafana, Jaeger, Langfuse, and twenty rules of good practice.
- **The LLM gateway**, with responsible AI checks, LiteLLM, NeMo Guardrails, and an overview of NVIDIA NeMo.
- New section on **[interviews at big tech level](15-big-tech-interviews/README.md)**: a method for system design, nine worked designs, estimating, ML coding, depth questions, and a plan for eight weeks.
- **[Labs](labs/README.md)** that you can run without an API key, three new examples, and 201 interview questions in total.
- Nothing was renumbered.

## January 2027: fifth update

- **Deeper lessons in the older sections:** 18 new ones in sections 1, 2, 4, 5, 6 and 9. Nothing was renumbered.
- **[Attention Is All You Need](05-generative-ai-and-llms/06-attention-is-all-you-need.md):** the paper, concept by concept, with an analogy for each.
- **[Semantic similarity](05-generative-ai-and-llms/07-semantic-similarity.md)** with scores from a real model, including the embarrassing ones.
- **Two full projects** from start to finish: a [prediction model](02-machine-learning/09-a-project-start-to-finish.md) and an [evaluation](09-evaluation/09-a-full-evaluation.md).
- Five new runnable examples, and 182 interview questions in total.

## January 2027: fourth update

- New section on **guardrails and security**: attack vectors, layers of guardrails, input and output checks, staying on topic, guardrails for agents, red teaming, and tools.
- New section on **SRE for AI**: SLOs, error budgets, surviving failures, safe changes, capacity, incidents, and a production readiness checklist.
- Three new **data engineering** lessons for AI: pipelines for RAG and agents, preparing training data, and watching data.
- A hands-on **Ragas** lesson, and a lesson on what people mean by **"harness"**.
- **[Two viewpoints](TWO-VIEWPOINTS.md)** for every section: how a software developer builds it, and how a platform engineer runs it.
- **159 interview questions** with model answers, and an [interview prep](INTERVIEW-PREP.md) page.
- Diagrams in 27 lessons that had none, and four new runnable examples.
- Responsible AI moved from section 11 to section 13. The security lesson moved from section 10 to section 11. Some lessons in sections 3, 7, 8 and 10 have new numbers, so old links to them may break.

## January 2027: third update

- New lessons on **types of prompt engineering**, **how to fine-tune**, **Hugging Face** and **AI cloud platforms** (Microsoft Foundry, Amazon Bedrock and Google's equivalent).
- New lessons on **LangChain, LangGraph, LangSmith and Langfuse**, **server-side and client-side agents**, and **human in, on and out of the loop**, plus a reference page of **agent concepts**.
- New lessons on **cost control and budgets** and **containers and Kubernetes**.
- The GPU lesson now compares **CPU, GPU, TPU and NPU**. Testing agents has a scorecard, and fine-tuning says more about when not to do it.
- Two new runnable examples: an enforced agent budget, and LoRA by hand.
- Some lessons inside sections 6, 8 and 10 have new numbers, so old links to them may break.

## January 2027: second update

- New section on **data engineering**: ETL and ELT, batch and streaming, warehouses, lakes and lakehouses, lineage, residency, Snowflake and Databricks, and a list of data terms.
- New section on **RAG in depth**, with a lesson on RAG metrics.
- New section on **evaluating AI systems**, and two new lessons on ML metrics and comparing models.
- Agent frameworks now have their own lesson, and there's a dated [AI right now](AI-RIGHT-NOW.md) page.
- Four new runnable examples.
- Sections were renumbered to make room. Old section 3 is now 4, 4 is 5, 5 is 6, 6 is 8, 7 is 10 and 8 is 11.

## January 2027: first version

- 8 sections, 7 runnable examples, a glossary and a resource list.
- Checked for this version: MCP, A2A, Microsoft Agent Framework, OpenTelemetry's AI conventions, OWASP's LLM list, and EU AI Act dates.

## To check again

These move fastest, so look at them first when updating.

| Topic | Where | Last checked |
| --- | --- | --- |
| MCP version and features | [Tools and MCP](08-agentic-ai/02-tools-and-mcp.md) | January 2027 |
| A2A version, and the fields of a card | [Agent cards in depth](08-agentic-ai/28-agent-cards.md) | January 2027 |
| Agent frameworks | [Agent frameworks](08-agentic-ai/07-agent-frameworks.md) | January 2027 |
| OpenTelemetry names for AI | [Monitoring and tracing](10-production/03-monitoring-and-tracing.md) | January 2027 |
| OWASP lists and recent attacks | [Attack vectors](11-guardrails-and-security/02-attack-vectors.md) | January 2027 |
| Guardrail tools | [Tools and measuring](11-guardrails-and-security/08-tools-and-measuring.md) | January 2027 |
| Red teaming tools | [Red teaming](11-guardrails-and-security/07-red-teaming.md) | January 2027 |
| Ragas version and how it's called | [Ragas, hands on](07-rag/05-ragas-hands-on.md) | January 2027 |
| Attention variants in new models | [How modern LLMs differ](05-generative-ai-and-llms/09-how-modern-llms-differ.md) | January 2027 |
| What providers enforce in schemas | [Structured output](06-using-llms/09-structured-output.md) | January 2027 |
| Models for tables | [Trees, forests and boosting](02-machine-learning/07-trees-and-boosting.md) | January 2027 |
| Kubeflow's parts and versions | [Kubeflow](14-mlops-and-the-ai-platform/05-kubeflow.md) | January 2027 |
| MLflow features | [MLflow](14-mlops-and-the-ai-platform/04-mlflow.md) | January 2027 |
| LLM serving on Kubernetes: KServe, llm-d | [Inference](14-mlops-and-the-ai-platform/03-inference-architecture.md) | January 2027 |
| Versions in the labs | [Labs](labs/README.md) | January 2027 |
| LiteLLM settings and security news | [The LLM gateway](14-mlops-and-the-ai-platform/10-llm-gateway.md) | January 2027 |
| NeMo's parts, and NeMo Guardrails classes | [Responsible AI and NeMo](14-mlops-and-the-ai-platform/11-responsible-ai-and-nemo.md) | January 2027 |
| Interview formats | [How these interviews work](15-big-tech-interviews/01-how-these-interviews-work.md) | January 2027 |
| The meaning of "harness" | [What people mean by "harness"](08-agentic-ai/06-the-harness.md) | January 2027 |
| Which models to fine-tune, and which services offer it | [How to fine-tune](06-using-llms/05-how-to-fine-tune.md) | January 2027 |
| Citations offered by vendors | [From passages to an answer](07-rag/18-from-passages-to-an-answer.md) | January 2027 |
| Products and proposals in the AI stack | [The AI stack, layer by layer](01-the-big-picture/10-the-ai-stack.md) | January 2027 |
| Semantic layer tools, and the shared format | [The semantic layer](03-data-engineering/14-semantic-layer.md) | January 2027 |
| Embedding models, their instructions, and which share a map | [Semantic search](07-rag/12-semantic-search.md) | January 2027 |
| Names and surcharges of capacity options | [LLM deployment models](06-using-llms/16-llm-deployment-models.md) | January 2027 |
| pgvector's version and defaults | [RAG with PostgreSQL and pgvector](07-rag/10-rag-with-pgvector.md) | January 2027 |
| Prices and end dates of embedding models | [Keeping the index fresh](07-rag/11-keeping-the-index-fresh.md) | January 2027 |
| RAG services on Azure and AWS | [Four RAG designs on real platforms](15-big-tech-interviews/11-four-rag-designs-on-real-platforms.md) | January 2027 |
| Foundry, Bedrock and Google's platform: names and parts | [AI cloud platforms](06-using-llms/08-cloud-ai-platforms.md) | January 2027 |
| Prompting advice for reasoning models | [Types of prompt engineering](06-using-llms/02-types-of-prompt-engineering.md) | January 2027 |
| Hugging Face libraries | [Hugging Face](06-using-llms/06-hugging-face.md) | January 2027 |
| LangChain products and Langfuse | [LangChain, LangGraph, LangSmith and Langfuse](08-agentic-ai/08-langchain-langgraph-langfuse.md) | January 2027 |
| Managed agents | [Server-side and client-side agents](08-agentic-ai/09-server-side-and-client-side-agents.md) | January 2027 |
| Kubernetes for AI | [Containers and Kubernetes](10-production/04-containers-and-kubernetes.md) | January 2027 |
| TPU and GPU generations | [CPU, GPU and TPU](04-deep-learning/04-why-gpus.md) | January 2027 |
| Which closed models can be tuned | [Can you change the weights, and should you?](06-using-llms/12-can-you-change-the-weights.md) | January 2027 |
| Models for on-premises and edge, and closed models in your own building | [Where should the model run?](06-using-llms/13-where-should-the-model-run.md) | January 2027 |
| What vendors store, for which model | [How vendors protect your data](06-using-llms/14-how-vendors-protect-your-data.md) | January 2027 |
| MCP changes after 2026-07-28 | [MCP in depth](08-agentic-ai/14-mcp-in-depth.md) | January 2027 |
| A2UI, AG-UI and MCP Apps | [A2UI and AG-UI: agents that show screens](08-agentic-ai/16-a2ui-and-ag-ui.md) | January 2027 |
| Agent payments, identity standards, MCP Registry | [Agent identity, registries and payments](08-agentic-ai/18-agent-identity-registries-and-payments.md) | January 2027 |
| Scores of computer-use agents | [Types of agent](08-agentic-ai/13-types-of-agent.md) | January 2027 |
| Graph databases and tools for building graphs | [Building a knowledge graph](07-rag/08-building-a-knowledge-graph.md) | January 2027 |
| Deep Agents: version, defaults, permissions | [Deep agents](08-agentic-ai/20-deep-agents.md) | January 2027 |
| Voice: speed, tools, and the rules for AI calls | [Voice agents](08-agentic-ai/21-voice-agents.md) | January 2027 |
| Open speech models | [Speech: how machines listen and talk](05-generative-ai-and-llms/11-speech.md) | January 2027 |
| Prices of guardrail services | [What guardrails cost](11-guardrails-and-security/09-what-guardrails-cost.md) | January 2027 |
| Federated learning and private models | [Privacy methods: learning without looking](13-responsible-ai/03-privacy-methods.md) | January 2027 |
| NIST's draft of version 2.0 | [Governance frameworks: NIST, ISO and the law](13-responsible-ai/05-governance-frameworks.md) | January 2027 |
| Colorado's law, and federal rules in the US | [Governance frameworks: NIST, ISO and the law](13-responsible-ai/05-governance-frameworks.md) | January 2027 |
| Prices and rules of prompt caching | [Long chats and their cost](08-agentic-ai/23-long-chats-and-their-cost.md) | January 2027 |
| LangChain's summary settings | [Building agent memory](08-agentic-ai/22-building-agent-memory.md) | January 2027 |
| The skill format, and who supports it | [Skills: know-how on demand](08-agentic-ai/24-skills.md) | January 2027 |
| AGENTS.md, hooks, and attacks on agents in CI | [Coding agents: instructions, hooks and plans](08-agentic-ai/25-coding-agents.md) | January 2027 |
| Tool choice settings by vendor | [Tool calling in depth](08-agentic-ai/26-tool-calling-in-depth.md) | January 2027 |
| Effort levels, and limits of batch jobs | [Thinking effort and batch jobs](06-using-llms/15-thinking-effort-and-batch-jobs.md) | January 2027 |
| The whole snapshot | [AI right now](AI-RIGHT-NOW.md) | January 2027 |
| Snowflake and Databricks products | [Snowflake and Databricks](03-data-engineering/08-snowflake-and-databricks.md) | January 2027 |
| Data tools and mergers | [The tools](03-data-engineering/07-the-data-toolbox.md) | January 2027 |
| Table formats | [Warehouses, lakes and lakehouses](03-data-engineering/02-warehouses-lakes-and-lakehouses.md) | January 2027 |
| Benchmarks and eval tools | [Benchmarks and tools](09-evaluation/05-benchmarks-and-tools.md) | January 2027 |
| EU AI Act dates | [Rules and oversight](13-responsible-ai/02-rules-and-oversight.md) | January 2027 |

## Ideas for later

- Agents that use a computer or a browser
- Running a model on your own laptop, step by step
- How researchers look inside models (interpretability)
