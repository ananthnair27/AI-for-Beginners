# AI right now

> **Snapshot: January 2027.** This is the one page here that is *meant* to go out of date. The lessons explain ideas that last. This page says where things stand, so check the date before you quote it.

## The big shifts of 2026

### 1. From chatting to doing

Agents moved from demos to daily work, with coding first. On OpenRouter, a service that passes requests to many models, traffic that looks like agents grew from [about 19% of tokens in December 2025 to 79% in November 2026](https://openrouter.ai/state-of-ai/2026). That's one platform used mostly by developers, and its labels are estimates, so read it as a direction and not as a measure of the whole world.

*Learn the idea:* [the agent loop](08-agentic-ai/01-the-agent-loop.md)

### 2. Open-weight models caught up a lot

Models you can download, many of them from Chinese labs such as DeepSeek, Alibaba (Qwen) and Moonshot (Kimi), are now close to the best closed ones on many tasks, and much cheaper. Closed models still lead on the hardest work and still take most of the spending on that same platform.

*Learn the idea:* [open and closed models](05-generative-ai-and-llms/03-how-llms-are-trained.md)

### 3. Reading a million tokens became ordinary

Most leading models accept about a million tokens, roughly several long books. This changed RAG: small collections can go straight into the prompt, and retrieval is for what's large, changing, or restricted.

*Learn the idea:* [long context or RAG](07-rag/03-advanced-patterns.md)

### 4. Thinking became a dial

Many models can spend more or less effort before answering. You trade time and money for quality on each request.

*Learn the idea:* [reasoning models](05-generative-ai-and-llms/03-how-llms-are-trained.md)

### 5. The plumbing got standardized

MCP (agents to tools) and A2A (agents to agents) now both live in the [Agentic AI Foundation](https://aaif.io/blog/a2a-joins-aaif), part of the Linux Foundation.

*Learn the idea:* [tools and MCP](08-agentic-ai/02-tools-and-mcp.md)

### 6. Agents can use a computer

They can look at a screen, click and type, which lets them work with software that has no API. It's slower and more fragile than a proper tool, so it's the fallback. Security matters twice as much here.

*Learn the idea:* [security and guardrails](10-production/04-security-and-guardrails.md)

### 7. Benchmarks wore out

Several famous tests stopped being useful, because models reached the top or the questions had leaked. Testing on your own work matters more than ever.

*Learn the idea:* [benchmarks and tools](09-evaluation/05-benchmarks-and-tools.md)

### 8. Data platforms turned into AI platforms

Snowflake and Databricks both spent 2026 adding agents, AI assistants and app databases, because AI needs governed data.

*Learn the idea:* [Snowflake and Databricks](03-data-engineering/08-snowflake-and-databricks.md)

### 9. Fine-tuning moved to open models

OpenAI [closed its self-serve fine-tuning service](https://developers.openai.com/api/docs/deprecations) in December 2026. Tuning a downloadable model, or using a cloud that still offers it, is now the usual route.

*Learn the idea:* [how to fine-tune](06-using-llms/05-how-to-fine-tune.md)

## Who makes the models

Names and versions change monthly, so this lists families, not versions. A [dated list of current models](https://mungomash.com/ai/models/) is easier to keep fresh than this page.

| Maker | Family | Open weights? |
| --- | --- | --- |
| OpenAI | GPT | Mostly closed |
| Anthropic | Claude | Closed |
| Google | Gemini, Gemma | Gemini closed, Gemma open |
| Meta | Muse, Llama | Mixed |
| xAI | Grok | Mostly closed |
| Mistral AI | Mistral | Many open |
| DeepSeek | DeepSeek | Open |
| Alibaba | Qwen | Many open, the largest closed |
| Moonshot AI | Kimi | Mostly open |
| NVIDIA | Nemotron | Open |
| Ai2 | OLMo, Tulu | Fully open, including data |

"Open" comes with different licenses, and some limit commercial use. [How to choose a model](06-using-llms/07-choosing-a-model.md) works whatever the list looks like.

## Worth watching

These are real research directions. How much they'll matter is still unknown.

- **Small models on your device.** Private, fast and free to run, and getting better quickly.
- **Diffusion models for text.** They draft many words at once and refine them, instead of writing one at a time.
- **World models.** They learn to predict how a scene changes, for robots and simulation.
- **Models that act in the physical world.** Language, vision and movement in one robot model.
- **Live voice.** Talking and listening at the same time, with interruptions, like a phone call.

## What hasn't changed

- Models still make things up, so check what matters.
- Prompt injection still has no complete fix.
- Good data still beats a clever model.
- The simplest thing that works is still the right place to start.

## Updating this page

Every few months: change the date, check each claim and link, remove what has become ordinary, and add at most one or two new shifts. Move anything that has proved lasting into a lesson.
