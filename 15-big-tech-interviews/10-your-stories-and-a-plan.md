# Your stories, and a plan for eight weeks

> **In one line:** Prepare six true stories, build one project you can defend, and practice out loud with other people.

## The behavior interview

Many engineers don't prepare for it, and many lose the offer there. The idea behind it: what you *did* says more than what you *would do*.

### An analogy: a witness

"I'm a careful driver" is an opinion. "The light was yellow, I braked, and the car behind me didn't" is evidence. Interviewers collect evidence.

**Where the analogy breaks:** a witness only reports. You should also say what you learned.

### STAR, with one addition

| Part | Share | Content |
| --- | --- | --- |
| **Situation** | 10% | Two sentences |
| **Task** | 10% | What was *your* job? |
| **Action** | 60% | What did **you** do, and why? Which other ways did you consider? |
| **Result** | 15% | A number, if you have one |
| **Learned** | 5% | What do you do differently today? |

Say "I" for what you did, and "we" for what the team did. Two to three minutes.

**An example, shortened:**

> Our assistant gave wrong refund rules to about 3% of users, and no alarm rang. *(S)* I was responsible for its quality. *(T)* I read 100 conversations and found that two versions of the policy were in the index. My colleague wanted to change the prompt. I showed him that the wrong text was found *before* the prompt came in, and we agreed to fix the index. I removed the old versions, and added a daily check. *(A)* Errors fell to 0.4% in two weeks. *(R)* Since then, I look at what was found before I touch a prompt. *(L)*

### Six stories are enough

One story answers several questions. Collect these:

1. A **conflict**, where you treated the other person fairly
2. A **failure** that was really yours
3. Something you **started** without being asked
4. A decision with **too little information**
5. Helping somebody else to **succeed**
6. Your **proudest** work, in depth

For AI roles, add one about **responsibility**: when did you stop, delay or limit something because it could have harmed people?

**Avoid:** "My failure is that I work too hard." Blaming others. Stories without an ending. And invented ones, because the third follow-up question finds them.

**No job experience yet?** Studies, open source, volunteering and your own projects all count.

### Your questions to them

"How do you notice when a model gets worse?" "What did the last person in this role find difficult?" "What would you like to change?" These also tell *you* whether you want to work there.

## A project that stands out

Recruiters see many "chat with your PDF" projects. What's rare is a small one that's *finished*:

- It solves a problem that you, or someone you know, really has.
- It has an **evaluation**, with a table of what you tried and what didn't work.
- It shows **cost and speed**.
- It has a limit or a safety check, and explains why.
- The README says in five lines what it is, and has a picture.
- Someone else can start it with one command.

**Some ideas:** extend [our observability lab](../labs/README.md) with a real assistant and a quality alert. Compare three ways of splitting documents on 50 questions that you wrote. Build a gateway rule, attack it, and publish the results. Repair something in an open source tool that you use.

## Eight weeks

For about 10 hours a week. Move things around to suit you, and spend the most on what you like *least*.

| Week | Learn | Do |
| --- | --- | --- |
| **1** | [How it works](01-how-these-interviews-work.md). Choose role and level | One mock interview now, to see where you stand |
| **2** | [Machine learning](../02-machine-learning/README.md), [metrics](../02-machine-learning/05-metrics-in-depth.md) | Coding, 4 problems. Algorithms 1 to 4 |
| **3** | [Deep learning](../04-deep-learning/README.md), [LLMs](../05-generative-ai-and-llms/README.md) | Coding, 4 problems. Algorithms 5 to 10 |
| **4** | [The design method](02-a-method-for-ml-system-design.md), [estimating](03-estimating-out-loud.md) | Design the feed, alone, 45 minutes |
| **5** | [RAG](../07-rag/README.md), [agents](../08-agentic-ai/README.md), [evaluation](../09-evaluation/README.md) | Design the company assistant. Start the project |
| **6** | [Training, serving, observability](../14-mlops-and-the-ai-platform/README.md) | Design the chat service. Run a lab |
| **7** | [Depth](09-depth-when-they-keep-asking.md), [guardrails](../11-guardrails-and-security/README.md) | Write six stories. Two mock interviews |
| **8** | Only your weak points | Two mock interviews. Sleep |

```mermaid
graph LR
    A["Weeks 1 to 3: basics and coding"] --> B["Weeks 4 to 6: designs and a project"]
    B --> C["Weeks 7 and 8: mock interviews and rest"]
```

### How to practice so that it sticks

- **Out loud, always.** Knowing and explaining are two different skills.
- **With people.** A friend with a list of questions is enough. Swap roles: asking teaches you a lot.
- **Record yourself once.** It's unpleasant, and very useful.
- **Repeat after 2, 7 and 21 days**, and not ten times in one evening.
- **Keep a list of mistakes**, and look at it before each interview.

## On the day

- Ask for a moment to think. Thirty seconds of silence are fine, if you announce them.
- Use water, paper, and a second device in case the connection fails.
- A bad round isn't the end. The next person doesn't know about it.
- Afterward, write down the questions for yourself. Don't publish them, because you usually agreed not to.

**If it's a no:** ask for feedback, though you'll often get none. Write down what you'd do differently, rest for a week, and go on. Many people who work there needed more than one attempt.

**If it's a yes:** ask for time to think, and talk about the offer politely. Nobody withdraws one because you asked a friendly question.

## Key points

- Six true stories with "I", a reason and a result.
- One small, finished, measured project beats five demos.
- Practice aloud, with people, and spread out over weeks.

---

**That's the whole path.** Good luck. Tell us what was missing, by opening an issue.

**Next:** [Four RAG designs on real platforms](11-four-rag-designs-on-real-platforms.md), for more practice · [Interview prep](../INTERVIEW-PREP.md) · [Section overview](README.md) · [Home](../README.md)
