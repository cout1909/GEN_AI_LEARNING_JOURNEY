import streamlit as st
from dotenv import load_dotenv
load_dotenv()
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate

# ---------- Page config ----------
st.set_page_config(page_title="Anime Oracle", page_icon="🎌", layout="centered")

# ---------- CSS (safe: no position:fixed overlays that can hide content) ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bangers&family=Rubik:wght@400;600;800&display=swap');

.stApp {
    background: linear-gradient(135deg, #1a0b2e 0%, #2d1b4e 30%, #4a1942 60%, #1a0b2e 100%);
}

h1.anime-title {
    font-family: 'Bangers', cursive, sans-serif;
    font-size: 3.2rem;
    text-align: center;
    color: #ff2d75;
    text-shadow: 3px 3px 0px #ffd700, 0 0 20px rgba(255,45,117,0.6);
    letter-spacing: 3px;
    margin-bottom: 0;
}

p.subtitle {
    text-align: center;
    font-family: 'Rubik', sans-serif;
    color: #ffd6e8;
    font-size: 1rem;
    font-weight: 600;
    margin-top: 5px;
    margin-bottom: 1.5rem;
}

.result-card {
    background: rgba(20, 10, 35, 0.9);
    border: 3px solid #ff2d75;
    border-radius: 18px;
    padding: 22px 26px;
    margin-top: 20px;
    box-shadow: 0 0 25px rgba(255,45,117,0.35);
    font-family: 'Rubik', sans-serif;
    color: #fff0f5;
    line-height: 1.6;
}

[data-testid="stTextInput"] input {
    background-color: #2d1b4e !important;
    color: #ffd6e8 !important;
    border: 2px solid #ff2d75 !important;
    border-radius: 12px !important;
    font-family: 'Rubik', sans-serif;
    font-weight: 600;
}

.stButton button {
    font-family: 'Bangers', cursive, sans-serif;
    font-size: 1.2rem;
    letter-spacing: 1px;
    background: linear-gradient(90deg, #ff2d75, #ff8c00);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 8px 26px;
    box-shadow: 0 0 15px rgba(255,45,117,0.5);
    transition: transform 0.15s ease;
}
.stButton button:hover {
    transform: scale(1.05);
    box-shadow: 0 0 25px rgba(255,140,0,0.7);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #2d1b4e, #1a0b2e);
    border-right: 2px solid #ff2d75;
}

@keyframes bounce {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-6px); }
}
.emoji-row {
    text-align: center;
    font-size: 1.8rem;
    animation: bounce 2s ease-in-out infinite;
}
</style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown('<div class="emoji-row">🌸 ⚡ 🍥 ⚡ 🌸</div>', unsafe_allow_html=True)
st.markdown('<h1 class="anime-title">ANIME ORACLE</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Tell me an anime — I\'ll drop the genre, review & a bonus mini story!</p>', unsafe_allow_html=True)

# ---------- Sidebar: personality ----------
with st.sidebar:
    st.markdown("### 🥋 Oracle Mode")
    personality = st.radio(
        "Pick the Oracle's vibe:",
        ["😆 Funny & Chaotic", "🎭 Serious Critic", "🌸 Wholesome & Sweet"],
        index=0
    )
    st.markdown("---")
    st.markdown("Made with LangChain + Mistral")

personality_map = {
    "😆 Funny & Chaotic": "You are a hilarious, meme-loving anime otaku who roasts and hypes anime at the same time.",
    "🎭 Serious Critic": "You are a serious, thoughtful anime critic who gives sharp, honest analysis.",
    "🌸 Wholesome & Sweet": "You are a warm, wholesome anime fan who talks about anime with pure love and comfort vibes."
}

# ---------- Model + prompt template ----------
mistral_model = init_chat_model("mistralai:mistral-large-latest")

prompt_template = ChatPromptTemplate.from_messages([
    ("system", """{persona} When given an anime name, respond in this exact format:

Genre: <one or two genres>
Review: <a short, honest 2-3 sentence review>
Short Story: <a short 4-5 sentence original story inspired by the anime's world/characters, spoiler-free>
"""),
    ("human", "{anime_name}")
])

chain = prompt_template | mistral_model

# ---------- Input ----------
anime_name = st.text_input("🔍 Enter an anime name:", placeholder="e.g. Naruto, One Piece, Death Note...")
go = st.button("⚡ Summon Review!")

if go and anime_name.strip():
    with st.spinner("🌀 Channeling anime spirits..."):
        response = chain.invoke({
            "persona": personality_map[personality],
            "anime_name": anime_name
        })

    st.markdown(f"""
    <div class="result-card">
    {response.content.replace(chr(10), '<br>')}
    </div>
    """, unsafe_allow_html=True)
elif go:
    st.warning("Type an anime name first, ninja! 🥷")