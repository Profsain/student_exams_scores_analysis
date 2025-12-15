import numpy as np
from src.student_scores import *

scores = np.array([
    [80, 90, 100],
    [60, 70, 80]
])

def test_subject_means():
    means = subject_means(scores)
    assert means.shape == (3,)
    assert means[0] == 70

def test_student_averages():
    averages = student_averages(scores)
    assert averages.shape == (2,)
    assert averages[1] == 70

def test_normalize_scores():
    normalized = normalize_scores(scores)
    assert normalized.min() == 0
    assert normalized.max() == 1

def test_detect_outliers():
    outliers = detect_outliers(scores, threshold=3)
    assert outliers.shape == scores.shape
    assert not outliers.any()
    return np.abs(z_scores) > threshold
    return outliers

