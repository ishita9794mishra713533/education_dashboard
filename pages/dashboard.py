import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
import plotly.express as px  # for Sunburst chart

# ---------- Safe CSV Loader ----------
def load_csv_safely(path):
    try:
        df = pd.read_csv(path, encoding="utf-8")  # try UTF-8
    except UnicodeDecodeError:
        df = pd.read_csv(path, encoding="latin1")  # fallback to Latin1
    return df

# ---------- Load Data ----------
file_path = r"C:\Users\hp\Desktop\education_dashboard\data\education_in_danger.csv"
df = load_csv_safely(file_path)
df.columns = df.columns.str.strip()  # remove any whitespace in column names

# ---------- Filters ----------
st.sidebar.title("Filter Options")
years = st.sidebar.multiselect("Select Year(s)", sorted(df["Date"].dropna().apply(lambda x: pd.to_datetime(x, errors='coerce').year).dropna().unique()))
countries = st.sidebar.multiselect("Select Country(s)", sorted(df["Country"].dropna().unique()))

# Apply filters
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Year"] = df["Date"].dt.year
if years:
    df = df[df["Year"].isin(years)]
if countries:
    df = df[df["Country"].isin(countries)]

# ---------- Streamlit Dashboard ----------
st.set_page_config(page_title="Education Under Attack", page_icon="🎒", layout="wide")
st.title("🎒 Education Under Attack Dashboard")
st.write("""Explore global incidents affecting education (2020–2025) — attacks on schools, harm to students/teachers, and military use of educational facilities.""")

# ---------- Data Summary ----------
st.write("### Dataset Summary")
st.write(f"Total Records: {df.shape[0]}")
st.write(f"Total Columns: {df.shape[1]}")
st.dataframe(df.head())

# ---------- Graph 1: Incidents by Country ----------
st.write("### 1. Top 10 Countries by Incidents")
st.write("This chart shows which countries have the most reported incidents affecting education.")
fig1, ax1 = plt.subplots()
df["Country"].value_counts().head(10).plot(kind="bar", ax=ax1, color="skyblue")
ax1.set_ylabel("Number of Incidents")
st.pyplot(fig1)

# ---------- Graph 2: Sunburst Chart: Country → Admin 1 → Location ----------
st.write("### 2. Incident Distribution (Sunburst Chart)")
st.write("Sunburst chart showing the hierarchical distribution of incidents: Country → Region → Location.")
if {"Country", "Admin 1", "Location of event"}.issubset(df.columns):
    fig_sun = px.sunburst(df.dropna(subset=["Country","Admin 1","Location of event"]),
                          path=["Country","Admin 1","Location of event"],
                          values=None,
                          color="Country",
                          title="Incidents Hierarchy")
    st.plotly_chart(fig_sun, use_container_width=True)
else:
    st.write("Sunburst chart data not available.")

# ---------- Graph 3: Incidents per Year ----------
st.write("### 3. Incidents per Year")
st.write("Shows how the number of incidents has changed over years.")
fig3, ax3 = plt.subplots()
df["Year"].value_counts().sort_index().plot(kind="line", marker="o", ax=ax3, color="green")
ax3.set_ylabel("Number of Incidents")
st.pyplot(fig3)

# ---------- Graph 4: Latitude Distribution ----------
st.write("### 4. Latitude Distribution")
st.write("Distribution of incidents by latitude.")
fig4, ax4 = plt.subplots()
df["Latitude"].dropna().plot(kind="hist", bins=20, ax=ax4, color="purple")
ax4.set_xlabel("Latitude")
st.pyplot(fig4)

# ---------- Graph 5: Longitude Distribution ----------
st.write("### 5. Longitude Distribution")
st.write("Distribution of incidents by longitude.")
fig5, ax5 = plt.subplots()
df["Longitude"].dropna().plot(kind="hist", bins=20, ax=ax5, color="red")
ax5.set_xlabel("Longitude")
st.pyplot(fig5)

# ---------- Graph 6: Incidents by Region (Admin1) ----------
st.write("### 6. Top 10 Regions by Incidents")
st.write("Highlights regions with the highest number of incidents within countries.")
fig6, ax6 = plt.subplots()
df["Admin 1"].value_counts().head(10).plot(kind="bar", ax=ax6, color="teal")
ax6.set_ylabel("Number of Incidents")
st.pyplot(fig6)

# ---------- Graph 7: Incidents by ISO Code ----------
st.write("### 7. Top 10 ISO Codes by Incidents")
st.write("ISO codes representing countries with the most incidents.")
fig7, ax7 = plt.subplots()
df["Country ISO"].value_counts().head(10).plot(kind="bar", ax=ax7, color="brown")
ax7.set_ylabel("Number of Incidents")
st.pyplot(fig7)

# ---------- Graph 8: Top 10 Location Descriptions ----------
st.write("### 8. Top 10 Location Descriptions")
st.write("Shows the most frequently reported specific locations of incidents.")
fig8, ax8 = plt.subplots()
df["Location of event"].value_counts().head(10).plot(kind="bar", ax=ax8, color="pink")
ax8.set_ylabel("Number of Incidents")
st.pyplot(fig8)

# ---------- Graph 9: Incidents per Month ----------
st.write("### 9. Incidents per Month")
st.write("Shows the distribution of incidents across months.")
df["Month"] = df["Date"].dt.month
fig9, ax9 = plt.subplots()
df["Month"].value_counts().sort_index().plot(kind="line", marker="o", ax=ax9, color="darkblue")
ax9.set_ylabel("Number of Incidents")
ax9.set_xticks(range(1,13))
st.pyplot(fig9)

# ---------- Graph 10: Cumulative Incidents Over Time ----------
st.write("### 10. Cumulative Incidents Over Time")
st.write("Cumulative sum of incidents over time to observe overall trend.")
df_sorted = df.sort_values("Date")
cumulative = df_sorted.groupby("Date").size().cumsum()
fig10, ax10 = plt.subplots()
cumulative.plot(ax=ax10, color="darkgreen")
ax10.set_ylabel("Cumulative Incidents")
st.pyplot(fig10)

# ---------- End of Dashboard ----------
st.write("📌 Dashboard created by: Ishita Mishra")
