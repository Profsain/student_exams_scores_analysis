import matplotlib.pyplot as plt
import numpy as np

def plot_score_distribution(scores: np.ndarray, subject_names=None):
    """
    Plot histograms for each subject.

    Args:
        scores (np.ndarray): Student score matrix
        subject_names (list): Optional subject labels
    """
    if subject_names is None:
        subject_names = [f"Subject {i+1}" for i in range(scores.shape[1])]

    plt.figure(figsize=(10, 5))
    for i, subject in enumerate(subject_names):
        plt.hist(scores[:, i], bins=10, alpha=0.6, label=subject)

    plt.title("Student Score Distribution")
    plt.xlabel("Score")
    plt.ylabel("Frequency")
    plt.legend()
    plt.tight_layout()
    plt.show()
def plot_student_averages(averages: np.ndarray):
    """
    Plot a histogram of student average scores.

    Args:
        averages (np.ndarray): Student average scores
    """
    plt.figure(figsize=(6, 4))
    plt.hist(averages, bins=10, alpha=0.6)
    plt.title("Student Average Scores")
    plt.xlabel("Average Score")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.show()  