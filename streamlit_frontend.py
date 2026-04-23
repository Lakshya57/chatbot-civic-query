import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage

# ── Page config ───────────────────────────────────────────────
st.set_page_config(
    page_title="Civic AI",
    page_icon="🏛️",
    layout="centered"
)

# ── CSS ───────────────────────────────────────────────────────
st.markdown("""
<style>
    /* ── Force dark background everywhere ── */
    .stApp, .stApp > div, section[data-testid="stAppViewContainer"] {
        background-color: #6D3FC0 !important;
    }

    /* ── Force ALL text white ── */
    html, body, .stApp, .stApp * {
        color: #f0f0f0 !important;
    }

    /* ── Remove default Streamlit header ── */
    header[data-testid="stHeader"] {
        background: #0d0d0d !important;
    }

    /* ── Sidebar / block container ── */
    .block-container {
        background-color: #0d0d0d !important;
        padding-top: 1.5rem !important;
    }

    /* ── Header bar ── */
    .header-bar {
        display: flex;
        align-items: center;
        gap: 14px;
        padding: 16px 0 14px 0;
        border-bottom: 1px solid #2a2a2a;
        margin-bottom: 24px;
    }
    .header-icon { font-size: 2.2rem; }
    .header-title {
        font-size: 1.4rem;
        font-weight: 800;
        color: #a78bfa !important;
    }
    .header-sub {
        font-size: 0.78rem;
        color: #888 !important;
        margin-top: 2px;
    }
    .dot {
        display: inline-block;
        width: 8px; height: 8px;
        background: #4ade80;
        border-radius: 50%;
        margin-right: 5px;
        vertical-align: middle;
    }

    /* ── Welcome card ── */
    .welcome-card {
        background: #161616;
        border: 1px solid #2a2a2a;
        border-radius: 20px;
        padding: 50px 36px;
        text-align: center;
        margin: 40px auto;
        max-width: 640px;
    }
    .badge {
        display: inline-block;
        background: #1e1730;
        border: 1px solid #4c3d8f;
        color: #a78bfa !important;
        border-radius: 20px;
        padding: 5px 16px;
        font-size: 0.82rem;
        font-weight: 700;
        letter-spacing: 1px;
        margin-bottom: 20px;
    }
    .welcome-title {
        font-size: 2.2rem;
        font-weight: 900;
        color: #ffffff !important;
        margin-bottom: 14px;
        line-height: 1.3;
    }
    .welcome-title span {
        color: #a78bfa !important;
    }
    .welcome-sub {
        font-size: 1.05rem;
        color: #aaaaaa !important;
        line-height: 1.7;
        margin-bottom: 28px;
    }
    .welcome-sub strong {
        color: #e0e0e0 !important;
    }

    /* ── Chips ── */
    .chip-row {
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        gap: 10px;
        margin-top: 10px;
    }
    .chip {
        background: #1a1a2e;
        border: 1px solid #3b4fd8;
        color: #93c5fd !important;
        border-radius: 999px;
        padding: 7px 18px;
        font-size: 0.88rem;
    }

    /* ── Chat messages ── */
    .stChatMessage {
        background: #161616 !important;
        border: 1px solid #2a2a2a !important;
        border-radius: 14px !important;
        padding: 12px 16px !important;
        margin-bottom: 10px !important;
    }
    .stChatMessage p, .stChatMessage div, .stChatMessage span {
        color: #f0f0f0 !important;
    }

    /* ── Chat input ── */
    .stChatInput {
        background: #161616 !important;
        border-top: 1px solid #2a2a2a !important;
    }
    .stChatInput textarea {
        background: #FFFFFF !important;
        color: #000000  !important;
        border: 1px solid #333 !important;
        border-radius: 12px !important;
        caret-color: #a78bfa !important;
    }
    .stChatInput textarea::placeholder {
        color: #666 !important;
    }

    /* ── Spinner text ── */
    .stSpinner p { color: #aaa !important; }
</style>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────
CONFIG = {'configurable': {'thread_id': 'thread-1'}}

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

# ── Header ────────────────────────────────────────────────────
st.markdown("""
<div class="header-bar">
    <div class="header-icon">🏛️</div>
    <div>
        <div class="header-title">Civic AI</div>
        <div class="header-sub"><span class="dot"></span>Online · Ready to help</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Welcome card (disappears after first message) ─────────────
if not st.session_state['message_history']:
    st.markdown("""
    <div class="welcome-card">
        <div class="badge">🏛️ CIVIC ASSISTANT</div>
        <div class="welcome-title">Hi! I am <span>Civic</span> 👋</div>
        <div class="welcome-sub">
            I am here for your queries.<br>
            Ask me anything about <strong>civic topics</strong> — local government,
            public services, your rights, policies, and more.
        </div>
        <div class="chip-row">
            <span class="chip">🗳️ Voting & Elections</span>
            <span class="chip">📋 Public Services</span>
            <span class="chip">⚖️ Civic Rights</span>
            <span class="chip">🏙️ Local Government</span>
            <span class="chip">📜 Policies & Laws</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── Chat history ──────────────────────────────────────────────
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.markdown(message['content'])

# ── Input ─────────────────────────────────────────────────────
user_input = st.chat_input("Ask me anything about civic queries...")

if user_input:
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.markdown(user_input)

    with st.spinner("Civic is thinking..."):
        response = chatbot.invoke(
            {'messages': [HumanMessage(content=user_input)]},
            config=CONFIG
        )
        ai_message = response['messages'][-1].content

    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})
    with st.chat_message('assistant'):
        st.markdown(ai_message)