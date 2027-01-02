# Interview questions: The big picture

Interviewers use these to see whether you can explain simply. Short and clear beats long and technical.

Say your answer out loud before you open each one. These are short model answers, so add an example of your own.

## Basics

<details><summary>Explain AI, machine learning, deep learning and generative AI to someone who isn't technical.</summary>

AI is the goal: machines doing things that seem to need intelligence. Machine learning is one way to get there, by learning rules from examples. Deep learning is machine learning with many-layered neural networks. Generative AI creates new content, and today is mostly built with deep learning. So the terms are mostly nested, one inside the other.

*Read more:* [How it all fits together](06-how-it-fits-together.md)
</details>

<details><summary>What is the difference between discriminative and generative AI?</summary>

Discriminative models judge: they label or predict, such as "is this spam?" Generative models make something new, such as the email itself. A critic and a musician.

*Read more:* [What is generative AI?](04-what-is-generative-ai.md)
</details>

<details><summary>What is the difference between narrow AI and AGI?</summary>

Narrow AI does one job or a limited range of jobs. AGI would handle most intellectual tasks a person can. It has no agreed definition, so a good answer says that instead of giving a date for its arrival.

*Read more:* [What is AI?](01-what-is-ai.md)
</details>

<details><summary>What is the difference between an AI agent and agentic AI?</summary>

An AI agent is a thing: a model with tools, memory and a loop that does a job. Agentic AI is the way of working around it: goals, one or more agents, shared memory, rules, checks and people. A cook and a restaurant. It isn't the same as multi-agent, which only says how many agents there are. The terms are used loosely, so say what you mean.

*Read more:* [From software to a team of agents](09-from-software-to-agent-teams.md)
</details>

<details><summary>What makes a system "agentic"?</summary>

It pursues a goal by choosing actions, using tools, looking at the results, and deciding what to do next. It's a scale, and not a yes or no. The ability to act is also what makes it riskier than a chatbot.

*Read more:* [What is agentic AI?](05-what-is-agentic-ai.md)
</details>

<details><summary>Describe the layers of an AI product.</summary>

From the bottom: energy, chips, the platform with its clusters, the software that serves models, the models, a gateway, the context with prompts, RAG, memory and tools, the agents, and the product. Data, security, evaluation and governance run through all of them. There's no official standard as with OSI, so say that it's one useful picture. Its best use is finding faults layer by layer, and the context is to blame more often than the model.

*Read more:* [The AI stack, layer by layer](10-the-ai-stack.md)
</details>

## Going deeper

<details><summary>When would you choose classic machine learning over deep learning?</summary>

When the data is a table of rows and columns, when there isn't much of it, or when you need something cheap and easier to explain. Deep learning wins on images, sound and language, because it learns the useful features from raw data.

*Read more:* [What is deep learning?](03-what-is-deep-learning.md)
</details>

<details><summary>Why did deep learning take off around 2012 and not earlier? The ideas were decades old.</summary>

Three things came together: much more data, GPUs that made training fast enough, and better training methods. That year, a deep network won the ImageNet image contest by a wide margin.

*Read more:* [What is deep learning?](03-what-is-deep-learning.md)
</details>

<details><summary>Why do language models state false things so confidently?</summary>

They're trained to continue text in a plausible way, and plausible isn't the same as true. Nothing in the basic process checks facts. Giving them sources, allowing "I don't know", and verifying the output all help. None of them removes the problem completely.

*Read more:* [How LLMs write answers](../05-generative-ai-and-llms/04-how-llms-write-answers.md)
</details>

<details><summary>What have the past waves of AI taught us?</summary>

Progress comes when methods, data and hardware are ready together. Each wave promised too much and left something useful. And general methods with more computing power have tended to beat handmade cleverness, which Rich Sutton called the bitter lesson.

*Read more:* [A short history of AI](08-a-short-history.md)
</details>

<details><summary>How do you find good AI use cases in a company?</summary>

I'd watch the work and ask what people repeat, copy, wait for and look up. Each task becomes one sentence with its time, frequency and a better result. Then stop signs, such as an exact rule or data we may not use. The rest gets points for value, feasibility and demand, multiplied. I'd calculate the best three, and test one with 20 to 50 real cases.

*Read more:* [How to identify an AI use case](11-how-to-find-an-ai-use-case.md)
</details>

## Scenarios

<details><summary>A manager says "we need AI for this". How do you respond?</summary>

Ask what problem they want solved, how they'd measure success, and what a mistake would cost. Then propose the simplest thing that works: a rule, a search, a classic model, an LLM prompt, and only then an agent. **A strong answer** includes a case where you'd recommend no AI at all.

*Read more:* [How it all fits together](06-how-it-fits-together.md)
</details>

<details><summary>Would you use rules, machine learning or generative AI for each: validating a postal code, predicting which customers will leave, drafting replies to complaints?</summary>

Rules for the postal code, because the format is known. Machine learning for customers leaving, because the pattern is hidden in past data. Generative AI for the drafts, because the output is new text, with a person checking before it's sent.

*Read more:* [What is machine learning?](02-what-is-machine-learning.md)
</details>

<details><summary>How do you work out whether an AI feature is worth building?</summary>

Estimate how often the task happens, its cost today, the share of results that are usable, the time to check them, and the running cost. Then find the number that decides it, usually the usable share, and measure that first on 20 to 50 real cases.

*Read more:* [Is AI the right tool?](07-is-ai-the-right-tool.md)
</details>

<details><summary>You have thirty AI ideas and money for one. How do you choose?</summary>

First drop those with a stop sign. Score the rest with three people, and talk about the differences. For the best three, calculate the saving *including the time to check results*, and the share of usable results it needs. Then choose one that's frequent, easy to check, easy to undo, and has an owner. **A strong answer** says that the most impressive idea is rarely the right first one.

*Read more:* [How to identify an AI use case](11-how-to-find-an-ai-use-case.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
