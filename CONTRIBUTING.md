# Adding to this repository

Corrections, clearer wording and new lessons are all welcome.

## Where does it go?

| You have... | Do this |
| --- | --- |
| A correction or a newer fact | Edit the lesson, and update its *Checked* date if it has one |
| A new term | Add it to [GLOSSARY.md](GLOSSARY.md), in alphabetical order |
| An interview question | Add it to that section's `interview-questions.md`, with a short answer and a link to the lesson |
| A mistake that is easy to make and hard to see | Add it to that section's `gotchas.md`: what it is, what you notice, and what to do |
| Advice on building or running something | Add it to that section's `two-viewpoints.md`, in the developer's or the platform engineer's column |
| A good link | Add it to [RESOURCES.md](RESOURCES.md) with one line on why it's worth the time |
| A new idea that fits an existing lesson | Add a short heading there |
| A new idea that needs its own page | Write a new lesson |
| News, such as a model release or a merger | Update [AI-RIGHT-NOW.md](AI-RIGHT-NOW.md), and only change a lesson if the idea itself changed |

Put new material in the earliest section where the reader knows enough to follow it.

## Writing a new lesson

1. Copy [templates/lesson.md](templates/lesson.md) into the right section. Give it the next number.
2. Write it using only ideas from earlier lessons, or explain new ones as they come up.
3. Link it from the section's `README.md` and from the main [README](README.md).
4. Point the previous lesson's **Next** link at it.
5. Add its new terms to the glossary, and a line to [WHATS-NEW.md](WHATS-NEW.md).

## Style

- Write for a smart friend who doesn't work in tech.
- Explain a term the first time it appears.
- One everyday analogy per big idea. Say where it breaks.
- Short sentences, and tables for comparisons.
- Mark anything that will date with **Changing quickly**, and write when you checked it.
- Link to the original source for numbers and claims about products or laws.
- Explain in your own words. Don't copy text, slides or images from elsewhere.

## Examples

Code in `examples/` should run with plain Python, no packages and no API keys. Any output shown in a lesson should be copied from a real run.
