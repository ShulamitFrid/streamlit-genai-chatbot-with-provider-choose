from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama

load_dotenv()

st.set_page_config(
    page_title="Generative AI Chatbot", 
    page_icon="💬",
    layout="centered"
    )
st.title("💬 Generative AI Chatbot")

# Define providers and their available models
PROVIDERS = {
    "Gemini": ["gemini-2.5-pro", "gemini-2.5-flash"],
    "Groq": ["llama-3.1-8b-instant", "llama-3.3-70b-versatile"],
    "Ollama": ["gemma2:2b"]
}


# Create columns for better layout
col1, col2 = st.columns(2)

with col1:
    # Provider dropdown
    provider = st.selectbox(
        "Select a Provider",
        options=list(PROVIDERS.keys()),
        key="provider_select"
    )

with col2:
    # Model dropdown (dynamic based on selected provider)
    available_models = PROVIDERS[provider]
    model = st.selectbox(
        "Select a Model",
        options=available_models,
        key="model_select"
    )

# Display selected choices
st.divider()
st.subheader("Selected Configuration")
col1, col2 = st.columns(2)
with col1:
    st.info(f"**Provider:** {provider}")
with col2:
    st.info(f"**Model:** {model}")

st.divider()

if "history" not in st.session_state:
    st.session_state.history = []

for message in st.session_state.history:
    with st.chat_message(message["role"]): 
        st.markdown(message["content"])


match(provider):
    case "Groq":
        llm = ChatGroq(model=model, temperature=0)
    case "Gemini":
        llm = ChatGoogleGenerativeAI(model=model, temperature=0)
    case "Ollama":
        llm = ChatOllama(model=model, temperature=0)

user_prompt  = st.chat_input("what's on your mind?") 

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.history.append({"role": "user", "content": user_prompt})

    response = llm.invoke(input = [{"role": "system", "content": "you are a helpful assistant."}, * st.session_state.history])
    assistant_responce = response.content

    st.chat_message("assistant").markdown(assistant_responce)
    st.session_state.history.append({"role": "assistant", "content": assistant_responce})