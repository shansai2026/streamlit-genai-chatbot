from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

# Load the env variables
load_dotenv(".env")

# Set up streamlit
st.set_page_config(page_title="Chatbot", page_icon="🗪", layout="centered")
st.title("🤖 Generative AI Chatbot")

# Initiate Chat History
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display Chat History in UI. Chat_message brings the role specific pop up and markdown shows the content
for message in st.session_state.chat_history:
    st.chat_message(message["role"]).markdown(message["content"])


# initiate LLM
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.0)

# Initiate UI for user input
user_prompt = st.chat_input("Ask Chatbot...")

if user_prompt:
    if user_prompt.strip().lower() == 'quit':
        st.session_state.chat_history = []
    # Display user input with pop up (chat_message) and content (markdown) methods
    st.chat_message("user").markdown(user_prompt)
    # To Keep track of history append it to session storage based property
    # * here is to flaten the object from array list similar to spread
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})
    response = llm.invoke(
        input=[
            {"role": "system", "content": "You are a helpful assistant"},
            *st.session_state.chat_history,
        ]
    )
    assistantResponse = response.content
    # Append the assistant response to chat history
    st.session_state.chat_history.append(
        {"role": "assistant", "content": assistantResponse}
    )
    # Display the content in Streamlit also
    st.chat_message("assistant").markdown(assistantResponse)
