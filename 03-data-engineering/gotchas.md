# Gotchas: Data engineering

> **In one line:** Broken data seldom stops a pipeline. It flows through and arrives as a wrong number.

A *gotcha* is a mistake that is easy to make and hard to see. Each one here has the sign you'd notice, and a way out.

## The one that costs the most: green, and wrong

The job ran, every light is green, and yesterday's file was empty. Or it held half the rows, or prices in cents and not dollars. A pipeline that only checks *whether it ran* says nothing about *what it delivered*.

**Check the data, and not only the job:** number of rows compared with last week, newest date, share of empty values, smallest and largest value, and totals against the source. Stop before publishing if something is off. Old and right beats new and wrong. [Quality, lineage and governance](06-quality-lineage-and-governance.md) shows how.

## Loading

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Running twice doubles the rows** | Sales are twice as high after a repair | Make each step safe to repeat: replace the day, don't append. [ETL and ELT](03-etl-and-elt.md) |
| **Late events** | Yesterday's total changes, or is missing orders | Say how long you wait, and recalculate the last days. [Batch and streaming](04-batch-and-streaming.md) |
| **Delivered more than once** | Counted twice, now and then | Give every event an ID, and remove repeats. [Batch and streaming](04-batch-and-streaming.md) |
| **Deletes never arrive** | Customers who left are still in the lake | Carry deletes as events, and compare the full list regularly. [ETL and ELT](03-etl-and-elt.md) |
| **A column changed its name upstream** | Empty values from Tuesday on | Agree on a contract, and check it on arrival. [Quality, lineage and governance](06-quality-lineage-and-governance.md) |
| **"Changed since" trusts a clock** | Rows saved during the run are skipped for ever | Overlap the windows, and remove repeats. [ETL and ELT](03-etl-and-elt.md) |

## Meaning

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Joins that multiply** | The total is too high, and only sometimes | Know what one row is, and count rows before and after. [Organizing data for questions](05-data-modeling.md) |
| **Local time without a zone** | Sales move to another day, and one day has 23 hours | Store UTC, and keep the zone beside it. [The semantic layer](14-semantic-layer.md) |
| **Today's address for last year's order** | Old reports change | Keep history, with dates. [Organizing data for questions](05-data-modeling.md) |
| **"Revenue" with four meanings** | Two meetings, two numbers | Define it once. [The semantic layer](14-semantic-layer.md) |
| **IDs read as numbers** | 00417 becomes 417, and long IDs lose their last digits | Load them as text. [Quality, lineage and governance](06-quality-lineage-and-governance.md) |
| **Money as a floating-point number** | Totals are off by a cent | Use a decimal type. [Quality, lineage and governance](06-quality-lineage-and-governance.md) |

## For AI

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Nobody complains** | A model takes empty fields and answers anyway | Watch inputs, and not only results. [Watching data that feeds AI](12-watching-data-for-ai.md) |
| **The training table has changed since** | You can't repeat last month's model | Save versions of the data. [Data for AI](09-data-for-ai.md) |
| **Test questions in the training data** | Wonderful scores | Search for overlaps before training. [Preparing training data](11-preparing-training-data.md) |
| **Labelers who disagree** | The model learns the disagreement | Let two people label some cases, and improve the guide. [Preparing training data](11-preparing-training-data.md) |
| **Private data in a copy of a copy** | A deletion request can't be fulfilled | Know the path of the data, and keep fewer copies. [Quality, lineage and governance](06-quality-lineage-and-governance.md) |

## Before you move on, check

- [ ] Every step can run twice without harm.
- [ ] Checks look at the data, and stop the publishing.
- [ ] Each table says what one row is, and in which time zone.
- [ ] Deletes reach every copy, including search indexes.
- [ ] Each important number has one definition and one owner.

Found another one? [Add it](../CONTRIBUTING.md).

---

[All gotchas](../GOTCHAS.md) · [Two viewpoints](two-viewpoints.md) · [Interview questions](interview-questions.md) · [Section overview](README.md) · [Home](../README.md)
