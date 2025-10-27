import streamlit as st
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage

st.set_page_config(page_title="LangChain Chatbot", page_icon="💬")
st.title("💬 LangChain + Streamlit Chatbot")

# --- User input ---
user_input = st.text_input("Ask me something:")

# --- LangChain Chat Model ---
if user_input:
    # Initialize the LLM (your API key will come from Streamlit secrets)
    llm = ChatOpenAI(
        model="gpt-3.5-turbo",
        openai_api_key=st.secrets["OPENAI_API_KEY"]
    )

    # Define conversation messages
    messages = [
        SystemMessage(content="You are a helpful AI assistant."),
        HumanMessage(content=user_input)
    ]

    # Generate response
    response = llm(messages)

    # Display the result
    st.subheader("Response:")
    st.write(response.content)
