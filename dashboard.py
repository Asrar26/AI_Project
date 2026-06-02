import pandas as pd
import plotly.express as px

# Load data
df = pd.read_excel("data.xlsx")

df["GPA"] = pd.to_numeric(df["GPA"], errors="coerce")

print("Total Students:", len(df))
print("Average GPA:", round(df["GPA"].mean(), 2))

# Basic Statistics
print("Total Students:", len(df))
print("Average GPA:", round(df["GPA"].mean(), 2))

# Students by Major
major_count = df["Major"].value_counts().reset_index()
major_count.columns = ["Major", "Count"]

fig1 = px.bar(
    major_count,
    x="Major",
    y="Count",
    title="Students by Major"
)

fig1.show()

# Students by City
fig2 = px.pie(
    df,
    names="City",
    title="Students by City"
)

fig2.show()

# Student Status
status_count = df["Status"].value_counts().reset_index()
status_count.columns = ["Status", "Count"]

fig3 = px.bar(
    status_count,
    x="Status",
    y="Count",
    title="Student Status Distribution"
)

fig3.show()