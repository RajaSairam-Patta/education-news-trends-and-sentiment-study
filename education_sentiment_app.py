# ----------------------------------------------------------
# STREAMLIT DASHBOARD FOR EDUCATION SENTIMENT ANALYSIS
# ----------------------------------------------------------
# Displays the CSV results produced by analysis script:
#   ✔ Metrics
#   ✔ Line chart
#   ✔ Pie chart
#   ✔ Top positive & negative headlines
# ----------------------------------------------------------

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Education News Sentiment", layout="wide")
st.title("Education News Trend & Sentiment Dashboard")
st.write("View trends and sentiment patterns in recent education-related news.")

# ----------------------------------------------------------
# Load CSV data
# ----------------------------------------------------------
try:
    df = pd.read_csv("education_news_analysis.csv")
except FileNotFoundError:
    st.error("'education_news_analysis.csv' not found. Run the main script first.")
    st.stop()

df['date'] = pd.to_datetime(df['publishedAt']).dt.date

# ----------------------------------------------------------
# Metrics
# ----------------------------------------------------------
total_articles = len(df)
avg_sentiment = round(df['sentiment'].mean(), 3)
positive_count = (df['sentiment_label'] == "Positive").sum()
neutral_count = (df['sentiment_label'] == "Neutral").sum()
negative_count = (df['sentiment_label'] == "Negative").sum()

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total Articles", total_articles)
col2.metric("Positive", positive_count)
col3.metric("Neutral", neutral_count)
col4.metric("Negative", negative_count)
col5.metric("Avg Sentiment", avg_sentiment)

# ----------------------------------------------------------
# Sentiment Trend Graph
# ----------------------------------------------------------
st.subheader("Sentiment Trend Over Time")
daily_sentiment = df.groupby('date')['sentiment'].mean().reset_index()

fig, ax = plt.subplots(figsize=(10, 4))
sns.lineplot(data=daily_sentiment, x='date', y='sentiment', marker='o', ax=ax)
ax.set_title("Education News Sentiment Over Time")
ax.set_xlabel("Date")
ax.set_ylabel("Average Sentiment")
plt.xticks(rotation=45)
st.pyplot(fig)

# ----------------------------------------------------------
# Pie Chart
# ----------------------------------------------------------
st.subheader("Sentiment Distribution")

fig2, ax2 = plt.subplots(figsize=(5, 3))
sentiment_counts = df['sentiment_label'].value_counts()
ax2.pie(sentiment_counts, labels=sentiment_counts.index, autopct='%1.1f%%', startangle=140)
ax2.axis('equal')
st.pyplot(fig2)

# ----------------------------------------------------------
# Highlighted Articles
# ----------------------------------------------------------
st.subheader("Highlighted Headlines")

most_pos = df.loc[df['sentiment'].idxmax()]
most_neg = df.loc[df['sentiment'].idxmin()]

st.markdown("### Most Positive Headline")
st.write(f"**Title:** {most_pos['title']}")
st.write(f"**Source:** {most_pos['source']}")
st.write(f"[Read Article]({most_pos['url']})")

st.markdown("### Most Negative Headline")
st.write(f"**Title:** {most_neg['title']}")
st.write(f"**Source:** {most_neg['source']}")
st.write(f"[Read Article]({most_neg['url']})")

# ----------------------------------------------------------
# Full Data Table
# ----------------------------------------------------------
st.subheader("Full Article Sentiment Data")
st.dataframe(df[['date', 'source', 'title', 'sentiment_label', 'sentiment', 'url']])

st.markdown("---")
st.markdown("<center>Education News Sentiment Dashboard</center>", unsafe_allow_html=True)
