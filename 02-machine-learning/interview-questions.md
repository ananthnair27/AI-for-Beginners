# Interview questions: Machine learning

Expect these for almost any AI role, including ones that only use LLMs.

Say your answer out loud before you open each one. These are short model answers, so add an example of your own.

## Basics

<details><summary>How does a model learn?</summary>

It makes a prediction, a loss function measures how wrong it was, the gradient shows which direction reduces the loss, and the parameters take a small step that way. Repeat many times. That's gradient descent.

*Read more:* [How a model learns](01-how-a-model-learns.md)
</details>

<details><summary>What is the difference between supervised, unsupervised, self-supervised and reinforcement learning?</summary>

It's where the right answer comes from. Supervised: labels, usually from people. Unsupervised: there is none, and the model looks for structure. Self-supervised: the data itself, such as predicting a hidden word. Reinforcement: rewards for good actions.

*Read more:* [Types of learning](02-types-of-learning.md)
</details>

<details><summary>What is overfitting, and how do you fix it?</summary>

The model memorizes its training data instead of the pattern, so it does well there and badly on new data. Remedies: more or more varied data, a simpler model, regularization, and stopping the training earlier. Underfitting is the opposite: poor results on both.

*Read more:* [Is the model any good?](04-evaluating-models.md)
</details>

<details><summary>Why split data into training, validation and test sets?</summary>

You learn from the first, make choices with the second, and use the third once for an honest final score. If you choose using the test set, its score becomes too optimistic.

*Read more:* [From data to a working model](03-from-data-to-model.md)
</details>

## Going deeper

<details><summary>Of 1,000 emails, 100 are spam. Your filter flags 120, and 90 of those really are spam. Give the precision, recall and F1.</summary>

Precision is 90 ÷ 120 = 0.75. Recall is 90 ÷ 100 = 0.90. F1 is 2 × 0.75 × 0.90 ÷ (0.75 + 0.90), about 0.82. Then say what it means: 30 good emails were wrongly flagged, which may matter more than the 10 spam messages that got through.

*Read more:* [Is the model any good?](04-evaluating-models.md)
</details>

<details><summary>When do you care more about recall than precision?</summary>

When missing a case is worse than a false alarm, as in screening for a disease. Precision matters more when false alarms are costly, as in blocking someone's bank card. You move between them by changing the threshold.

*Read more:* [Is the model any good?](04-evaluating-models.md)
</details>

<details><summary>What does ROC AUC mean in plain words, and when does it mislead?</summary>

It's the chance that the model scores a random positive case above a random negative one. With very rare positives it can look good while most alerts are false, so look at precision and recall too.

*Read more:* [Metrics in depth](05-metrics-in-depth.md)
</details>

<details><summary>What is data leakage? Give an example.</summary>

Training with information you won't have in real use. Example: predicting whether a patient is ill with a feature that records the treatment they got afterwards. The warning sign is a score that seems too good.

*Read more:* [From data to a working model](03-from-data-to-model.md)
</details>

<details><summary>What is calibration?</summary>

Whether stated confidence matches reality. Of all the cases scored at 80%, about 80% should turn out positive. It matters whenever a person or a rule acts on the number itself.

*Read more:* [Metrics in depth](05-metrics-in-depth.md)
</details>

<details><summary>Who does what when a model is retrained every month?</summary>

The developer or data scientist owns the training code, the metric and the score to beat. The platform engineer owns the pipeline that repeats it: the schedule, the machines, the registry, the canary release and the way back.

*Read more:* [Two viewpoints](two-viewpoints.md)
</details>

## Scenarios

<details><summary>Your model was accurate at launch and has been getting worse for three months. What do you do?</summary>

First check that the input data is still arriving correctly, since a broken pipeline is common. Then compare recent inputs and results with the training data to look for drift. Retrain on recent data, test it against the current model, and release in steps. **A strong answer** adds monitoring, so that next time you hear it from an alert and not from a customer.

*Read more:* [From data to a working model](03-from-data-to-model.md)
</details>

<details><summary>Model B beats model A by 0.5% offline. Do you ship it?</summary>

Not on that alone. Is the difference larger than chance? Does B do worse for any group of users? What about speed and cost? If it still looks good, try it on a small share of traffic with an A/B test and a way back.

*Read more:* [Comparing models fairly](06-comparing-models-fairly.md)
</details>

<details><summary>How would you build a fraud detector when one in a thousand payments is fraud?</summary>

Don't use accuracy, because always saying "not fraud" scores 99.9%. Use precision, recall and the money involved. Split the data by time so you never train on the future, handle the imbalance with class weights or sampling, set the threshold by the cost of each kind of mistake, and send uncertain cases to people.

*Read more:* [Metrics in depth](05-metrics-in-depth.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
