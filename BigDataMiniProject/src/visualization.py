# src/visualization.py

import matplotlib.pyplot as plt
import pandas as pd

def plot_skill_gap(df_gap: pd.DataFrame, save_path: str = None):
    """
    Plots a bar chart for top skill gaps.
    """
    plt.figure(figsize=(10, 6))
    plt.barh(df_gap["skill"], df_gap["gap"])
    plt.xlabel("Job Demand - Course Supply")
    plt.ylabel("Skill")
    plt.title("Top Skill Gaps Between Job Market and Courses")
    plt.gca().invert_yaxis()  # Highest gap on top
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path)
        print(f"📊 Chart saved to: {save_path}")
    else:
        plt.show()


if __name__ == "__main__":
    from gap_analysis import compute_skill_gap, summarize_skills
    from skill_extraction import extract_skills_from_df
    from preprocessing import load_course_data, preprocess_courses
    from collections import Counter

    # Load course data
    course_path = r"C:\Users\Thoufeeq roshan\Desktop\BigDataMiniProject\data\coursea_data.csv"
    df_courses = load_course_data(course_path)
    df_courses = preprocess_courses(df_courses)
    df_courses = extract_skills_from_df(df_courses)

    # Example job data (to be replaced with actual job dataset)
    job_data = {
        "python": 200, "machine learning": 180, "data science": 150,
        "sql": 130, "excel": 100, "cloud computing": 90,
        "aws": 70, "azure": 65, "power bi": 55, "tableau": 50
    }

    course_skills = summarize_skills(df_courses)
    job_skills = Counter(job_data)

    df_gap = compute_skill_gap(course_skills, job_skills)
    plot_skill_gap(df_gap)
