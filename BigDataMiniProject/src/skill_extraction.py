# src/skill_extraction.py

import pandas as pd
import re

# Example skill list (you can expand this)
SKILL_LIST = [
    "python", "machine learning", "data science", "deep learning",
    "statistics", "excel", "sql", "power bi", "tableau",
    "r", "java", "c++", "javascript", "html", "css",
    "nlp", "artificial intelligence", "data analysis", "cloud computing",
    "aws", "azure", "google cloud", "linux", "git"
]

def extract_skills_from_text(text: str, skills=SKILL_LIST):
    """
    Finds which skills appear in a given text using keyword matching.
    """
    found_skills = []
    text = text.lower()
    for skill in skills:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        if re.search(pattern, text):
            found_skills.append(skill)
    return found_skills


def extract_skills_from_df(df: pd.DataFrame) -> pd.DataFrame:
    """
    Extracts skills for each course row in the DataFrame.
    """
    text_cols = [col for col in df.columns if 'title' in col.lower() or 'desc' in col.lower()]

    df["extracted_skills"] = df[text_cols].astype(str).agg(' '.join, axis=1).apply(extract_skills_from_text)
    print("🧠 Skill extraction complete.")
    return df


if __name__ == "__main__":
    from preprocessing import load_course_data, preprocess_courses

    path = r"C:\Users\Thoufeeq roshan\Desktop\BigDataMiniProject\data\coursea_data.csv"
    df = load_course_data(path)
    df = preprocess_courses(df)
    df = extract_skills_from_df(df)

    print(df[["extracted_skills"]].head())
