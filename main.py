import src.scores_analysis as sa
from student_scores import scores
from src.visualization import plot_score_distribution, plot_student_averages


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

    # Visualizations
    # score subject
    subject_names = ["Math", "Science", "English", "History", "Art", "Physical Education"]
   
    plot_score_distribution(scores, subject_names)
    plot_student_averages(averages)

if __name__ == "__main__":
    main()