import streamlit as st
from app import chatbot

st.title("FAQ Chatbot")

user_input = st.text_input("Ask a question")

if user_input:
    response = chatbot(user_input)
    st.write("Bot:", response)
    