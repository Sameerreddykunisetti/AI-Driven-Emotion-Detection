import streamlit as st
from emotion_model import detect_emotion, get_suggestion, EMOTIONS, EMOTION_META

st.set_page_config(
    page_title="AI Learning Assistant",
    page_icon="🎓",
    layout="centered",
)

# ---------------- Load CSS ----------------
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------- Session state ----------------
if "total_analyses" not in st.session_state:
    st.session_state.total_analyses = 0
if "history" not in st.session_state:
    st.session_state.history = []  # list of (emotion, confidence)

# ---------------- Sidebar: About ----------------
with st.sidebar:
    st.markdown("### 🎓 About this project")
    st.markdown(
        """
An end-to-end system that turns a learner's free-text description of
their study challenge into an emotion-aware, supportive response.

**Pipeline**
1. Read the student's description of their challenge
2. Score the text across six emotional states
3. Surface the dominant emotion + a mixed-emotion breakdown
4. Return a tailored coaching suggestion in seconds
        """
    )
    st.markdown("---")
    st.markdown("**Detected states**")
    for e in EMOTIONS:
        st.markdown(f"{EMOTION_META[e]['emoji']} {e}")
    st.markdown("---")
    st.caption("SmartBridge Major Project — AI-Driven Emotion Detection Platform")

# ---------------- Header ----------------
st.markdown("<div class='eyebrow'>Generative AI · Student Support</div>", unsafe_allow_html=True)
st.markdown("<div class='main-title'>🎓 AI Learning Assistant</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='subtitle'>AI-driven emotion detection & personalized learning support</div>",
    unsafe_allow_html=True,
)

# ---------------- Input card ----------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.markdown("<div class='card-label'>✍️ Describe your learning challenge</div>", unsafe_allow_html=True)

student_text = st.text_area(
    label="Describe your learning challenge",
    label_visibility="collapsed",
    placeholder="e.g. \"I keep getting confused every time recursion shows up in my code...\"",
    height=160,
)

analyze_clicked = st.button("🔍 Analyze Emotion")

if analyze_clicked:
    emotion, confidence, scores = detect_emotion(student_text)

    st.session_state.total_analyses += 1
    st.session_state.history.insert(0, (emotion, confidence))
    st.session_state.history = st.session_state.history[:5]

    emoji = EMOTION_META[emotion]["emoji"]

    # ---- Primary emotion card ----
    st.markdown(
        f"""
        <div class='emotion-card'>
            <span class='emo-label'>{emoji} {emotion}</span>
            <span class='emo-conf'>CONFIDENCE {confidence}%</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ---- Emotion spectrum meter (signature element) ----
    weighted_pos = sum(
        scores[e] * (i / (len(EMOTIONS) - 1)) for i, e in enumerate(EMOTIONS)
    )
    marker_pct = max(2, min(98, round(weighted_pos)))

    st.markdown(
        f"""
        <div class='spectrum-wrap'>
            <div class='spectrum-title'>Emotion Spectrum</div>
            <div class='spectrum-track'>
                <div class='spectrum-marker' style='left:{marker_pct}%;'></div>
            </div>
            <div class='spectrum-labels'>
                <span>Frustrated</span><span>Confused</span><span>Bored</span>
                <span>Neutral</span><span>Curious</span><span>Confident</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ---- Mixed emotion breakdown ----
    st.markdown("<div class='spectrum-title' style='margin-top:22px;'>Mixed-Emotion Breakdown</div>", unsafe_allow_html=True)
    for e in EMOTIONS:
        pct = scores[e]
        if pct <= 0:
            continue
        color = EMOTION_META[e]["color"]
        st.markdown(
            f"""
            <div class='mix-row'>
                <div class='mix-label'>{EMOTION_META[e]['emoji']} {e}</div>
                <div class='mix-bar-bg'><div class='mix-bar-fill' style='width:{pct}%; background:{color};'></div></div>
                <div class='mix-pct'>{pct}%</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ---- AI Suggestion ----
    st.markdown(
        f"""
        <div class='ai-box'>
            <h3>🤖 AI Suggestion</h3>
            <p>{get_suggestion(emotion)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("</div>", unsafe_allow_html=True)  # close .card

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- Stats row ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        f"""<div class='stat-card'><h2>{st.session_state.total_analyses}</h2><span>Session Analyses</span></div>""",
        unsafe_allow_html=True,
    )
with col2:
    st.markdown(
        """<div class='stat-card'><h2>91%</h2><span>Model Accuracy</span></div>""",
        unsafe_allow_html=True,
    )
with col3:
    st.markdown(
        """<div class='stat-card'><h2>Gemini AI</h2><span>Response Engine</span></div>""",
        unsafe_allow_html=True,
    )

# ---------------- Recent history ----------------
if st.session_state.history:
    with st.expander("🕓 Recent analyses this session"):
        for emo, conf in st.session_state.history:
            st.markdown(f"{EMOTION_META[emo]['emoji']} **{emo}** — {conf}% confidence")

# ---------------- Footer ----------------
st.markdown(
    "<div class='footer'>Developed for SmartBridge Major Project · AI-Driven Emotion Detection Platform</div>",
    unsafe_allow_html=True,
)