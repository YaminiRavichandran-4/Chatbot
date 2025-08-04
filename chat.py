# libraries
import streamlit as st
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables (for API key)
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Set up Gemini model
model = genai.GenerativeModel(model_name="gemini-2.5-pro")

# Streamlit page setup
st.set_page_config(page_title="Chattyy", page_icon="👾")
st.title("Simple Chatbot with Gemini 👾")
st.markdown("Ask anything and get AI-generated answer using Gemini")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display past messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
user_input = st.chat_input("Type your message:")

if user_input:
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Generate response from Gemini
    response = model.generate_content([
        {"role": "user", "parts": [user_input]}
    ])

    reply = response.text
    st.chat_message("assistant").markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
