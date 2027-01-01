"""Measuring a classifier: thresholds, ROC AUC, PR AUC and calibration.

A fraud model gives each transaction a score from 0 to 1. The same scores can
look good or bad depending on where you draw the line and what you measure.

Run: python examples/08_classifier_metrics.py
"""
# (model score, really fraud?) for 20 transactions, 4 of them fraud
RESULTS = [
    (0.95, 1), (0.90, 1), (0.80, 0), (0.70, 1), (0.60, 0),
    (0.50, 0), (0.40, 1), (0.35, 0), (0.30, 0), (0.25, 0),
    (0.20, 0), (0.18, 0), (0.15, 0), (0.12, 0), (0.10, 0),
    (0.08, 0), (0.06, 0), (0.05, 0), (0.03, 0), (0.01, 0),
]


def at_threshold(results, threshold):
    tp = sum(1 for score, fraud in results if score >= threshold and fraud)
    fp = sum(1 for score, fraud in results if score >= threshold and not fraud)
    fn = sum(1 for score, fraud in results if score < threshold and fraud)
    tn = len(results) - tp - fp - fn
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn)
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return (tp + tn) / len(results), precision, recall, f1


def roc_auc(results):
    """The chance that a random fraud case scores above a random normal one."""
    frauds = [s for s, fraud in results if fraud]
    normals = [s for s, fraud in results if not fraud]
    wins = sum((f > n) + 0.5 * (f == n) for f in frauds for n in normals)
    return wins / (len(frauds) * len(normals))


def average_precision(results):
    """Area under the precision-recall curve: precision at each fraud found."""
    found, total = 0, 0.0
    for rank, (_, fraud) in enumerate(sorted(results, reverse=True), start=1):
        if fraud:
            found += 1
            total += found / rank
    return total / found


def brier(results):
    """Average squared gap between the score and what happened. Lower is better."""
    return sum((score - fraud) ** 2 for score, fraud in results) / len(results)


if __name__ == "__main__":
    print("threshold  accuracy  precision  recall    F1")
    for threshold in (0.3, 0.5, 0.65, 0.9, 1.0):
        a, p, r, f = at_threshold(RESULTS, threshold)
        print(f"{threshold:>9}  {a:>8.0%}  {p:>9.0%}  {r:>6.0%}  {f:>4.2f}")
    base_rate = sum(fraud for _, fraud in RESULTS) / len(RESULTS)
    print(f"ROC AUC {roc_auc(RESULTS):.2f}  (random guessing: 0.50)")
    print(f"PR AUC  {average_precision(RESULTS):.2f}  (random guessing: about {base_rate:.2f})")
    print(f"Brier   {brier(RESULTS):.3f}  (always saying {base_rate:.2f}: {brier([(base_rate, y) for _, y in RESULTS]):.3f})")
