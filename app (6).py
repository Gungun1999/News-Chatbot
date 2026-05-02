# ==========================================
# AI NEWS CHATBOT PROJECT
# User asks any news question
# Bot gives latest news + AI answer
# ==========================================

# Install first:
!pip install streamlit requests google-generativeai

import streamlit as st
import requests
import google.generativeai as genai

# -----------------------------
# API KEYS
# -----------------------------
NEWS_API_KEY = "008ea8a8600c4fba9d772691f2f8a6ec"
GEMINI_API_KEY = "AIzaSyCoV1z0xTni3WOu-Yh-fMmhRiGNVi8D3Qw"

# -----------------------------
# Configure Gemini
# -----------------------------
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-pro")

# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(page_title="AI News Chatbot", page_icon="📰")

st.title("📰 AI News Chatbot")
st.write("Ask anything about latest news")

query = st.text_input("Enter your news question:")

# -----------------------------
# Search News
# -----------------------------
def get_news(topic):
    url = f"https://newsapi.org/v2/everything?q={topic}&sortBy=publishedAt&language=en&apiKey={NEWS_API_KEY}"

    response = requests.get(url)
    data = response.json()

    news_list = []

    if data["status"] == "ok":
        for article in data["articles"][:5]:
            title = article["title"]
            desc = article["description"]
            source = article["source"]["name"]

            news_list.append(f"{title} - {source}\n{desc}")

    return news_list

# -----------------------------
# AI Response
# -----------------------------
def chatbot_answer(question, news_data):
    prompt = f"""
    User Question: {question}

    Latest News:
    {news_data}

    Give short and smart answer based on news.
    """

    response = model.generate_content(prompt)
    return response.text

# -----------------------------
# Main Logic
# -----------------------------
if st.button("Get Answer"):

    if query != "":

        with st.spinner("Searching latest news..."):

            news = get_news(query)

            if len(news) > 0:

                st.subheader("📰 Latest Headlines")

                for n in news:
                    st.write("✔", n)
                    st.write("---")

                combined_news = "\n".join(news)

                st.subheader("🤖 Chatbot Answer")

                answer = chatbot_answer(query, combined_news)

                st.success(answer)

            else:
                st.error("No news found.")

    else:
        st.warning("Please enter question.")
