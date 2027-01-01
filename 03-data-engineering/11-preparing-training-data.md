# Preparing training data

> **In one line:** Good training data is clean, varied, legal, labeled consistently, and never mixed with the test.

This applies to classic models and to [fine-tuning](../06-using-llms/05-how-to-fine-tune.md) an LLM. Training a large model from nothing uses the same steps on a scale few teams ever need.

## An analogy: cooking stock

Everything you put in the pot ends up in the soup, and you can't take it out afterward. One rotten onion spoils the lot. So you wash and sort *before* you cook.

**Where the analogy breaks:** you can taste soup at once. A model's bad habits may take months to show.

## The pipeline

```mermaid
graph LR
    A["Collect, with permission"] --> B["Clean and filter"]
    B --> C["Remove duplicates"]
    C --> D["Label"]
    D --> E["Split"]
    E --> F["Version and describe"]
    F --> G["Train"]
    G -->|"look at the mistakes"| A
```

### 1. Collect

- Write down for each source: where it's from, what license or consent covers it, and what you may do with it.
- "It's on the internet" isn't permission.
- Ask who's missing. A speech model trained on young city dwellers fails their grandparents.

### 2. Clean and filter

| Problem | Example | Fix |
| --- | --- | --- |
| Junk | Menus, cookie banners, empty answers | Rules, or a small quality classifier |
| Personal data | Names, phone numbers | Detect and mask, or drop |
| Wrong language or format | | Detect and filter |
| Harmful content | | Filter, and keep a record of what was removed |
| Broken text | `donâ€™t` | Repair the character encoding |

Count what each filter removes. A filter that drops 40% may be throwing away one dialect, or one customer group.

### 3. Remove duplicates

Repeated examples teach a model to recite, and if a copy lands in the test set, your score is a lie.

- **Exact copies:** compare fingerprints.
- **Near copies:** methods such as **MinHash** find texts that share most of their phrases.
- **Same meaning, different words:** compare embeddings.

### 4. Label

- Write the guide first, with examples of the hard cases.
- Have two people label the same 100 items. Where they disagree, fix the *guide*, and not the people.
- Mix in items whose answer you know, to check quality over time.
- An LLM can suggest labels, and people correct them. Watch that they don't just click "accept".
- Tools: [Label Studio](https://github.com/HumanSignal/label-studio) and [Argilla](https://github.com/argilla-io/argilla).

Fifty examples of the rare, difficult case often help more than five thousand easy ones.

### 5. Split without leaking

| If the data has | Split by | Otherwise |
| --- | --- | --- |
| Several rows per customer | Customer | The model recognizes the person |
| Dates | Time: train on the past, test on the future | It knows what hasn't happened yet |
| Near copies | Groups of copies | It has seen the answer |
| Long documents cut in pieces | Document | The next paragraph gives it away |

Random splitting, the default in most tutorials, is wrong in all four cases.

For LLMs, also check that your test questions aren't in the training data, which is called **contamination**.

### 6. Version and describe

Never overwrite a dataset. Give it a version, and record which one trained which model, with [DVC](https://github.com/iterative/dvc), [lakeFS](https://github.com/treeverse/lakeFS) or a table format's snapshots.

Then write a one-page **data card**:

```text
Name and version:   support-replies v3
What it is:         4,200 customer messages with an ideal reply
Collected:          January to June 2026, with consent, from our help desk
Changed:            names masked, 310 near copies removed
Labeled by:         two support leads; they agreed on 91%
Good for:           tone and structure of replies
Not for:            prices or policies, which are out of date
Known gaps:         few messages in Spanish, none about returns
Owner and license:  support team, internal use only
```

It takes half an hour, and answers every question you'll be asked in a year.

## Made-up data

[Synthetic data](09-data-for-ai.md) fills gaps, such as rare failures. Some rules:

- Generate for a *named* gap, and not just for quantity.
- Keep it marked as synthetic forever.
- Filter hard. Expect to throw away a good part.
- **Never test on it alone.** The test set must be real.
- If a commercial model wrote it, check that its terms allow this use.

## When someone asks to be forgotten

A person may have the right to have their data deleted. Taking a row out of a table is easy. Taking it out of a trained model isn't: usually you train again without it. So keep personal data *out* of training sets, and keep [lineage](06-quality-lineage-and-governance.md), so you can answer "was it used?"

## How much is enough?

Draw a **learning curve**: train on 25%, 50% and 100% of your data, and plot the score.

- Still climbing? More data helps.
- Flat? More of the *same* won't. Look for different examples, better labels, or another approach.

## Key points

- Record permission and origin from the first day.
- Remove near copies, then split by person, time or document.
- A version number and a one-page data card save you later.

---

**Next:** [Watching data that feeds AI](12-watching-data-for-ai.md) · [Section overview](README.md) · [Home](../README.md)
