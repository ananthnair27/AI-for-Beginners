# 15. Interviews at big tech level

How to prepare for AI interviews at companies such as Meta and Google, where you design systems for hundreds of millions of people, write code with someone watching, and are asked "why?" five times in a row.

**You need:** the sections for your role. [Interview prep](../INTERVIEW-PREP.md) lists them, and has short questions for each. This section is about putting it all together.

```mermaid
graph TD
    A["Know the process"] --> B["System design: a method, then practice"]
    A --> C["Coding"]
    A --> D["Depth: why, why, why"]
    A --> E["Your own stories"]
    B --> F["Mock interviews, out loud"]
    C --> F
    D --> F
    E --> F
```

## Lessons

1. [How these interviews work](01-how-these-interviews-work.md)
2. [A method for ML system design](02-a-method-for-ml-system-design.md)
3. [Estimating out loud](03-estimating-out-loud.md)
4. [Design: a ranked feed](04-design-a-ranked-feed.md)
5. [Design: a chat assistant for millions](05-design-a-chat-assistant.md)
6. [Design: an assistant for company documents](06-design-a-company-assistant.md)
7. [Six more designs, in brief](07-six-more-designs.md)
8. [ML coding](08-ml-coding.md)
9. [Depth: when they keep asking why](09-depth-when-they-keep-asking.md)
10. [Your stories, and a plan for eight weeks](10-your-stories-and-a-plan.md)
11. [Four RAG designs on real platforms](11-four-rag-designs-on-real-platforms.md)
12. [Four RAG designs with a catch](12-four-rag-designs-with-a-catch.md)

*The questions here were written for this repository, from publicly discussed topics. None comes from an interviewer, and we aren't connected with any company named. No page can promise you a job. What practice does is remove avoidable mistakes.*

## Check yourself

<details><summary>What is the first thing to do in a system design interview?</summary>

Ask what the system is for and what success means, and agree on the scale and the time limit. Drawing comes later.
</details>

<details><summary>You know a great answer, and the interviewer wants to talk about something else. What now?</summary>

Follow them. They're often steering you to the part where they can give you points.
</details>

<details><summary>Your code has a bug, and you notice it. Is it lost?</summary>

No. Finding and explaining your own bug, by testing with a small example, is a good sign.
</details>

## What goes wrong?

The [gotchas of this section](gotchas.md): mistakes that are easy to make and hard to see, how you notice them, and what to do.
