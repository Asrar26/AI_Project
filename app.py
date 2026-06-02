import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

# Load Data
df = pd.read_excel("data.xlsx")

# Convert GPA to numeric if needed
df["GPA"] = pd.to_numeric(df["GPA"], errors="coerce")

# KPIs
total_students = len(df)
average_gpa = round(df["GPA"].mean(), 2)
at_risk = len(df[df["Status"] == "At Risk"])
cities = df["City"].nunique()

# Chart 1 - Students by Major
major_count = df["Major"].value_counts().reset_index()
major_count.columns = ["Major", "Count"]

fig1 = px.bar(
    major_count,
    x="Major",
    y="Count",
    title="Students by Major"
)

# Chart 2 - Students by City
fig2 = px.pie(
    df,
    names="City",
    title="Students by City"
)

# Chart 3 - Student Status Distribution
status_count = df["Status"].value_counts().reset_index()
status_count.columns = ["Status", "Count"]

fig3 = px.bar(
    status_count,
    x="Status",
    y="Count",
    title="Student Status Distribution"
)

# Dash App
app = Dash(__name__)

app.layout = html.Div([

    html.H1(
        "Student Analytics Dashboard",
        style={"textAlign": "center"}
    ),

    html.Hr(),

    html.H2(f"Total Students: {total_students}"),
    html.H2(f"Average GPA: {average_gpa}"),
    html.H2(f"At Risk Students: {at_risk}"),
    html.H2(f"Cities Count: {cities}"),

    dcc.Graph(figure=fig1),

    dcc.Graph(figure=fig2),

    dcc.Graph(figure=fig3)

])

if __name__ == "__main__":
    app.run(debug=True)