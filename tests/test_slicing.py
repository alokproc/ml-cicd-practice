import pytest

from slicing import f1_score, slice_f1


def test_f1_perfect():
    assert f1_score([1, 0, 1], [1, 0, 1]) == 1.0


def test_f1_no_true_positives():
    assert f1_score([1, 1, 0], [0, 0, 0]) == 0.0


def test_f1_known_value():
    # tp=1, fp=1, fn=1 -> precision=recall=0.5 -> F1=0.5
    assert f1_score([1, 1, 0], [1, 0, 1]) == pytest.approx(0.5)


def test_slice_f1_finds_weak_slice():
    groups = ["small", "small", "large", "large"]
    y_true = [1, 0, 1, 1]
    y_pred = [1, 0, 0, 0]
    scores = slice_f1(groups, y_true, y_pred)
    assert scores["small"] == 1.0
    assert scores["large"] == 0.0
