from dotenv import load_dotenv
import os
import html
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

import streamlit as st
import requests

# ── MUST be first Streamlit call ──────────────────────────────────────────
st.set_page_config(
    page_title="AI Video Assistant",
    page_icon="🎥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Lottie helper ─────────────────────────────────────────────────────────
def load_lottieurl(url: str):
    try:
        r = requests.get(url, timeout=5)
        return r.json() if r.status_code == 200 else None
    except Exception:
        return None

try:
    from streamlit_lottie import st_lottie
    LOTTIE_OK = True
except ImportError:
    LOTTIE_OK = False

# Lottie URLs
LOTTIE_HERO   = load_lottieurl("https://assets9.lottiefiles.com/packages/lf20_vnikrcia.json")
LOTTIE_PROC   = load_lottieurl("https://assets4.lottiefiles.com/packages/lf20_szlepvdh.json")
LOTTIE_DONE   = load_lottieurl("https://assets2.lottiefiles.com/packages/lf20_jbrw3hcz.json")
LOTTIE_CHAT   = load_lottieurl("https://assets2.lottiefiles.com/packages/lf20_ysrn2iwp.json")
LOTTIE_EMPTY  = load_lottieurl("https://assets7.lottiefiles.com/packages/lf20_wnqlfojb.json")

# ── CSS ───────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background: #080b14;
    color: #e2e0f0;
    font-family: 'DM Mono', monospace;
}
[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse at 10% 0%,  #1a0637 0%, transparent 55%),
        radial-gradient(ellipse at 90% 10%, #051833 0%, transparent 50%),
        radial-gradient(ellipse at 50% 90%, #0d0d1f 0%, #080b14 100%);
}
#MainMenu, footer, [data-testid="stDecoration"] { visibility:hidden; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: rgba(12,10,28,0.95) !important;
    border-right: 1px solid rgba(139,92,246,0.15) !important;
}
[data-testid="stSidebar"] * { font-family: 'DM Mono', monospace !important; }

/* ── Inputs ── */
[data-testid="stTextInput"] input,
[data-testid="stSelectbox"] > div > div {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(139,92,246,0.3) !important;
    border-radius: 8px !important;
    color: #e2e0f0 !important;
    font-family: 'DM Mono', monospace !important;
    transition: border-color 0.3s ease, box-shadow 0.3s ease !important;
}
[data-testid="stTextInput"] input:focus {
    border-color: #7c3aed !important;
    box-shadow: 0 0 0 3px rgba(124,58,237,0.2) !important;
}

/* ── Buttons ── */
[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #7c3aed 0%, #4338ca 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'DM Mono', monospace !important;
    font-weight: 500 !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.08em !important;
    padding: 0.6rem 1.5rem !important;
    transition: all 0.25s ease !important;
    animation: pulse-btn 3s infinite !important;
}
@keyframes pulse-btn {
    0%, 100% { box-shadow: 0 0 0 0 rgba(124,58,237,0.4); }
    50%       { box-shadow: 0 0 0 8px rgba(124,58,237,0); }
}
[data-testid="stButton"] > button:hover {
    transform: translateY(-2px) scale(1.02) !important;
    box-shadow: 0 10px 30px rgba(124,58,237,0.5) !important;
}
[data-testid="stButton"] > button:active {
    transform: translateY(0) scale(0.98) !important;
}

/* ── Cards ── */
.card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
    transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
    animation: slideUp 0.5s ease both;
}
.card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 40px rgba(0,0,0,0.4);
    border-color: rgba(124,58,237,0.35);
}
@keyframes slideUp {
    from { opacity:0; transform: translateY(20px); }
    to   { opacity:1; transform: translateY(0); }
}
.card-accent-purple { border-left: 3px solid #7c3aed; }
.card-accent-blue   { border-left: 3px solid #3b82f6; }
.card-accent-green  { border-left: 3px solid #10b981; }
.card-accent-orange { border-left: 3px solid #f59e0b; }
.card-accent-pink   { border-left: 3px solid #ec4899; }

/* ── Section headers ── */
.section-header {
    font-family: 'Syne', sans-serif;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-bottom: 0.6rem;
}
.sh-purple { color: #a78bfa; }
.sh-blue   { color: #60a5fa; }
.sh-green  { color: #34d399; }
.sh-orange { color: #fbbf24; }
.sh-pink   { color: #f472b6; }

/* ── Hero title ── */
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2rem, 4.5vw, 3.5rem);
    font-weight: 800;
    letter-spacing: -0.03em;
    background: linear-gradient(135deg, #f5f3ff 0%, #a78bfa 45%, #60a5fa 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: fadeDown 0.8s ease both;
    line-height: 1.15;
    margin: 0;
}
.hero-sub {
    color: #6b6880;
    font-size: 0.85rem;
    letter-spacing: 0.08em;
    animation: fadeDown 0.8s 0.2s ease both;
    opacity: 0;
    animation-fill-mode: forwards;
}
@keyframes fadeDown {
    from { opacity:0; transform: translateY(-15px); }
    to   { opacity:1; transform: translateY(0); }
}

/* ── Badge ── */
.badge {
    display: inline-block;
    background: rgba(139,92,246,0.15);
    border: 1px solid rgba(139,92,246,0.35);
    color: #a78bfa;
    font-size: 0.65rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    padding: 0.25rem 0.8rem;
    border-radius: 2px;
    margin-bottom: 1rem;
    animation: fadeDown 0.6s ease both;
}

/* ── Error / warning cards ── */
.error-card {
    background: rgba(239,68,68,0.08);
    border: 1px solid rgba(239,68,68,0.3);
    border-left: 3px solid #ef4444;
    border-radius: 10px;
    padding: 1rem 1.2rem;
    margin: 0.5rem 0 1rem 0;
    font-size: 0.82rem;
    color: #fca5a5;
    animation: slideUp 0.3s ease both;
}
.warn-card {
    background: rgba(245,158,11,0.08);
    border: 1px solid rgba(245,158,11,0.25);
    border-left: 3px solid #f59e0b;
    border-radius: 10px;
    padding: 1rem 1.2rem;
    margin: 0.5rem 0 1rem 0;
    font-size: 0.82rem;
    color: #fcd34d;
    animation: slideUp 0.3s ease both;
}

/* ── Meeting title ── */
.meeting-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.8rem;
    font-weight: 800;
    color: #f5f3ff;
    animation: slideUp 0.6s ease both;
    line-height: 1.25;
}

/* ── Chat bubbles ── */
.bubble-user {
    background: rgba(124,58,237,0.18);
    border: 1px solid rgba(124,58,237,0.35);
    border-radius: 12px 12px 3px 12px;
    padding: 0.75rem 1rem;
    margin: 0.4rem 0 0.4rem 20%;
    font-size: 0.85rem;
    color: #e2e0f0;
    animation: slideLeft 0.3s ease both;
}
.bubble-ai {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 12px 12px 12px 3px;
    padding: 0.75rem 1rem;
    margin: 0.4rem 20% 0.4rem 0;
    font-size: 0.85rem;
    color: #c4c0d8;
    line-height: 1.7;
    animation: slideRight 0.3s ease both;
}
@keyframes slideLeft  { from { opacity:0; transform: translateX(15px); } to { opacity:1; transform:none; } }
@keyframes slideRight { from { opacity:0; transform: translateX(-15px); } to { opacity:1; transform:none; } }
.bubble-label { font-size:0.6rem; letter-spacing:0.12em; text-transform:uppercase; margin-bottom:0.2rem; }
.bl-user { color:#a78bfa; text-align:right; }
.bl-ai   { color:#60a5fa; }

/* ── Expander ── */
[data-testid="stExpander"] {
    background: rgba(255,255,255,0.02) !important;
    border: 1px solid rgba(255,255,255,0.07) !important;
    border-radius: 10px !important;
}

/* ── Progress / spinner ── */
[data-testid="stSpinner"] > div { border-top-color: #7c3aed !important; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width:4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(124,58,237,0.4); border-radius:2px; }

/* ── Staggered card delays ── */
.card:nth-child(1) { animation-delay: 0.05s; }
.card:nth-child(2) { animation-delay: 0.15s; }
.card:nth-child(3) { animation-delay: 0.25s; }
.card:nth-child(4) { animation-delay: 0.35s; }

/* ── Shimmer loading bar ── */
.shimmer {
    height: 4px;
    background: linear-gradient(90deg, transparent, #7c3aed, #60a5fa, transparent);
    background-size: 200% 100%;
    animation: shimmer 1.5s infinite;
    border-radius: 2px;
    margin-bottom: 1.5rem;
}
@keyframes shimmer { 0%{background-position:200% 0} 100%{background-position:-200% 0} }

/* ── Glow dot ── */
.glow-dot {
    display: inline-block;
    width: 8px; height: 8px;
    background: #10b981;
    border-radius: 50%;
    box-shadow: 0 0 8px #10b981;
    animation: blink 1.5s infinite;
    margin-right: 6px;
    vertical-align: middle;
}
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0.3} }

/* ── Debug info ── */
.debug-info {
    font-size: 0.65rem;
    color: #3d3a52;
    font-family: 'DM Mono', monospace;
    padding: 0.3rem 0;
}
</style>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────
for k, v in [("result", None), ("chat_history", []), ("processed", False)]:
    if k not in st.session_state:
        st.session_state[k] = v

# ── Sidebar ───────────────────────────────────────────────────────────────
with st.sidebar:
    if LOTTIE_OK and LOTTIE_CHAT:
        st_lottie(LOTTIE_CHAT, height=160, key="sidebar_anim")
    st.markdown("### ⚙️ Settings")
    language = st.selectbox("Language", ["english", "hinglish"])
    st.markdown("---")
    st.markdown("""
    <div style="font-size:0.75rem; color:#6b6880; line-height:1.8;">
    <b style="color:#a78bfa;">english</b> → Whisper (local)<br>
    <b style="color:#a78bfa;">hinglish</b> → Sarvam AI
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    if st.session_state.processed:
        st.markdown(
            '<span class="glow-dot"></span>'
            '<span style="font-size:0.75rem;color:#34d399;">Video processed</span>',
            unsafe_allow_html=True,
        )
        # ── Debug info in sidebar ─────────────────────────────────────────
        if st.session_state.result:
            tlen = len(st.session_state.result.get("transcript", ""))
            st.markdown(
                f'<div class="debug-info">📊 Transcript: {tlen} chars</div>',
                unsafe_allow_html=True,
            )
    st.markdown("---")
    st.caption("Built with Streamlit · Whisper · LangChain · Mistral")

# ── Hero ──────────────────────────────────────────────────────────────────
hero_col, anim_col = st.columns([3, 1])
with hero_col:
    st.markdown('<div class="badge">✦ AI Video Assistant</div>', unsafe_allow_html=True)
    st.markdown('<h1 class="hero-title">Understand Any Video<br>In Seconds</h1>', unsafe_allow_html=True)
    st.markdown('<p class="hero-sub">Transcribe · Summarize · Extract Insights · Chat</p>', unsafe_allow_html=True)
with anim_col:
    if LOTTIE_OK and LOTTIE_HERO:
        st_lottie(LOTTIE_HERO, height=180, key="hero_anim")

st.markdown("<br>", unsafe_allow_html=True)

# ── Input ─────────────────────────────────────────────────────────────────
inp_col, btn_col = st.columns([5, 1])
with inp_col:
    source = st.text_input(
        "source",
        placeholder="🔗  YouTube URL  or  /path/to/audio.mp3",
        label_visibility="collapsed",
    )
with btn_col:
    run = st.button("▶  Analyze", use_container_width=True)

# ── Helper: safe HTML escape ──────────────────────────────────────────────
def safe_html(text: str) -> str:
    """Escape LLM output before injecting into HTML to prevent XSS."""
    return html.escape(str(text)).replace("\n", "<br>")

# ── Processing ────────────────────────────────────────────────────────────
if run and source:
    st.session_state.processed = False
    st.session_state.result = None
    st.session_state.chat_history = []

    proc_col, _ = st.columns([1, 2])
    with proc_col:
        if LOTTIE_OK and LOTTIE_PROC:
            st_lottie(LOTTIE_PROC, height=200, key="proc_anim")

    st.markdown('<div class="shimmer"></div>', unsafe_allow_html=True)

    with st.spinner("Processing — this may take a few minutes…"):
        try:
            from Utils.audio_processor import process_input
            from core.transcriber import transcribe_all
            from core.summerize import summarize, generate_title
            from core.extractor import extract_action_items, extract_key_decisions, extract_questions
            from core.rag_engine import build_rag_chain

            # ── FIX 1: Guard empty audio chunks ───────────────────────────
            chunks = process_input(source)
            if not chunks:
                st.markdown(
                    '<div class="error-card">'
                    '❌ <b>Could not extract audio.</b><br>'
                    'Possible reasons: video is private, has no audio track, '
                    'URL is invalid, or the file path does not exist.'
                    '</div>',
                    unsafe_allow_html=True,
                )
                st.stop()

            # ── FIX 2: Guard empty transcript ─────────────────────────────
            transcript = transcribe_all(chunks, language)
            if not transcript or len(transcript.strip()) < 10:
                st.markdown(
                    '<div class="error-card">'
                    '❌ <b>Transcription returned empty.</b><br>'
                    'The video may have no speech, subtitles are disabled, '
                    'or the selected language does not match the audio.'
                    '</div>',
                    unsafe_allow_html=True,
                )
                st.stop()

            # ── All clear — run the rest of the pipeline ──────────────────
            title     = generate_title(transcript)
            summary   = summarize(transcript)
            actions   = extract_action_items(transcript)
            decisions = extract_key_decisions(transcript)
            questions = extract_questions(transcript)
            rag_chain = build_rag_chain(transcript)

            st.session_state.result = dict(
                title=title,
                transcript=transcript,
                summary=summary,
                action_items=actions,
                key_decisions=decisions,
                open_questions=questions,
                rag_chain=rag_chain,
            )
            st.session_state.processed = True

        except Exception as e:
            st.markdown(
                f'<div class="error-card">❌ <b>Unexpected error:</b><br>{html.escape(str(e))}</div>',
                unsafe_allow_html=True,
            )

elif run:
    st.markdown(
        '<div class="warn-card">⚠️ Please enter a YouTube URL or file path first.</div>',
        unsafe_allow_html=True,
    )

# ── Results ───────────────────────────────────────────────────────────────
if st.session_state.result:
    r = st.session_state.result

    # Done animation + title
    done_c, title_c = st.columns([1, 4])
    with done_c:
        if LOTTIE_OK and LOTTIE_DONE:
            st_lottie(LOTTIE_DONE, height=100, key="done_anim", loop=False)
    with title_c:
        st.markdown(
            f'<div class="meeting-title">📌 {safe_html(r["title"])}</div>',
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Tabs ──────────────────────────────────────────────────────────────
    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        ["📋 Summary", "✅ Actions", "🔑 Decisions", "❓ Questions", "📝 Transcript"]
    )

    with tab1:
        st.markdown(f"""
        <div class="card card-accent-purple">
            <div class="section-header sh-purple">📋 Meeting Summary</div>
            <div style="font-size:0.87rem;line-height:1.85;color:#c4c0d8;">
                {safe_html(r['summary'])}
            </div>
        </div>""", unsafe_allow_html=True)

    with tab2:
        st.markdown(f"""
        <div class="card card-accent-green">
            <div class="section-header sh-green">✅ Action Items</div>
            <div style="font-size:0.87rem;line-height:1.85;color:#c4c0d8;">
                {safe_html(r['action_items'])}
            </div>
        </div>""", unsafe_allow_html=True)

    with tab3:
        st.markdown(f"""
        <div class="card card-accent-blue">
            <div class="section-header sh-blue">🔑 Key Decisions</div>
            <div style="font-size:0.87rem;line-height:1.85;color:#c4c0d8;">
                {safe_html(r['key_decisions'])}
            </div>
        </div>""", unsafe_allow_html=True)

    with tab4:
        st.markdown(f"""
        <div class="card card-accent-orange">
            <div class="section-header sh-orange">❓ Open Questions</div>
            <div style="font-size:0.87rem;line-height:1.85;color:#c4c0d8;">
                {safe_html(r['open_questions'])}
            </div>
        </div>""", unsafe_allow_html=True)

    with tab5:
        st.text_area(
            "Transcript",
            value=r["transcript"],
            height=320,
            label_visibility="collapsed",
        )

    # ── Chat ──────────────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        '<div class="section-header sh-pink" style="font-size:0.8rem;">💬 Chat with this Video</div>',
        unsafe_allow_html=True,
    )

    chat_anim_col, _ = st.columns([1, 5])
    with chat_anim_col:
        if LOTTIE_OK and LOTTIE_CHAT:
            st_lottie(LOTTIE_CHAT, height=80, key="chat_icon")

    # ── FIX 3: Form FIRST, then history below it (no flash) ───────────────
    with st.form("chat_form", clear_on_submit=True):
        q_col, s_col = st.columns([5, 1])
        with q_col:
            question = st.text_input(
                "q",
                placeholder="Ask anything about this video…",
                label_visibility="collapsed",
            )
        with s_col:
            send = st.form_submit_button("Send ➤", use_container_width=True)

    # Handle submission before rendering history
    if send and question:
        from core.rag_engine import ask_question
        with st.spinner("Thinking…"):
            try:
                answer = ask_question(r["rag_chain"], question)
            except Exception as e:
                answer = f"⚠️ Error: {html.escape(str(e))}"
        st.session_state.chat_history.append({"role": "user",      "content": question})
        st.session_state.chat_history.append({"role": "assistant", "content": answer})
        st.rerun()

    # Render chat history below the input
    for msg in st.session_state.chat_history:
        if msg["role"] == "user":
            st.markdown(
                f'<div class="bubble-label bl-user">You</div>'
                f'<div class="bubble-user">{safe_html(msg["content"])}</div>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f'<div class="bubble-label bl-ai">Assistant</div>'
                f'<div class="bubble-ai">{safe_html(msg["content"])}</div>',
                unsafe_allow_html=True,
            )

else:
    # Empty state
    empty_col1, empty_col2, empty_col3 = st.columns([1, 2, 1])
    with empty_col2:
        if LOTTIE_OK and LOTTIE_EMPTY:
            st_lottie(LOTTIE_EMPTY, height=220, key="empty_anim")
        st.markdown("""
        <div style="text-align:center; color:#3d3a52; font-size:0.8rem; letter-spacing:0.1em;">
            Enter a URL above and click Analyze to get started
        </div>
        """, unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("---")
st.caption("🎬 AI Video Assistant · Powered by Whisper + LangChain + Mistral")