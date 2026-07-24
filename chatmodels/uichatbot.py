import streamlit as st
from dotenv import load_dotenv
load_dotenv()
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# ---------- Page config ----------
st.set_page_config(page_title="Hokage Chat", page_icon="🍥", layout="centered")

# ---------- Naruto-style CSS ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bangers&family=Rubik:wght@400;600&display=swap');

.stApp {
    background: linear-gradient(180deg, #1a0f0a 0%, #2b1810 50%, #1a0f0a 100%);
    background-image:
        radial-gradient(circle at 20% 20%, rgba(255,140,0,0.08) 0%, transparent 40%),
        radial-gradient(circle at 80% 80%, rgba(255,60,0,0.08) 0%, transparent 40%);
}

h1.hokage-title {
    font-family: 'Bangers', cursive;
    font-size: 3.2rem;
    text-align: center;
    color: #ff8c00;
    text-shadow: 3px 3px 0px #8b0000, 0 0 20px rgba(255,140,0,0.5);
    letter-spacing: 2px;
    margin-bottom: 0;
}

p.subtitle {
    text-align: center;
    font-family: 'Rubik', sans-serif;
    color: #ffb347;
    font-size: 0.95rem;
    margin-top: 0;
    margin-bottom: 1.5rem;
}

.leaf-symbol {
    text-align: center;
    font-size: 2rem;
    margin-bottom: -10px;
}

/* Chat bubbles */
[data-testid="stChatMessage"] {
    background: rgba(43, 24, 16, 0.85);
    border: 2px solid #ff8c00;
    border-radius: 14px;
    padding: 4px 8px;
    box-shadow: 0 0 12px rgba(255,140,0,0.15);
}

/* Input box */
[data-testid="stChatInput"] textarea {
    background-color: #2b1810 !important;
    color: #ffe0b3 !important;
    border: 2px solid #ff8c00 !important;
    border-radius: 10px !important;
    font-family: 'Rubik', sans-serif;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #2b1810 0%, #1a0f0a 100%);
    border-right: 2px solid #ff8c00;
}

/* Scrollbar */
::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-thumb { background: #ff8c00; border-radius: 10px; }
::-webkit-scrollbar-track { background: #1a0f0a; }
</style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown('<div class="leaf-symbol">🍃🔥🍃</div>', unsafe_allow_html=True)
st.markdown('<h1 class="hokage-title">HOKAGE CHAT</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Believe it! Your funny ninja assistant, powered by Mistral 🍥</p>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### 🍥 Chat Scroll")
    st.markdown("This is your conversation history — the model remembers everything said in this session, just like a ninja never forgets a mission.")
    if st.button("🔥 Clear Chat (New Mission)"):
        st.session_state.chat_history = [
            SystemMessage(content="You are a funny assistant and gives answer in short.")
        ]
        st.rerun()

# ---------- Model + memory (same logic as original script) ----------
mistral_model = init_chat_model("mistralai:mistral-large-latest")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        SystemMessage(content="You are a funny assistant and gives answer in short.")
    ]

# ---------- Render existing chat history ----------
for message in st.session_state.chat_history:
    if isinstance(message, HumanMessage):
        with st.chat_message("user", avatar="🥷"):
            st.markdown(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant", avatar="🍥"):
            st.markdown(message.content)

# ---------- Chat input ----------
prompt = st.chat_input("Type your message, believe it!")

if prompt:
    # Add user message to memory
    st.session_state.chat_history.append(HumanMessage(content=prompt))
    with st.chat_message("user", avatar="🥷"):
        st.markdown(prompt)

    # Send full history so far (same as original — this is what gives it memory)
    response = mistral_model.invoke(st.session_state.chat_history)

    # Add model's reply to memory
    st.session_state.chat_history.append(AIMessage(content=response.content))
    with st.chat_message("assistant", avatar="🍥"):
        st.markdown(response.content)