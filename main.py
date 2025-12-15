import src.scores_analysis as sa
from student_scores import scores

# print("Scores data loaded from student_scores.py", scores)


def main():    # Calculate subject means
    means = sa.subject_means(scores)
    print("Subject Means:", means)

    # Calculate student averages
    averages = sa.student_averages(scores)
    print("Student Averages:", averages)

    # Normalize scores
    normalized = sa.normalize_scores(scores)
    print("Normalized Scores:\n", normalized)

    # Detect outliers
    outliers = sa.detect_outliers(scores)
    print("Outliers Detected:\n", outliers)


if __name__ == "__main__":
    main()