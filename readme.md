# 📚 Education News Sentiment Analysis
A Python + Streamlit project that fetches education-related news, analyzes sentiment using VADER, and visualizes trends with clean dashboards.

---

## 🚀 Features
- Fetches latest education news using **NewsAPI**
- Cleans & preprocesses text
- Performs **VADER sentiment analysis**
- Generates:
  - 📈 Sentiment trend line chart
  - 🥧 Sentiment distribution pie chart
  - 🔍 Most positive & negative news
- Streamlit dashboard to explore all articles
- Saves:
  - `education_news_analysis.csv`
  - `sentiment_trend.png`
  - `output.txt` report

---

## 🛠️ Technologies Used
- Python
- Pandas
- Matplotlib
- Seaborn
- NLTK (VADER)
- Streamlit
- NewsAPI

---

## 📥 Installation

### 1️⃣ Clone the repository
    git clone https://github.com/YOUR_USERNAME/education-news-trends-and-sentiment-study.git
    cd education-news-trends-and-sentiment-study

### 2️⃣ Install dependencies
    pip install -r requirements.txt

### 3️⃣ Set your NewsAPI key in education_news_analysis.py line:27
# Create a free key from: https://newsapi.org/
    API_KEY = "YOUR_API_KEY"

### ▶️ Running the Analysis Script
    This fetches articles and creates CSV + reports:
    python education_news_analysis.py

    Output files:
        education_news_analysis.csv
        sentiment_trend.png
        output.txt

### ▶️ Running the Streamlit Dashboard
    streamlit run education_sentiment_app.py


### Dashboard includes:
    Metrics
    Line chart
    Pie chart
    Highlighted best & worst headlines
    Complete dataset viewer

### 📁 File Structure
education-news-sentiment/
│
├── education_news_analysis.py    # Fetch + analyze news
├── education_sentiment_app.py    # Streamlit dashboard
├── README.md
├── requirements.txt# education-news-trends-and-sentiment-study
