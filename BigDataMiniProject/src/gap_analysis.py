# src/gap_analysis.py

import pandas as pd
from collections import Counter
from functools import reduce
from itertools import groupby

# -------------------------------
# 🧠 Simulated MapReduce Functions
# -------------------------------

def map_function(skill_list):
    """Map step — emits (skill, 1) for each skill."""
    mapped = []
    for skills in skill_list:
        if isinstance(skills, list):
            for skill in skills:
                mapped.append((skill.lower(), 1))
    return mapped


def shuffle_sort(mapped_data):
    """Shuffle step — groups mapped results by key (skill)."""
    mapped_data.sort(key=lambda x: x[0])
    grouped = {key: [v for _, v in group] for key, group in groupby(mapped_data, key=lambda x: x[0])}
    return grouped


def reduce_function(grouped_data):
    """Reduce step — sums counts for each skill."""
    reduced = {skill: sum(values) for skill, values in grouped_data.items()}
    return reduced


def mapreduce_skill_count(df, column_name="extracted_skills"):
    """
    Complete MapReduce pipeline to count skill frequency.
    """
    # Map
    mapped = map_function(df[column_name])

    # Shuffle & Sort
    grouped = shuffle_sort(mapped)

    # Reduce
    reduced = reduce_function(grouped)

    print("🧮 MapReduce skill counting complete.")
    return Counter(reduced)

# -------------------------------
# Existing Analysis Functions
# -------------------------------

def compute_skill_gap(course_skills: Counter, job_skills: Counter, top_n: int = 20):
    """
    Compares course skill frequency vs job skill frequency.
    Returns DataFrame of skill gaps.
    """
    all_skills = set(course_skills.keys()).union(job_skills.keys())

    data = []
    for skill in all_skills:
        course_freq = course_skills.get(skill, 0)
        job_freq = job_skills.get(skill, 0)
        gap = job_freq - course_freq
        data.append((skill, course_freq, job_freq, gap))

    df_gap = pd.DataFrame(data, columns=["skill", "course_count", "job_count", "gap"])
    df_gap = df_gap.sort_values(by="gap", ascending=False).head(top_n)

    print("📉 Skill gap analysis complete.")
    return df_gap


if __name__ == "__main__":
    from preprocessing import load_course_data, preprocess_courses
    from skill_extraction import extract_skills_from_df

    # Load and preprocess course data
    course_path = r"C:\Users\Thoufeeq roshan\Desktop\Recstuffs\V\Big Data Architecture\BigDataMiniProject\data\coursea_data.csv"
    df_courses = load_course_data(course_path)
    df_courses = preprocess_courses(df_courses)
    df_courses = extract_skills_from_df(df_courses)

    # 🧮 Use Python-based MapReduce to count skills
    course_skills = mapreduce_skill_count(df_courses)

    # Simulated job skills (replace with real job data later)
    job_data = {
        "python": 200, "machine learning": 180, "data science": 150,
        "sql": 130, "excel": 100, "cloud computing": 90,
        "aws": 70, "azure": 65, "power bi": 55, "tableau": 50
    }

    job_skills = Counter(job_data)

    df_gap = compute_skill_gap(course_skills, job_skills)
    print(df_gap)
