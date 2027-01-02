# Resources

A short list on purpose. Each one is worth the time.

## Start here

- [Neural networks, by 3Blue1Brown](https://www.3blue1brown.com/topics/neural-networks): beautiful animated videos. The best first look at how networks learn.
- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/): a small GPT running in your browser, where you can watch attention happen.
- [The Illustrated Transformer, by Jay Alammar](https://jalammar.github.io/illustrated-transformer/): the classic picture-led explanation.

## Free courses

- [Machine Learning Crash Course, by Google](https://developers.google.com/machine-learning/crash-course): solid foundations with exercises.
- [Practical Deep Learning for Coders, by fast.ai](https://course.fast.ai/): build first, theory later.
- [Hugging Face courses](https://huggingface.co/learn): LLMs, agents, diffusion and more.
- [Neural Networks: Zero to Hero, by Andrej Karpathy](https://karpathy.ai/zero-to-hero.html): build a GPT from nothing, in code.

## Papers that changed things

| Paper | Year | Why it matters |
| --- | --- | --- |
| [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | 2017 | Introduced the transformer |
| [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) | 2020 | GPT-3: one model, many tasks, from examples in the prompt |
| [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401) | 2020 | Gave RAG its name |
| [Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239) | 2020 | Made diffusion practical for images |
| [LoRA](https://arxiv.org/abs/2106.09685) | 2021 | Cheap fine-tuning |
| [Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903) | 2022 | Showing the steps improves reasoning |
| [InstructGPT](https://arxiv.org/abs/2203.02155) | 2022 | Turned a text predictor into an assistant with human feedback |
| [ReAct](https://arxiv.org/abs/2210.03629) | 2022 | The think, act, observe pattern |

## Prompting and fine-tuning

- [The Prompt Report](https://arxiv.org/abs/2406.06608): a survey of 58 text prompting techniques, if you want the full list.
- [LoRA Without Regret, by Thinking Machines](https://www.thinkingmachines.ai/blog/lora/): when LoRA is as good as full fine-tuning, and which settings matter.
- [TRL documentation](https://huggingface.co/docs/trl/quickstart): short, working fine-tuning examples.

## Building agents

- [Building effective agents, by Anthropic](https://www.anthropic.com/engineering/building-effective-agents): when to use a workflow and when to use an agent.
- [Business plan for agents, by Microsoft](https://learn.microsoft.com/en-nz/azure/cloud-adoption-framework/ai-agents/business-strategy-plan): strong and weak candidates for an agent, and how to rank them.
- [A practical guide to building agents, by OpenAI](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/): which work suits an agent, and when to split one into several.
- [Model Context Protocol](https://modelcontextprotocol.io/): official documentation.
- [OWASP GenAI Security Project](https://genai.owasp.org/): security risks and what to do about them.

## Security and reliability

- [Design patterns for securing LLM agents](https://arxiv.org/abs/2506.08837): six ways to build agents that resist prompt injection.
- [Google's SRE books](https://sre.google/books/): free online, and the source of most ideas in the SRE section.
- [The anatomy of an agent harness, by LangChain](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness): why each part of a harness exists.

## Data engineering

- [Fundamentals of Data Engineering](https://www.oreilly.com/library/view/fundamentals-of-data/9781098108298/), by Joe Reis and Matt Housley: a book that teaches the ideas and not one tool.
- [Data Engineering Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp): a free, hands-on course.

## MLOps, platforms and observability

- [MLOps: continuous delivery and automation pipelines, by Google](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning): the source of the three levels.
- [MLflow](https://mlflow.org/docs/latest/) and [Kubeflow](https://www.kubeflow.org/docs/): official documentation.
- [OpenTelemetry](https://opentelemetry.io/docs/), [Prometheus](https://prometheus.io/docs/introduction/overview/) and [Jaeger](https://www.jaegertracing.io/docs/): clear, free, and worth reading from the start.
- [vLLM](https://docs.vllm.ai/en/latest/): how modern LLM serving works, from the people who build it.

## Agent protocols and graphs

- [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md), [A2A guide](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-1-discovery-tasks-and-clients), [A2UI specification](https://a2ui.org/specification/v1.0-a2ui/) and [AG-UI events](https://docs.ag-ui.com/concepts/events): the sources themselves.
- [Agent Skills](https://agentskills.io/home): the open format for skills.
- [When to use graphs in RAG](https://arxiv.org/html/2506.05690v3): a careful comparison, with costs.

## Vectors in PostgreSQL

- [pgvector](https://pgxn.org/dist/vector): the documentation, short and good.
- [pgvector in production, by AWS](https://aws.amazon.com/blogs/database/running-pgvector-in-production-on-amazon-aurora-postgresql/): memory, settings and monitoring.

## Deep agents and agentic RAG

- [Deep Agents documentation](https://docs.langchain.com/oss/python/deepagents/overview) and [the article that made the term popular](https://www.langchain.com/blog/deep-agents).
- [How Anthropic built its research system](https://www.anthropic.com/engineering/multi-agent-research-system): helpers, mistakes, and costs.
- [Is agentic RAG worth it?](https://aclanthology.org/2026.acl-industry.5.pdf): a careful comparison.

## Skills and coding agents

- [The skill format](https://agentskills.io/specification), and [a study of weaknesses in public skills](https://arxiv.org/html/2601.10338).
- [Do instruction files help coding agents?](https://arxiv.org/abs/2602.11988): a study, with costs.
- [Attacks on coding agents in CI/CD](https://arxiv.org/html/2606.09935): what worked, and what helped.

## Memory and governance

- [Memory in LangGraph](https://docs.langchain.com/oss/python/concepts/memory) and [compaction in the Claude API](https://platform.claude.com/docs/en/build-with-claude/compaction).
- [Emptying tool results against summaries](https://arxiv.org/html/2508.21433v3), and [memory against long context](https://arxiv.org/html/2603.04814): two studies with costs.
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework), with its playbook.
- [Singapore's framework for agents](https://www.imda.gov.sg/-/media/imda/files/about/emerging-tech-and-research/artificial-intelligence/mgf-for-agentic-ai.pdf).

## Data protection at vendors

- [OpenAI: your data](https://developers.openai.com/api/docs/guides/your-data), [Anthropic: data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention), [Microsoft Foundry: data and privacy](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy) and [Amazon Bedrock: data protection](https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html): read the page itself before you decide, since these rules change.
- [Private Cloud Compute, by Apple](https://security.apple.com/blog/expanding-pcc): how a cloud can prove that it keeps nothing.

## Evaluation and RAG

- [Contextual retrieval](https://www.anthropic.com/engineering/contextual-retrieval): a clear write-up with measured results.
- [Ragas metrics](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/): definitions for RAG and agent metrics.
- [Interpretable Machine Learning](https://christophm.github.io/interpretable-ml-book/), by Christoph Molnar: a free book on explaining models.

## More notes like these

- [NCP-AAI study notes, by Paulina Grunwald](https://github.com/paulina-grunwald/nvidia-agentic-ai-NCP-AAI): goes much deeper into agents and NVIDIA's platform. A good next step after section 10.
