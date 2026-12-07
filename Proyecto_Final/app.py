import os

import streamlit as st
from rag_recetas import busca_contexto
from dotenv import find_dotenv, load_dotenv
from google import genai
from openai import OpenAI

MODELS = {
    "Gemini": ["gemini-3.6-flash", "gemini-3.7-flash", "gemini-3.8-flash"],
    "OpenAI": ["gpt-5.6-luna", "gpt-4o-mini"],
}
GEMINI_KEY_URL = "https://aistudio.google.com/apikey"
OPENAI_KEY_URL = "https://platform.openai.com/api-keys"

load_dotenv(find_dotenv())
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

st.set_page_config(page_title="Chatbot", page_icon="💬")
st.markdown(
    """
    <div style="background: linear-gradient(135deg, #ff758f 0%, #ff8fa3 100%);
                padding: 1.4rem 1.8rem; border-radius: 18px; color: white;
                box-shadow: 0 4px 14px rgba(232, 93, 117, 0.25); margin-bottom: 1.2rem;">
        <h1 style="margin: 0; font-size: 2rem; color: white;">🍰 Dulce Frío AI</h1>
        <p style="margin: 0.3rem 0 0 0; font-size: 1rem; opacity: 0.95;">
            Tu recetario inteligente de postres fríos sin horno ✨
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


def missing_key_message(provider: str) -> str:
    if provider == "Gemini":
        return (
            f"Missing `GEMINI_API_KEY`. Create a key at [{GEMINI_KEY_URL}]({GEMINI_KEY_URL}) "
            "and put it in `.env`."
        )
    return (
        f"Missing `OPENAI_API_KEY`. Create a key at [{OPENAI_KEY_URL}]({OPENAI_KEY_URL}) "
        "and put it in `.env`."
    )


def api_error(provider: str, exc: Exception) -> str:
    text = str(exc)
    if provider == "Gemini" and "leaked" in text.lower():
        return (
            "This API key was reported as leaked and Google disabled it. "
            f"Create a **new** key at [{GEMINI_KEY_URL}]({GEMINI_KEY_URL}) and put it in "
            "`.env` as `GEMINI_API_KEY`."
        )
    return f"Could not call {provider}: {exc}"


def reset_chat(provider: str, model: str) -> None:
    st.session_state.provider = provider
    st.session_state.model = model
    st.session_state.messages = []
    if provider == "Gemini":
        client = genai.Client(api_key=GEMINI_API_KEY)
        st.session_state.gemini_chat = client.chats.create(model=model)
        st.session_state.openai_client = None
    else:
        st.session_state.openai_client = OpenAI(api_key=OPENAI_API_KEY)
        st.session_state.gemini_chat = None


with st.sidebar:
    provider = st.selectbox("Proveedor", list(MODELS))
    model = st.selectbox("Modelo", MODELS[provider])
    if st.button("Nuevo chat"):
        reset_chat(provider, model)
        st.rerun()

api_key = GEMINI_API_KEY if provider == "Gemini" else OPENAI_API_KEY
if not api_key:
    st.error(missing_key_message(provider))
    st.stop()

if (
    st.session_state.get("provider") != provider
    or st.session_state.get("model") != model
    or "messages" not in st.session_state
):
    reset_chat(provider, model)


def reply_from_model(prompt: str) -> str:
    contexto = st.session_state.get("contexto_rag", "")
    mensaje_con_rag = (
        f"Usa estas recetas de postres fríos sin horno como referencia principal para responder:\n"
        f"{contexto}\n\nPregunta del usuario: {prompt}"
        if contexto
        else prompt
    )
    st.session_state.contexto_rag = ""

    if provider == "Gemini":
        client = genai.Client(api_key=GEMINI_API_KEY)
        historial = []
        for msg in st.session_state.get("messages", []):
            rol = "user" if msg["role"] == "user" else "model"
            historial.append({"role": rol, "parts": [{"text": msg["content"]}]})
        historial.append({"role": "user", "parts": [{"text": mensaje_con_rag}]})
        response = client.models.generate_content(
            model=model,
            contents=historial,
        )
        return response.text or ""

    response = st.session_state.openai_client.responses.create(
        model=model,
        input=st.session_state.messages,
    )
    return response.output_text or ""

st.markdown(
    """
    <style>
    .stApp {
        background-color: #181316;
        color: #fff5f7;
    }
    section[data-testid="stSidebar"] {
        background-color: #23191e;
    }
    div.stButton > button {
        border-radius: 999px;
        border: 1.5px solid #ff758f;
        color: #ffccd5;
        background-color: #2b1e24;
        padding: 0.5rem 1.1rem;
        font-weight: 600;
        width: 100%;
        box-shadow: 0 2px 8px rgba(255, 117, 143, 0.15);
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        border-color: #ffccd5;
        background-color: #ff758f;
        color: #181316;
        transform: translateY(-1px);
    }
    div[data-testid="stChatMessage"] {
        background-color: #241b20;
        border: 1px solid #4a2c38;
        border-radius: 16px;
        padding: 0.8rem 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

sugerencia_elegida = None
if not st.session_state.get("messages"):
    with st.chat_message("assistant"):
        st.write("¡Bienvenid@! ¿Qué postre frío sin horno te gustaría preparar hoy? 😊")

    sugerencias = [
        "🍓 Postres con fresa",
        "⏱️ Algo rápido de 15 min",
        "🍫 Postres de chocolate",
        "☕ Receta de tiramisú",
        "🍋 Carlota de limón",
        "🥭 Postres con mango",
    ]
    cols = st.columns(2)
    for i, texto in enumerate(sugerencias):
        if cols[i % 2].button(texto, key=f"sug_{i}"):
            sugerencia_elegida = texto

prompt = st.chat_input("Escribe un mensaje")
if sugerencia_elegida:
    prompt = sugerencia_elegida
if prompt:
    busca_contexto(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.spinner("Pensando..."):
        try:
            reply = reply_from_model(prompt)
        except Exception as exc:
            reply = api_error(provider, exc)
    st.session_state.messages.append({"role": "assistant", "content": reply})

# Only render from history so each message appears once (no duplicate on rerun).
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
