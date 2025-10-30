# src/data_preprocessing.py

import pandas as pd
import re

def load_course_data(path: str) -> pd.DataFrame:
    """
    Loads the course dataset from CSV.
    """
    df = pd.read_csv(path)
    print(f"✅ Loaded dataset with {len(df)} rows and {len(df.columns)} columns.")
    return df


def clean_text(text: str) -> str:
    """
    Cleans and normalizes text: removes punctuation, converts to lowercase.
    """
    if pd.isna(text):
        return ""
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def preprocess_courses(df: pd.DataFrame) -> pd.DataFrame:
    """
    Applies text cleaning and keeps only relevant columns.
    """
    # Adjust these column names to match your dataset
    text_cols = [col for col in df.columns if 'title' in col.lower() or 'desc' in col.lower()]
    df = df[text_cols].copy()

    for col in text_cols:
        df[col] = df[col].astype(str).apply(clean_text)

    print("🧹 Text cleaning complete.")
    return df


if __name__ == "__main__":
    # Example usage
    path = r"C:\Users\Thoufeeq roshan\Desktop\BigDataMiniProject\data\coursea_data.csv"
    df = load_course_data(path)
    df = preprocess_courses(df)
    print(df.head())
