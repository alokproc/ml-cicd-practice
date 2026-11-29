"""Small utilities for slice-based model evaluation (Udacity nd0821, Course 4 CI/CD practice)."""
from collections import defaultdict


def f1_score(y_true, y_pred, positive=1):
    """Return the F1 score for the positive class (0.0 when undefined)."""
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == positive and p == positive)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t != positive and p == positive)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == positive and p != positive)
    if tp == 0:
        return 0.0
    precision = tp / (tp + fp)
    recall = tp / (tp + fn)
    return 2 * precision * recall / (precision + recall)


def slice_f1(groups, y_true, y_pred, positive=1):
    """Return {group: F1} computed separately on each slice of the data."""
    buckets = defaultdict(lambda: ([], []))
    for g, t, p in zip(groups, y_true, y_pred):
        buckets[g][0].append(t)
        buckets[g][1].append(p)
    return {g: f1_score(t, p, positive) for g, (t, p) in buckets.items()}
