# Interview prep

282 questions with short model answers, grouped by section. Each set goes from basics, to deeper questions, to scenarios. The questions were written for this repository. They cover common topics and aren't taken from any company's interviews.

Interviewers like to ask what can go wrong. The [gotchas](GOTCHAS.md) of each section are good material for that.

## The questions

| Section | Questions |
| --- | --- |
| 1. The big picture | [13 questions](01-the-big-picture/interview-questions.md) |
| 2. Machine learning | [21 questions](02-machine-learning/interview-questions.md) |
| 3. Data engineering | [17 questions](03-data-engineering/interview-questions.md) |
| 4. Deep learning | [14 questions](04-deep-learning/interview-questions.md) |
| 5. Generative AI and LLMs | [22 questions](05-generative-ai-and-llms/interview-questions.md) |
| 6. Using LLMs | [26 questions](06-using-llms/interview-questions.md) |
| 7. RAG in depth | [32 questions](07-rag/interview-questions.md) |
| 8. Agentic AI | [44 questions](08-agentic-ai/interview-questions.md) |
| 9. Evaluating AI systems | [15 questions](09-evaluation/interview-questions.md) |
| 10. Running AI for real | [10 questions](10-production/interview-questions.md) |
| 11. Guardrails and security | [16 questions](11-guardrails-and-security/interview-questions.md) |
| 12. SRE for AI | [17 questions](12-sre-for-ai/interview-questions.md) |
| 13. Responsible AI | [16 questions](13-responsible-ai/interview-questions.md) |
| 14. MLOps and the AI platform | [19 questions](14-mlops-and-the-ai-platform/interview-questions.md) |

**Aiming at a company like Meta or Google?** [Section 15](15-big-tech-interviews/README.md) goes further: how the interviews work, a method for system design, seventeen worked designs, ML coding, depth questions, and a plan for eight weeks.

## Where to focus

| Role | Start with sections |
| --- | --- |
| AI or GenAI engineer | 5 to 11, then 14 |
| ML engineer or data scientist | 2, 4, 5, 9 and 14 |
| Data engineer | 3, then 7 and 12 |
| Platform, MLOps or SRE engineer | 4, 8, 10, 11, 12 and 14 |
| AI security engineer | 8 and 11 |
| Product manager or analyst | 1, 6, 9 and 13 |

## How to give a good answer

1. **Say it simply first.** One plain sentence, then the detail.
2. **Name the trade-off.** "It's more accurate, but slower and more expensive."
3. **Give an example**, best of all something you built.
4. **Say how you'd measure it.** Few candidates do, and it's noticed.
5. **Admit what you don't know**, then explain how you'd find out.

## For "design a system that..." questions

Work through these in order, out loud:

1. **Goal:** who uses it, and what does success look like?
2. **Limits:** how many users, how fast, what budget, which data is private?
3. **Simplest version:** could a rule, a search or one prompt do it?
4. **Data:** where does it come from, and how does it stay fresh?
5. **Design:** the main parts, and why you chose each.
6. **Evaluation:** how will you know it works?
7. **Failure:** what goes wrong, what does it cost, and who steps in?
8. **Running it:** speed, cost, monitoring, and a safe way to release changes.

Interviewers may ask the same question from two sides: how you'd *build* it, and how you'd *run* it. [The two viewpoints](TWO-VIEWPOINTS.md) helps you to answer both.

**Practice on these:** a support assistant that answers from company documents, an agent that books travel, a system that sorts insurance claims, and a tool that reviews code. Section 15 has [worked answers to others](15-big-tech-interviews/07-six-more-designs.md).

## How to practice

- Answer out loud, in under two minutes, before opening the model answer.
- Explain one topic a day to somebody who doesn't work in tech.
- Run the [examples](README.md#run-the-examples) and change something. "I tried it and saw..." beats any definition.
- Build the [first agent project](08-agentic-ai/11-building-your-first-agent.md), and be ready to talk about what failed.

---

[Glossary](GLOSSARY.md) · [Home](README.md)
