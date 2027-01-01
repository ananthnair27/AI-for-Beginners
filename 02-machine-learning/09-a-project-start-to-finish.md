# A project, start to finish

> **In one line:** One prediction project from the first meeting to the third month, including the moments where such projects usually go wrong.

The gym and its numbers are invented. The order of the steps, and the mistakes, are real.

## The wish

A chain of gyms says: "Use AI to stop people from canceling."

That isn't a task for a model yet. Three questions turn it into one:

| Question | Answer |
| --- | --- |
| **What will you do with the prediction?** | The team calls members and offers a free session with a trainer |
| **How many can you call?** | 200 a week |
| **When do you need to know?** | Four weeks before they leave. Later, it's too late |

So the real task is: **each Monday, name the 200 members for whom a call makes the biggest difference.** That decides the measure, too. Nobody needs a good score across all 20,000 members. What counts is who is in the *top 200*.

## First mistake: no baseline

Before any model, the simplest rule: call those who haven't come for 21 days.

Tested on last year's data: of the 200 on the list, **52** really canceled within the next eight weeks. That's 26%. A random list of 200 would contain 8. So the model has to beat 52, and not 8.

## Second mistake: too good to be true

The first model finds 171 of 200. Everybody is delighted. That's the moment to worry.

They check which columns matter. At the top is `locker_returned`. People return their locker key *because* they've canceled. The model had read the answer. This is [leakage](03-from-data-to-model.md).

They take it out, and rebuild every column as it stood on the Monday in question. Now: **83** of 200.

Not 171. But 83 is real, and far better than 52.

```mermaid
graph LR
    A["Random: 8"] --> B["Simple rule: 52"]
    B --> C["Honest model: 83"]
    C -.->|"leak"| D["Too good: 171"]
```

## The data, split by time

```mermaid
graph LR
    A["Jan to Aug: training"] --> B["Gap of 8 weeks"]
    B --> C["Nov: choose settings"]
    C --> D["Gap"]
    D --> E["Feb: final test, once"]
```

Why not at random? Because you'd train on members from March and test on February. In real use, you never know the future. And why the **gap**? Whether somebody "cancels within eight weeks" is only known eight weeks later.

## What made the difference

| Step | Found in the top 200 |
| --- | --- |
| Simple rule | 52 |
| Boosted trees, raw columns | 64 |
| + visits *compared with their own usual* | 77 |
| + trainer left, class canceled | 83 |
| + a week of tuning | 84 |

The jump came from the [columns](08-preparing-the-columns.md), and the second one from a receptionist, who said: "They leave when their favorite trainer leaves." A week of tuning gained one person.

## Third mistake: predicting isn't helping

The model finds who will *leave*. But whom does a *call help*?

| | Leaves without a call | Stays without a call |
| --- | --- | --- |
| **Stays after a call** | **Call them** | A wasted call |
| **Leaves after a call** | Nothing helps (moved away) | Careful: the call reminded them that they pay |

The model can't tell these apart. You need an **experiment**: from the list, call a random half, and leave the other half alone.

Result after eight weeks, with 800 members in each half:

| | Canceled |
| --- | --- |
| Called | 264 of 800, 33% |
| Not called | 328 of 800, 41% |

So the calls keep about **8 in 100**. Without the control group, the team would have reported "67% of those we called stayed!" It sounds wonderful, and 59% would have stayed anyway.

With these results, one can even predict the *effect* of a call, and choose the members for whom it's largest. That's called **uplift modeling**.

## Is it worth it?

| | |
| --- | --- |
| Calls in a month | 800 |
| Members kept (8%) | 64 |
| Value of each, $40 × 9 more months | $360 |
| **Benefit** | **$23,040** |
| Cost of calls and sessions, $15 each | $12,000 |
| Running the model | $500 |
| **Left over** | **about $10,500 a month** |

It pays, and not by a factor of 100. If the calls kept only 4 in 100, it would lose money. Do this calculation *before* the project, with a pessimistic number.

## Live

- Every Monday at 5 a.m., a job prepares the columns, scores everyone, and writes the list, with the reason beside each name: "usually 3 visits a week, now none for 12 days".
- The reason matters as much as the name. It tells the caller what to talk about.
- Ten percent of the list is still not called, for good. Otherwise, nobody will know in a year whether it still works.

## The third month

The hits fall from 83 to 60. Nothing was changed. What happened?

1. **Data:** one gym has new entrance gates, and its visits no longer arrive. Every member there looks as if they'd left. *Repaired in an hour, once it was noticed.*
2. **World:** January. Thousands of new members, who behave differently. *Train again, with last January included.*
3. **Success:** members who are called, and stay, now count as "the model was wrong". *Judge it on the group that isn't called.*

The third one surprises nearly every team. A model that changes the world also changes its own data.

## The lessons, in short

| Mistake | Protection |
| --- | --- |
| Started with a model | Start with the decision, and how many you can act on |
| No comparison | A simple rule as a baseline |
| Delighted by a great score | Look for leaks first |
| Split at random | Split by time, with a gap |
| Predicted, and didn't help | A control group |
| Left alone after launch | Watch the data, and keep a group untouched |

## Key points

- Begin with the action. It decides what the model has to be good at.
- A result that's too good is a bug until proven otherwise.
- Only a control group tells you whether you've helped.

---

**Next:** [section 3. Data engineering](../03-data-engineering/README.md) · [Section overview](README.md) · [Home](../README.md)
