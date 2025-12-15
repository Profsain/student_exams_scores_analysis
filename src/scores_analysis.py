import numpy as np

def subject_means(scores: np.ndarray) -> np.ndarray:
    """
    Compute the mean score for each subject.

    Args:
        scores (np.ndarray): 2D array of shape (students, subjects)

    Returns:
        np.ndarray: Mean score per subject
    """
    return scores.mean(axis=0)


def student_averages(scores: np.ndarray) -> np.ndarray:
    """
    Compute the average score for each student.

    Args:
        scores (np.ndarray): 2D array of shape (students, subjects)

    Returns:
        np.ndarray: Average score per student
    """
    return scores.mean(axis=1)


def normalize_scores(scores: np.ndarray) -> np.ndarray:
    """
    Normalize scores using Min-Max scaling.

    Formula:
        (x - min) / (max - min)

    Args:
        scores (np.ndarray): Raw score matrix

    Returns:
        np.ndarray: Normalized score matrix (0–1)
    """
    min_vals = scores.min(axis=0)
    max_vals = scores.max(axis=0)
    return (scores - min_vals) / (max_vals - min_vals)


def detect_outliers(scores: np.ndarray, threshold: float = 2.0) -> np.ndarray:
    """
    Detect outliers using Z-score method.

    Args:
        scores (np.ndarray): Score matrix
        threshold (float): Z-score threshold

    Returns:
        np.ndarray: Boolean mask of outliers
    """
    mean = scores.mean(axis=0)
    std = scores.std(axis=0)
    z_scores = (scores - mean) / std
    return np.abs(z_scores) > threshold
