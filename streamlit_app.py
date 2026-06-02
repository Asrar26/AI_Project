import streamlit as st
import pandas as pd
import plotly.express as px

# Load Data
df = pd.read_excel("data.xlsx")

# Convert GPA
df["GPA"] = pd.to_numeric(df["GPA"], errors="coerce")

# Page Title
st.title("🎓 Student Performance Analytics Dashboard")

# KPIs
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Students", len(df))

with col2:
    st.metric("Average GPA", round(df["GPA"].mean(), 2))

with col3:
    st.metric("At Risk Students",
              len(df[df["Status"] == "At Risk"]))

with col4:
    st.metric("Cities",
              df["City"].nunique())

## Filtersفلتر
city = st.selectbox(
    "Select City",
    ["All"] + list(df["City"].unique())
)

if city != "All":
    df = df[df["City"] == city]

major = st.selectbox(
    "Select Major",
    ["All"] + list(df["Major"].unique())
)

if major != "All":
    df = df[df["Major"] == major]
#افضل ٥ طلاب 
st.subheader("🏆 Top 5 Students")

top_students = df.sort_values(
    by="GPA",
    ascending=False
).head(5)

st.dataframe(top_students)
#تنزيل البيانات
st.download_button(
    label="📥 Download Data",
    data=df.to_csv(index=False),
    file_name="students.csv",
    mime="text/csv"
)
#GPA Distribution
fig3 = px.histogram(
    df,
    x="GPA",
    title="GPA Distribution"
)

st.plotly_chart(fig3, use_container_width=True)

# Charts
fig1 = px.bar(
    df["Major"].value_counts().reset_index(),
    x="Major",
    y="count",
    title="Students by Major"
)

fig2 = px.pie(
    df,
    names="Status",
    title="Student Status"
)

st.plotly_chart(fig1, use_container_width=True)
st.plotly_chart(fig2, use_container_width=True)

# Data Table
st.subheader("Student Data")
st.dataframe(df)