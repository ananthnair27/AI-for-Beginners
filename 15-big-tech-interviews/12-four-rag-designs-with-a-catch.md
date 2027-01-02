# Four RAG designs with a catch

> **In one line:** Facts that change by the minute, a building without internet, knowledge that sits in drawings, and a billion passages: each breaks a different part of the usual RAG design.

These follow [four designs on real platforms](11-four-rag-designs-on-real-platforms.md). Again, try first and read afterwards. All numbers are assumptions.

| # | Task | What breaks |
| --- | --- | --- |
| 5 | Questions about the news | The index is always too old |
| 6 | A hospital without internet | No model from outside |
| 7 | Repair manuals, offline | The answer is a drawing |
| 8 | A billion passages | Everything that was easy |

## 5. Questions about the news

**The task:** "Readers ask our news app. Answers have to include what happened two minutes ago."

**Ask:** how old may an answer be? What about corrections? *Assume:* 50,000 articles and agency reports a day, visible after one minute. Withdrawn articles disappear *at once*. Most questions are about the last three days.

**Estimate**

```text
new:       50,000 × 6 passages = 300,000 a day ≈ 3.5 per second, 20 at peak
embedding: 300,000 × 300 tokens = 90 million tokens ≈ $2 a day
index:     last 30 days = 9 million passages. Older ones in an archive
questions: 2 million a day ≈ 23 per second, several hundred when something happens
```

```mermaid
graph TD
    N["New, corrected or withdrawn article"] --> K["Event stream"]
    K --> W["Workers: split, embed, recognize the event"]
    W --> HOT[("Index: last 3 days, in memory")]
    W --> WARM[("Index: 30 days")]
    K -->|"withdrawn"| X["List of blocked articles"]
    Q["Question"] --> T["Which time is meant?"]
    T --> HOT
    T --> WARM
    HOT --> R["Order by relevance × freshness, one passage per source"]
    WARM --> R
    X --> R
    R --> A["Answer with times: 'as of 14:32'"]
```

**Decisions**

- **Withdrawn articles** go on a list that is checked at *answering* time. So they're gone in a second, even if the index needs a minute.
- **Time belongs to the score:** for example, relevance × 0.5 ^ (age ÷ half-life). For "what's happening in Oslo?" the half-life is hours, and for "why did the bridge collapse in 2019?" it's switched off. A small model recognizes which one is meant.
- **The same event, 200 times.** Group articles about one event, and take the best from *different* sources. Otherwise eight passages say the same.
- **Contradictions are normal:** first 3 injured, then 12. Prefer the newest, and say the time.
- **Caches** for a minute at most, and with the event as the key. When something big happens, thousands ask the same.

**Evaluate:** each hour, questions are made automatically from new articles. Measure *time until the first right answer*.

<details><summary>A false report comes in, and the assistant spreads it. What now?</summary>

Weight sources by reliability, and for serious claims require two independent ones. Say "according to X" instead of stating it as a fact. For deaths, elections and violence, use stricter rules or a fixed text. If a report is withdrawn, block it, clear the caches, and find out from the traces who saw it.
</details>

<details><summary>Why an index at all, and not simply web search?</summary>

Web search as a tool is a good start, and can be enough. Our own index gives rights to the texts, control over sources, corrections at once, and lower cost per question at this size.
</details>

## 6. A hospital without internet

**The task:** "Doctors and nurses ask about guidelines and a patient's file. No data may leave the building."

**Ask:** how many people? What hardware? Who maintains it? *Assume:* 1,500 people with 10 questions a day. 40,000 pages of guidelines. Two servers are allowed. A small IT team.

**Estimate**

```text
questions: 15,000 a day ≈ 0.2 per second, 1.5 at peak
writing:   1.5 × 300 tokens = 450 tokens per second at peak
reading:   1.5 × 4,000 tokens = 6,000 per second
so:        one server with 2 good GPUs is enough (assumed). The second is for failures
passages:  40,000 pages × 3 = 120,000. Any database can do that
```

```mermaid
graph TD
    subgraph H["Hospital network"]
        U["Doctor, hospital login"] --> APP["App"]
        APP --> S["Search: guidelines"]
        APP --> F["Patient file, through the hospital system, with the doctor's own rights"]
        S --> PG[("PostgreSQL with pgvector")]
        APP --> M1["Server 1: open LLM, embeddings, reranker"]
        APP -.->|"if 1 fails"| M2["Server 2: the same"]
    end
    UPD["Signed package every month: models, guidelines"] -->|"checked, by hand"| H
```

**Decisions**

- **Open models** for everything: answers, embeddings, reranking, reading scans. Check [licenses and sizes](../06-using-llms/13-where-should-the-model-run.md).
- **Choose a model that fits twice,** so that one server can fail. A slightly smaller model that's always there beats a large one without a spare.
- **Don't embed patient files.** They change hourly and have strict rights. Fetch the file for *this* patient when asked, and give the model the relevant parts.
- **Guidelines have versions.** Search only the valid ones, and show number and date.
- **Updates without internet:** a signed package with models, guidelines and the results of the tests. It's tried on server 2 first.
- **Doses never come from the model.** They're shown as a quote from the guideline, or from a calculator.

**What breaks:** nobody notices that it got worse, because no supplier is watching. So 100 test questions run each night, and somebody reads the result.

**Say it unasked:** this may count as a *medical device*. Lawyers and doctors belong at the table from the first day.

<details><summary>The open model is weaker than the best one from outside. Is that good enough?</summary>

For answering *from given text*, the gap is usually smaller than for free reasoning. I'd test it with 200 real questions, judged by doctors without knowing which model wrote what. If it isn't enough, I'd first improve search, show only quotes for risky topics, and narrow the task.
</details>

<details><summary>How do you help the developers without seeing patient data?</summary>

Invented patients for tests. Error reports contain numbers and no texts. And one trained person in the hospital may look at single cases and describe them.
</details>

## 7. Repair manuals, offline

**The task:** "Technicians repair wind turbines. They photograph a part and ask what to do. Up there, there's no network."

**Ask:** which devices? How old are the manuals? What happens with a wrong answer? *Assume:* 300 turbine types, 60,000 pages, half of them drawings and tables. A tablet with 16 GB. Mistakes can kill.

**Say first:** text search alone fails here. The answer is often *in the drawing*: bolt 7, 320 Nm.

```mermaid
graph TD
    subgraph O["In the office, with network"]
        P["Manual pages as images"] --> D["Model describes drawings, reads tables"]
        D --> C["Expert checks torque values and warnings"]
        C --> PK["Package for each turbine type, signed"]
    end
    PK -->|"evening before, by Wi-Fi"| T["Tablet"]
    subgraph F["On the tower, without network"]
        T --> I["Photo and question"]
        I --> S["Search: part number, text, image"]
        S --> A["Shows the original page, highlighted"]
        A --> SM["Small model explains, and adds nothing"]
    end
    F -.->|"when back: questions, corrections"| O
```

**Decisions**

- **The package decides.** A technician goes to *one* turbine type. That's 200 pages instead of 60,000, so search is easy even on a tablet.
- **Three ways in:** the part number (from the photo, by reading the label), the words, and the similarity of images.
- **The original page is the answer.** The small model only leads there. Torque values come from a checked table.
- **Tables** are stored as rows with their headings: "bolt M36, flange 2, torque 320 Nm".
- **Large models work in the office,** once, with time and review. The tablet needs only a small one.
- **Versions:** the package has an end date, and the app says "this manual is 3 months old".

**Estimate:** 200 pages as images × 0.5 MB = 100 MB, plus a small model with 2 to 4 GB. Fits.

**Evaluate:** is the right *page* among the first three, with photos taken in rain and bad light? Then technicians try it on a real machine.

<details><summary>How do you search images by meaning?</summary>

Two ways. Either a model describes each drawing in words, and we search the text. That's easy to check and to correct. Or a model puts images and texts into the same space, so that the photo finds the drawing directly. I'd start with descriptions and part numbers, and add the second where tests show gaps. See [Advanced patterns](../07-rag/03-advanced-patterns.md).
</details>

<details><summary>The photo shows a part that looks like two others. What does the app do?</summary>

It shows both with the difference, "count the holes: 6 or 8", and doesn't choose. If it stays unclear, the work stops until somebody can be reached by radio. A wrong guess costs more than an hour.
</details>

## 8. A billion passages

**The task:** "Search and answers over all scientific papers and patents. 500 questions per second."

**Ask:** how good does the search have to be? How fresh? *Assume:* 1 billion passages with 300 tokens. New ones daily. Search in 200 ms. Everything is public, so no rights.

**Estimate**

```text
vectors, full:     1 billion × 1,024 × 4 bytes = 4.1 TB
1 byte per number:                               1.0 TB
1 bit per number:  1 billion × 128 bytes       = 128 GB   ← fits into memory
embedding, once:   300 billion tokens × $0.02 per million = $6,000
          but at 10 million tokens a minute:     30,000 minutes ≈ 21 days
answers:           500 × 4,000 tokens in       = 2 million tokens per second
```

*What it says, and this is the surprise:* embedding is cheap in money and expensive in *time*. And answers cost far more than the search. At $1 per million tokens, reading alone costs $2 a second, or $173,000 a day.

```mermaid
graph TD
    Q["Question"] --> C{"Asked before?"}
    C -->|"yes"| Z["Saved answer"]
    C -->|"no"| B["Broker: sends it to all parts"]
    B --> P1["Part 1: 1-bit vectors in memory"]
    B --> P2["Part 2"]
    B --> P3["Part 20"]
    B --> K["Keyword search, also in parts"]
    P1 --> M["Merge: best 1,000"]
    P2 --> M
    P3 --> M
    K --> M
    M --> F["Full vectors from disk: best 100"]
    F --> RR["Reranker: best 8"]
    RR --> L["Answer, only if asked for"]
```

**Decisions**

- **Coarse, then fine.** 1 bit per number finds 1,000 candidates in memory. Their full vectors come from fast disks. Then the reranker.
- **20 parts, three copies each.** Each question goes to *all* parts, so the slowest one decides. Send a second request to a copy if one doesn't answer in 50 ms. If a part is missing, answer without it and say so.
- **Show results first, and answer only on request.** That saves most of the $173,000. Plus a cache, and a small model for simple questions.
- **New papers** go into a small, fresh part that's searched too, and is merged at night.
- **Changing the embedding model is a project.** 21 days of work, and twice the storage. So try it first with 1%, choose a model you can run yourself, and negotiate the limit. With your own GPUs, it's a question of how many.
- **Citations:** prefer papers that others cite, and mark withdrawn ones.

**Evaluate:** nobody can look through a billion passages. So use known pairs, such as a review article and the papers it cites. And compare the fast search with an exact one, for 1,000 questions, offline.

<details><summary>Recall against the exact search falls from 95% to 88% after growth. What do you do?</summary>

First look where it's lost: in the 1-bit step, in a single part, or in the merging. If it's the first step, take 2,000 candidates instead of 1,000, which costs some milliseconds. If one part is worse, its index is old or overloaded, so build it again. More accuracy everywhere is the most expensive answer, so it comes last.
</details>

<details><summary>Could you divide by topic instead of asking all parts?</summary>

Yes, then each question goes to a few parts only, and costs less. But topics overlap, popular ones get overloaded, and a wrong choice loses the right paper completely. I'd start with an even distribution, and test topics as a second step, with the lost recall measured.
</details>

## Eight designs, one table

| # | Most important decision |
| --- | --- |
| 1. Shops, pgvector | Exact search for small customers |
| 2. Supply chain, graph | Tables first, and show the path |
| 3. Employees, Foundry | Ask live or index, depending on rights |
| 4. Claims, AWS | Two storage levels |
| 5. News | Blocking list when answering, time in the score |
| 6. Hospital | A model that fits twice |
| 7. Turbines | The original page is the answer |
| 8. A billion | Coarse in memory, fine from disk |

How to buy the model's capacity for each of the eight: [LLM deployment models](../06-using-llms/16-llm-deployment-models.md#for-the-eight-rag-designs).

**What's the same in all:** who may see what, how fresh, what happens if nothing is found, how you notice that it's getting worse, and what the user sees when a part fails. If you run out of ideas in an interview, go through these five.

## Key points

- Find the assumption of ordinary RAG that doesn't hold here: fresh enough, model available, text, small.
- Calculate time and not only money. 21 days can decide a design.
- Where mistakes are dangerous, show the source, and let the model only lead there.

---

**Now design one of your own.** · [Interview prep](../INTERVIEW-PREP.md) · [Section overview](README.md) · [Home](../README.md)
