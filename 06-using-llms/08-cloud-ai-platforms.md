# AI cloud platforms: Microsoft, Amazon and Google

> **In one line:** Microsoft Foundry, Amazon Bedrock and Google's Gemini Enterprise Agent Platform do the same job: many models, agents, safety and billing behind one company login.

## An analogy: a food hall

You could visit ten separate restaurants, with ten bills and ten sets of rules. Or you could go to a food hall: many kitchens, one entrance, one bill, one set of safety inspections.

Calling a model maker directly is the restaurant. These platforms are the food hall. The kitchens (the models) overlap a lot, so people usually choose the hall that is next to their office.

**Where the analogy breaks:** you can walk to another food hall tomorrow. Moving data, logins and agents between clouds is real work.

## Who is who

| | Microsoft | Amazon | Google |
| --- | --- | --- | --- |
| **Cloud** | Azure | AWS | Google Cloud |
| **Main AI platform** | **Microsoft Foundry** | **Amazon Bedrock** | **Gemini Enterprise Agent Platform** |
| **Older names you'll see** | Azure AI Studio, Azure AI Foundry | | Vertex AI |
| **Known for** | OpenAI's models, plus Claude, Llama and many more | Claude, Llama, Amazon's own Nova and others | Gemini, plus Claude and open models |
| **Running agents** | Foundry Agent Service | Bedrock AgentCore | Agent runtime in the platform |
| **Its own agent framework** | Microsoft Agent Framework | Strands Agents | Agent Development Kit (ADK) |
| **Training your own ML models** | Azure Machine Learning | Amazon SageMaker AI | Included in the platform |
| **AI chips of its own** | Maia | Trainium, Inferentia | TPU |
| **Ready-made assistant for staff** | Microsoft 365 Copilot | Amazon Quick | Gemini Enterprise app |

## What each one is

### Microsoft Foundry

[Microsoft describes it](https://learn.microsoft.com/azure/foundry/what-is-foundry) as one place for building agents, models and apps, with shared access rules and networking. It has three main parts: a catalog of more than 10,000 models, an agent service, and tools and knowledge for those agents. The agent service offers two kinds:

- **Prompt agents:** you describe the agent, and Microsoft runs it. No code to host.
- **Hosted agents:** you bring your own code, in a framework such as LangGraph, and Microsoft runs it.

### Amazon Bedrock

Bedrock gives you many companies' models through one API. [AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html) is its set of parts for agents, usable separately and with any framework: a runtime, memory, a gateway that turns your APIs into tools, identity, a browser, a code sandbox, tracing, and rules about what an agent may do.

OpenAI's models used to be mainly on Azure. In April 2026 they also [arrived on Bedrock](https://aws.amazon.com/blogs/aws/top-announcements-of-the-whats-next-with-aws-2026/), at first as a limited preview, so "which cloud has which model" matters less each year.

**Bedrock or SageMaker AI?** Bedrock is for *using* models. SageMaker AI is for *building and training* them.

### Google's Gemini Enterprise Agent Platform

This is the new name, since [April 2026](https://www.hpcwire.com/aiwire/2026/04/23/google-unveils-gemini-enterprise-agent-platform/), for **Vertex AI** with more agent features added. Inside it, Model Garden offers more than 200 models, Agent Studio is a visual builder, and ADK is the code route. Many articles and some code still say Vertex AI.

> **Changing quickly.** These products are renamed and extended several times a year, so learn the *parts* below and look up the names. *Checked January 2027.*

## The parts they all have

Once you know one platform, you can find your way around the others:

| Part | What it does | Learn the idea |
| --- | --- | --- |
| **Model catalog** | One API for many models | [Choosing a model](07-choosing-a-model.md) |
| **Fine-tuning** | Train on your examples | [How to fine-tune](05-how-to-fine-tune.md) |
| **Knowledge** | Managed RAG | [RAG in depth](../07-rag/README.md) |
| **Agent runtime** | Runs agents, keeps sessions apart | [Server-side agents](../08-agentic-ai/09-server-side-and-client-side-agents.md) |
| **Guardrails** | Filters inputs and outputs | [Layers of guardrails](../11-guardrails-and-security/03-layers-of-guardrails.md) |
| **Evaluation and tracing** | Scores and recordings | [Evaluation](../09-evaluation/README.md) |
| **Identity and policy** | Who and what may do which thing | [Agent concepts](../08-agentic-ai/12-agent-concepts.md) |

How the parts fit together, on any of the three:

```mermaid
graph TD
    U["Your app"] --> ID["Identity and policy"]
    ID --> AG["Agent runtime"]
    AG --> GR["Guardrails"]
    GR --> MC["Model catalog"]
    AG --> KB["Knowledge: managed RAG"]
    AG --> TG["Tools"]
    FT["Fine-tuning"] --> MC
    AG -.-> OB["Evaluation and tracing"]
```

What global, data zone, provisioned, priority and batch mean: [LLM deployment models](16-llm-deployment-models.md).

## Cloud platform, or straight to the model maker?

| | Direct (OpenAI, Anthropic, Google AI Studio...) | Cloud platform |
| --- | --- | --- |
| Time to start | Minutes | Hours or days |
| New features | Usually first | Sometimes later |
| Many makers, one contract | No | Yes |
| Private network, company login, choice of region | Varies | A main strength |
| Good for | Learning, small products | Companies already on that cloud |

Other routes: **Hugging Face** and specialist hosts for open models, **Snowflake and Databricks** if [your data already lives there](../03-data-engineering/08-snowflake-and-databricks.md), or your own servers with [Kubernetes](../10-production/04-containers-and-kubernetes.md).

## How to choose

1. **Where are your data and logins now?** That usually decides it.
2. **Is the model you need there, in the region you need?** Check, because lists differ by region. See [data residency](../03-data-engineering/06-quality-lineage-and-governance.md).
3. **What does a realistic month cost?** Include storage, search and tracing, and not only tokens.
4. **How would you leave?** Keep prompts, tests and data in your own files, and prefer open standards such as MCP and OpenTelemetry.

**Before you experiment,** set a spending alert, and delete what you create. An idle search index or a dedicated model can cost money all night. Some resources bill by the hour even when nobody uses them.

What happens to your data there? See [How vendors protect your data](14-how-vendors-protect-your-data.md).

## Key points

- Foundry, Bedrock and Gemini Enterprise Agent Platform are three answers to the same need.
- Start from where your data already is.
- Names change often, while the parts stay the same.

---

**Next:** [Structured output: answers a program can use](09-structured-output.md) · [Section overview](README.md) · [Home](../README.md)
