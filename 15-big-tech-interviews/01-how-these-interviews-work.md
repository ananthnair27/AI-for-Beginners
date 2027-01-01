# How these interviews work

> **In one line:** Several short interviews each test one skill, and people who weren't there decide from the notes, so your thinking has to be *heard*.

## An analogy: a driving test

The examiner knows you can read a book about driving. They want to see you drive, and above all whether you look in the mirror. So good candidates say it: "I'm checking the mirror, and now I'm changing lanes." In an interview, a silent genius gets a poor grade, because there's nothing to write down.

**Where the analogy breaks:** a driving test has fixed rules. Here the examiner gives you an unclear task *on purpose*, and watches what you do about it.

## The usual steps

```mermaid
graph TD
    A["Recruiter call: 15 to 30 minutes"] --> B["One or two screens: coding, perhaps ML basics"]
    B --> C["The loop: four to six interviews"]
    C --> D["Coding, one or two"]
    C --> E["ML system design, one or two"]
    C --> F["ML depth"]
    C --> G["Behavior"]
    D --> H["Decision, from written notes"]
    E --> H
    F --> H
    G --> H
    H --> I["Team matching and offer"]
```

### What candidates report

| | Meta, ML engineer | Google, ML engineer |
| --- | --- | --- |
| **Screen** | 45 minutes, usually two coding problems | 45 to 60 minutes of coding |
| **Coding in the loop** | One classic round, and one with an **AI assistant** in a project of several files, 60 minutes | Two rounds |
| **ML system design** | 45 minutes. One, or two at senior levels | 45 to 60 minutes |
| **ML knowledge** | Mostly inside system design | A round of its own |
| **Behavior** | 45 minutes | 30 to 45 minutes, known as *Googleyness* |
| **Decision** | After the loop, then team matching | A hiring committee that never met you |

> **Changing quickly, and not official.** This comes from guides written by others: [Aced](https://www.aced.io/guides/meta-machine-learning-engineer-interview) and [LeetML](https://leetml.org/company/meta-ml-interview-guide.html) for Meta, and [SpaceComplexity](https://spacecomplexity.ai/blog/google-machine-learning-engineer-interview) for Google. There are also [reports](https://levelop.dev/blog/google-coding-interviews-in-2026-what-changed-and-what-didnt) of a Google trial round where you read and improve code with an AI. We couldn't confirm that. Formats differ by role, level and country, so **ask your recruiter**. They want you to do well, and will tell you. *Checked January 2027.*

## What each round is really testing

| Round | They say | They check |
| --- | --- | --- |
| **Coding** | "Solve this" | Do you ask, plan, write clean code, and test it without being told? |
| **Coding with AI** | "Use the assistant" | Do you *check* what it writes? Can you find your way in unknown code? |
| **ML system design** | "Design our feed" | Can you turn a vague wish into a model that helps a business, at scale? |
| **ML depth** | "How does Adam work?" | Do you understand, or have you memorized? |
| **Behavior** | "Tell me about a conflict" | Would people want to work with you again? |

### When an AI assistant is allowed

- Read the code and the failing test *first*, and say what you think is wrong.
- Give it small, clear tasks. Don't paste in the whole problem.
- Read every line before accepting it, aloud. "This looks right, but it ignores an empty list."
- Run the tests after each step.

And where it isn't allowed, don't. Interviewers notice, and it ends the process.

## Levels

The same question is asked at all levels. The *answer* is judged differently:

| Level (roughly) | In a system design, they expect |
| --- | --- |
| **Early career** (Meta E3 to E4, Google L3 to L4) | A working design with some help. Solid basics |
| **Senior** (E5, L5) | You lead. You see trade-offs yourself, and go deep in two areas |
| **Staff** (E6, L6) | You question the goal, see what breaks in two years, and think about teams and cost |

A strong performance at the wrong level leads to an offer one level lower. So ask which level you're being interviewed for.

## The role decides the mix

| Role | Most weight |
| --- | --- |
| **ML engineer** | ML system design, coding |
| **Software engineer, AI infrastructure** | Distributed systems, [training](../14-mlops-and-the-ai-platform/02-training-architecture.md) and [serving](../14-mlops-and-the-ai-platform/03-inference-architecture.md), coding |
| **Research engineer** | Depth, building a paper in code, experiments |
| **AI or applied engineer** | LLM applications, RAG, agents, evaluation |
| **SRE or platform** | [Reliability](../12-sre-for-ai/README.md), Linux and networks, [observability](../14-mlops-and-the-ai-platform/07-observability-foundations.md), scripts |
| **Data scientist** | Statistics, experiments, SQL, product sense |

## Why good people fail

1. **They start at once.** Ten minutes later, it's the wrong problem.
2. **They're silent** while thinking.
3. **They recite.** "First, two towers..." before hearing what it's for.
4. **They never mention measuring.**
5. **They defend** instead of thinking when the interviewer gives a hint.
6. **They don't test** their code.

Every one of these is a habit, and habits can be trained in some weeks.

And sometimes good people fail without any mistake. The process has luck in it. Most companies let you try again after a time, often 6 to 12 months.

## Key points

- Say what you think, because only what's written down counts.
- Ask for the format and the level. It's allowed, and it helps.
- Senior candidates lead, and weigh one thing against another without being asked.

---

**Next:** [A method for ML system design](02-a-method-for-ml-system-design.md) · [Section overview](README.md) · [Home](../README.md)
