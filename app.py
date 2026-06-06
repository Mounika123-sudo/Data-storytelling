import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("IPL_Matches_2008_2022.csv")

st.title("IPL Data Storytelling App")
st.header("Dataset Introduction")

st.write("""
This dataset contains IPL matches from 2008 to 2022.
It includes teams, venues, cities, toss details,
winning teams and player of the match information.
""")
st.header("Exploratory Data Analysis")

st.write("Rows and Columns")
st.write(df.shape)

st.write("Dataset Preview")
st.dataframe(df.head())

st.write("Statistical Summary")
st.write(df.describe())
season_count = df["Season"].value_counts().sort_index()

fig = px.line(
    x=season_count.index,
    y=season_count.values,
    title="Matches Per Season"
)

st.plotly_chart(fig)
win_count = df["WinningTeam"].value_counts().head(10)

fig = px.bar(
    x=win_count.index,
    y=win_count.values,
    title="Top Winning Teams"
)

st.plotly_chart(fig)
fig = px.pie(
    df,
    names="TossDecision",
    title="Toss Decisions"
)

st.plotly_chart(fig)
st.header("Insights and Findings")

st.write("1. Some teams consistently won more matches than others.")

st.write("2. Most captains preferred batting or fielding after winning the toss.")

st.write("3. Certain players won Player of the Match awards many times.")

st.write("4. IPL matches were conducted across multiple cities and venues.")
st.header("Conclusion")

st.write("""
IPL data shows strong team performances,
different toss strategies,
and outstanding individual performances.
""")