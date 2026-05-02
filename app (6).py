
import streamlit as st

st.title("📰 My Streamlit App")
st.write("Hello from Google Colab!")
name = st.text_input("Enter Name")

if name:
    st.success(f"Welcome {name}")
