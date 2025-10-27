import os
import streamlit as st
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage

# Load your API key
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    st.error("❌ OPENAI_API_KEY not found. Add it to Streamlit secrets or environment variables.")
else:
    st.success("✅ API key loaded successfully.")

# Streamlit UI
st.title("💬 GPT-4 Mini Chatbot with LangChain")

user_input = st.text_input("Ask me anything:")

if user_input and api_key:
    # Initialize the LLM
    model = ChatOpenAI(model="gpt-4-mini", openai_api_key=api_key)

    # Create messages
    messages = [
        SystemMessage(content="You are a helpful assistant."),
        HumanMessage(content=user_input)
    ]

    # Generate response
    response = model(messages)
    st.write(response.content)
