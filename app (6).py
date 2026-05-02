# ==========================================
# AI NEWS CHATBOT PROJECT
# Streamlit Cloud Ready Version
# ==========================================

import streamlit as st
import requests
import google.generativeai as genai
import os

# -----------------------------
# PAGE SETTINGS
# -----------------------------
st.set_page_config(page_title="AI News Chatbot", page_icon="📰")

# -----------------------------
# LOAD API KEYS FROM SECRETS
# -----------------------------
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# -----------------------------
# CHECK API KEYS
# -----------------------------
if not NEWS_API_KEY or not GEMINI_API_KEY:
    st.error("API keys not found. Add NEWS_API_KEY and GEMINI_API_KEY in Streamlit Secrets.")
    st.stop()

# -----------------------------
# CONFIGURE GEMINI
# -----------------------------
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

# -----------------------------
# UI
# -----------------------------
st.title("📰 AI News Chatbot")
st.write("Ask anything about latest news.")

query = st.text_input("Enter your news question:")

# -----------------------------
# GET NEWS FUNCTION
# -----------------------------
def get_news(topic):
    url = (
        f"https://newsapi.org/v2/everything?"
        f"q={topic}&sortBy=publishedAt&language=en&pageSize=5&apiKey={NEWS_API_KEY}"
    )

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        news_list = []

        if data.get("status") == "ok":
            for article in data.get("articles", []):
                title = article.get("title", "No Title")
                desc = article.get("description", "No Description")
                source = article.get("source", {}).get("name", "Unknown Source")

                news_list.append(f"{title} - {source}\n{desc}")

        return news_list

    except Exception:
        return []

# -----------------------------
# AI ANSWER FUNCTION
# -----------------------------
def chatbot_answer(question, news_data):
    prompt = f"""
    User Question: {question}

    Latest News:
    {news_data}

    Give a short, clear and smart answer based on latest news.
    """

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception:
        return "Unable to generate AI response right now."

# -----------------------------
# MAIN LOGIC
# -----------------------------
if st.button("Get Answer"):

    if query.strip() == "":
        st.warning("Please enter a question.")
    else:
        with st.spinner("Searching latest news..."):

            news = get_news(query)

            if news:

                st.subheader("📰 Latest Headlines")

                for item in news:
                    st.write("✔", item)
                    st.write("---")

                combined_news = "\n".join(news)

                st.subheader("🤖 Chatbot Answer")

                answer = chatbot_answer(query, combined_news)

                st.success(answer)

            else:
                st.error("No news found or API issue.")
