import streamlit as st
import pandas as pd

st.set_page_config(page_title="Education Under Attack", page_icon="🎒", layout="wide")

st.title("🎒 Education Under Attack Dashboard")
st.image("assets/education_banner.jpg", use_container_width=True)

st.markdown("""
Explore global incidents affecting education (2020–2025) — including attacks on schools, harm to students/teachers, and military use of educational facilities.
""")
import pandas as pd

file_path = r"C:\Users\hp\Desktop\education_dashboard\data\education_in_danger.csv"

# ---------- Safe CSV Loader ----------
def load_csv_safely(path):
    """
    Tries to read CSV with UTF-8 encoding first.
    If it fails, falls back to latin1 encoding.
    """
    try:
        return pd.read_csv(path, encoding="utf-8")
    except UnicodeDecodeError:
        return pd.read_csv(path, encoding="latin1")

# ---------- Load the data ----------
df = load_csv_safely(file_path)

# Optional: clean column names
df.columns = df.columns.str.strip()

print("Data loaded successfully!")
print(df.head())




# Usage:
file_path = r"C:\Users\hp\Desktop\education_dashboard\data\education_in_danger.csv"
df = load_csv_safely(file_path)

print(f"✅ Data loaded successfully: {df.shape[0]} rows, {df.shape[1]} columns")
print(df.head())
