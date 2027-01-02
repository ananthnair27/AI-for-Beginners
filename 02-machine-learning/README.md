# 2. Machine learning

How a machine learns from examples, and how you tell whether it has learned the right thing. The ideas here, especially loss, gradient descent and overfitting, come back unchanged when we reach giant language models.

**You need:** [section 1](../01-the-big-picture/README.md). School-level math is enough.

## Lessons

1. [How a model learns](01-how-a-model-learns.md)
2. [Types of learning](02-types-of-learning.md)
3. [From data to a working model](03-from-data-to-model.md)
4. [Is the model any good?](04-evaluating-models.md)
5. [Metrics in depth](05-metrics-in-depth.md)
6. [Comparing models fairly](06-comparing-models-fairly.md)
7. [Trees, forests and boosting](07-trees-and-boosting.md): the workhorses for data in tables
8. [Preparing the columns](08-preparing-the-columns.md): feature engineering, rare events, and the peeking trap
9. [A project, start to finish](09-a-project-start-to-finish.md): from a wish to the third month
10. [Recommender systems](10-recommender-systems.md): finding, ranking, and the loop they create
11. [Forecasting: time series](11-time-series-forecasting.md): simple rules first, and testing without peeking
12. [Cause and effect](12-cause-and-effect.md): experiments, and what to do without one
13. [Reinforcement learning](13-reinforcement-learning.md): trying, rewards, and a robot by the cliff

On a first read, you can skip lessons 5 to 8 and come back when you have a model to build. Lesson 9 is a story, and shows how it all comes together.

## Check yourself

<details><summary>What does the loss measure?</summary>

How wrong the model's predictions are. Training is the search for parameters that make the loss small.
</details>

<details><summary>What happens if the learning rate is far too high?</summary>

The steps overshoot the low point. The loss bounces around or grows instead of shrinking.
</details>

<details><summary>A model scores 99% on its training data and 62% on new data. What's wrong?</summary>

It is overfitting. It has memorized the training examples instead of learning a pattern that carries over.
</details>

<details><summary>One in a thousand transactions is fraud. A model says "not fraud" every time. What is its accuracy, and is it useful?</summary>

It is 99.9% accurate and useless. Its recall is zero, because it catches no fraud at all. This is why accuracy alone misleads when one class is rare.
</details>

## What goes wrong?

The [gotchas of this section](gotchas.md): mistakes that are easy to make and hard to see, how you notice them, and what to do.

## How is it built?

[Two viewpoints](two-viewpoints.md) shows how these ideas look to a software developer and to a platform engineer.

## Going to an interview?

Try the [interview questions for this section](interview-questions.md). They go further than the ones above.
