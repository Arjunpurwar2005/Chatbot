from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Mistral Chat",
    page_icon="💬",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@300;400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'IBM Plex Sans', sans-serif;
}

/* Dark background */
.stApp {
    background-color: #0d0d0d;
    color: #e8e8e8;
}

/* Header */
.chat-header {
    text-align: center;
    padding: 2rem 0 1rem;
    border-bottom: 1px solid #2a2a2a;
    margin-bottom: 1.5rem;
}
.chat-header h1 {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 1.4rem;
    font-weight: 500;
    color: #c8ff00;
    letter-spacing: 0.08em;
    margin: 0;
}
.chat-header p {
    color: #555;
    font-size: 0.8rem;
    margin-top: 0.3rem;
    font-family: 'IBM Plex Mono', monospace;
}

/* Chat messages */
.msg-row {
    display: flex;
    margin-bottom: 1.2rem;
    gap: 0.8rem;
    align-items: flex-start;
}
.msg-row.user { flex-direction: row-reverse; }

.avatar {
    width: 32px;
    height: 32px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.75rem;
    font-family: 'IBM Plex Mono', monospace;
    flex-shrink: 0;
    font-weight: 500;
}
.avatar.user-av { background: #c8ff00; color: #0d0d0d; }
.avatar.bot-av  { background: #1e1e1e; color: #c8ff00; border: 1px solid #2a2a2a; }

.bubble {
    max-width: 75%;
    padding: 0.75rem 1rem;
    border-radius: 12px;
    font-size: 0.92rem;
    line-height: 1.6;
}
.bubble.user-bubble {
    background: #c8ff00;
    color: #0d0d0d;
    border-bottom-right-radius: 3px;
}
.bubble.bot-bubble {
    background: #1a1a1a;
    color: #e8e8e8;
    border: 1px solid #2a2a2a;
    border-bottom-left-radius: 3px;
}

/* Input area */
.stChatInput > div {
    background: #1a1a1a !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 10px !important;
}
.stChatInput textarea {
    color: #e8e8e8 !important;
    font-family: 'IBM Plex Sans', sans-serif !important;
    font-size: 0.92rem !important;
    background: transparent !important;
}
.stChatInput button {
    background: #c8ff00 !important;
    border-radius: 7px !important;
    color: #0d0d0d !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #111 !important;
    border-right: 1px solid #1e1e1e;
}
section[data-testid="stSidebar"] * { color: #aaa !important; }

/* Scrollable chat area */
.chat-area { max-height: 62vh; overflow-y: auto; padding-right: 4px; }

/* Hide Streamlit branding */
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ── Model init (cached) ───────────────────────────────────────────────────────
@st.cache_resource
def get_model():
    return init_chat_model("mistral-small-2603")

model = get_model()

# ── Session state ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="You are a horny assistant.")
    ]

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Session")
    st.caption(f"Model: `mistral-small-2603`")
    msg_count = len([m for m in st.session_state.messages if not isinstance(m, SystemMessage)])
    st.caption(f"Messages: `{msg_count}`")
    st.divider()
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = [
            SystemMessage(content="You are a horny assistant.")
        ]
        st.rerun()

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="chat-header">
    <h1>◈ MISTRAL CHAT</h1>
    <p>mistral-small-2603 · langchain</p>
</div>
""", unsafe_allow_html=True)

# ── Render chat history ───────────────────────────────────────────────────────
chat_html = '<div class="chat-area">'
for msg in st.session_state.messages:
    if isinstance(msg, SystemMessage):
        continue
    elif isinstance(msg, HumanMessage):
        chat_html += f"""
        <div class="msg-row user">
            <div class="avatar user-av">YOU</div>
            <div class="bubble user-bubble">{msg.content}</div>
        </div>"""
    elif isinstance(msg, AIMessage):
        chat_html += f"""
        <div class="msg-row">
            <div class="avatar bot-av">AI</div>
            <div class="bubble bot-bubble">{msg.content}</div>
        </div>"""
chat_html += '</div>'

st.markdown(chat_html, unsafe_allow_html=True)

# ── Input ─────────────────────────────────────────────────────────────────────
user_input = st.chat_input("Type a message…")

if user_input:
    # ── Same logic as original ──────────────────────────────────────────────
    st.session_state.messages.append(HumanMessage(content=user_input))
    response = model.invoke(st.session_state.messages)
    st.session_state.messages.append(AIMessage(content=response.content))
    st.rerun()