import streamlit as st
import google.generativeai as genai
api_key = "AIzaSyAFURENe6v2S7Cc-Y60dlpphiQXlur_H4U"
# --- Streamlit App Configuration ---
st.set_page_config(page_title="Chat with Gemini", page_icon="💬", layout="centered")

# --- Title and Description ---
st.title("💬 Chat with Gemini")
st.write("Ask me anything powered by Google Gemini AI")

# --- API Key Setup ---
# api_key = st.text_input("🔑 Enter your Gemini API Key", type="password")

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.5-flash-lite")

    # Initialize chat session in Streamlit session state
    if "chat" not in st.session_state:
        st.session_state.chat = model.start_chat(history=[])

    # Display chat history
    for msg in st.session_state.chat.history:
        role = "🧑 You" if msg.role == "user" else "🤖 Gemini"
        with st.chat_message(role):
            st.markdown(msg.parts[0].text)

    # Input box for user's message
    user_input = st.chat_input("Type your message...")

    if user_input:
        # Add user message
        st.chat_message("🧑 You").markdown(user_input)
        st.session_state.chat.send_message(user_input)

        # Get Gemini's reply
        response = st.session_state.chat.last
        reply_text = response.parts[0].text

        # Display reply
        with st.chat_message("🤖 Gemini"):
            st.markdown(reply_text)
else:
    st.warning("Please enter your Gemini API key above to start chatting.")
