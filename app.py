import streamlit as st
import pandas as pd
import time

from utils.model_utils import load_model, predict_sentiment, get_confidence
from utils.face_detection import detect_face
from utils.resume_parser import extract_text
from utils.question_generator import generate_questions

from auth import create_token
from database import create_tables, add_user, login_user, save_result, get_user_results

st.set_page_config(
    page_title="InterviewAI Pro",
    layout="wide",
    initial_sidebar_state="expanded",
    page_icon="🎯"
)

# ─────────────────────────────────────────────
#  PREMIUM UI STYLES
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body, .stApp {
    background: #050810 !important;
    color: #e8eaf0 !important;
    font-family: 'DM Sans', sans-serif !important;
}

.stApp::before {
    content: '';
    position: fixed;
    inset: 0;
    background:
        radial-gradient(ellipse 80% 60% at 20% 10%, rgba(99,102,241,.18) 0%, transparent 60%),
        radial-gradient(ellipse 60% 50% at 80% 80%, rgba(16,185,129,.12) 0%, transparent 55%),
        radial-gradient(ellipse 50% 40% at 60% 30%, rgba(245,158,11,.07) 0%, transparent 50%);
    pointer-events: none;
    z-index: 0;
}

section[data-testid="stSidebar"] {
    background: rgba(10,12,24,.95) !important;
    border-right: 1px solid rgba(99,102,241,.2) !important;
}
section[data-testid="stSidebar"] * { color: #e8eaf0 !important; }

section[data-testid="stSidebar"] input {
    background: rgba(255,255,255,.05) !important;
    border: 1px solid rgba(99,102,241,.3) !important;
    border-radius: 10px !important;
    color: #fff !important;
    padding: 10px 14px !important;
}

.stButton > button {
    background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 12px 28px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    transition: all .25s ease !important;
    box-shadow: 0 4px 20px rgba(99,102,241,.3) !important;
    width: 100% !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 30px rgba(99,102,241,.5) !important;
}

textarea {
    background: rgba(255,255,255,.04) !important;
    border: 1px solid rgba(99,102,241,.25) !important;
    border-radius: 14px !important;
    color: #e8eaf0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 15px !important;
    padding: 14px !important;
}
textarea:focus {
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 3px rgba(99,102,241,.15) !important;
}

[data-testid="stFileUploader"] {
    background: rgba(99,102,241,.06) !important;
    border: 2px dashed rgba(99,102,241,.35) !important;
    border-radius: 18px !important;
    padding: 20px !important;
}

[data-testid="stMetric"] {
    background: rgba(99,102,241,.1) !important;
    border: 1px solid rgba(99,102,241,.25) !important;
    border-radius: 18px !important;
    padding: 20px 24px !important;
}
[data-testid="stMetricValue"] {
    font-family: 'Syne', sans-serif !important;
    font-size: 2.2rem !important;
    font-weight: 800 !important;
    color: #6366f1 !important;
}

.stProgress > div > div {
    background: linear-gradient(90deg, #6366f1, #10b981) !important;
    border-radius: 99px !important;
    height: 6px !important;
}
.stProgress > div {
    background: rgba(255,255,255,.06) !important;
    border-radius: 99px !important;
    height: 6px !important;
}

.hero-card {
    background: linear-gradient(135deg, rgba(99,102,241,.15), rgba(139,92,246,.08));
    border: 1px solid rgba(99,102,241,.25);
    border-radius: 24px;
    padding: 36px 40px;
    margin-bottom: 28px;
}
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 2.4rem;
    font-weight: 800;
    background: linear-gradient(135deg, #a5b4fc, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0 0 6px;
}
.hero-sub { color: #94a3b8; font-size: 15px; margin: 0; }

.q-card {
    background: linear-gradient(135deg, rgba(99,102,241,.12), rgba(16,185,129,.06));
    border: 1px solid rgba(99,102,241,.3);
    border-radius: 20px;
    padding: 28px 32px;
    margin: 20px 0;
}
.q-number {
    font-family: 'Syne', sans-serif;
    font-size: .8rem;
    font-weight: 700;
    color: #6366f1;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 8px;
}
.q-text { font-size: 1.2rem; font-weight: 500; color: #e2e8f0; line-height: 1.5; margin: 0; }

.section-label {
    font-family: 'Syne', sans-serif;
    font-size: .75rem;
    font-weight: 700;
    color: #6366f1;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    margin: 24px 0 10px;
}

.sb-logo {
    font-family: 'Syne', sans-serif;
    font-size: 1.3rem;
    font-weight: 800;
    background: linear-gradient(135deg, #a5b4fc, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 4px;
}
.sb-tagline { font-size: 11px; color: #64748b; margin-bottom: 24px; }

#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 2rem !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  INIT
# ─────────────────────────────────────────────
create_tables()
model, vectorizer = load_model()

# ─────────────────────────────────────────────
#  SIDEBAR AUTH
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sb-logo">InterviewAI Pro</div>', unsafe_allow_html=True)
    st.markdown('<div class="sb-tagline">AI-Powered Interview Coach</div>', unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("### 🔐 Authentication")

    menu = st.selectbox("Select Action", ["Login", "Sign Up"])

    if menu == "Sign Up":
        new_user = st.text_input("Choose Username", placeholder="johndoe")
        new_pass = st.text_input("Choose Password", type="password", placeholder="••••••••")
        if st.button("Create Account"):
            if new_user and new_pass:
                ok = add_user(new_user, new_pass)
                if ok:
                    st.success("✅ Account created! Please login.")
                else:
                    st.error("Username already taken.")
            else:
                st.warning("Fill all fields.")
    else:
        user_input = st.text_input("Username", placeholder="johndoe")
        pass_input = st.text_input("Password", type="password", placeholder="••••••••")
        if st.button("Login →"):
            result = login_user(user_input, pass_input)
            if result:
                st.session_state.user  = user_input
                st.session_state.token = create_token(user_input)
                st.rerun()
            else:
                st.error("Invalid credentials.")

    if "user" in st.session_state:
        st.markdown("---")
        st.markdown(f"**Logged in as:** `{st.session_state.user}`")
        if st.button("Logout"):
            for k in list(st.session_state.keys()):
                del st.session_state[k]
            st.rerun()

# ─────────────────────────────────────────────
#  LOGIN GATE
# ─────────────────────────────────────────────
if "user" not in st.session_state:
    st.markdown("""
    <div class="hero-card" style="text-align:center; padding:60px 40px;">
        <div class="hero-title" style="font-size:3rem;">InterviewAI Pro</div>
        <p class="hero-sub" style="font-size:1.1rem; margin-top:12px;">
            Upload your resume · Get AI questions · Get scored · Land the job.
        </p>
        <p style="color:#475569; margin-top:32px; font-size:13px;">← Login or Sign Up from the sidebar to begin</p>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# ─────────────────────────────────────────────
#  SESSION STATE
# ─────────────────────────────────────────────
defaults = {
    "questions": [],
    "current_q": 0,
    "answer_submitted": False,
    "last_score": None,
    "last_sentiment": None,
    "last_face": None,
    "last_feedback": "",
    "last_fb_color": "#6366f1",
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ─────────────────────────────────────────────
#  HERO HEADER
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="hero-card">
    <div class="hero-title">InterviewAI Pro</div>
    <p class="hero-sub">Resume-powered AI interviewer · NLP scoring · Live face analysis · Browser voice</p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  RESUME UPLOAD
# ─────────────────────────────────────────────
st.markdown('<div class="section-label">📄 Step 1 — Upload Resume</div>', unsafe_allow_html=True)
uploaded_file = st.file_uploader("Upload your resume (PDF or TXT)", type=["pdf", "txt"], label_visibility="collapsed")

if uploaded_file:
    resume_text = extract_text(uploaded_file)
    st.success("✅ Resume parsed successfully!")

    if st.button("⚡ Generate Interview Questions"):
        with st.spinner("Analyzing resume and crafting questions..."):
            time.sleep(0.6)
            st.session_state.questions        = generate_questions(resume_text)
            st.session_state.current_q        = 0
            st.session_state.answer_submitted = False
            st.session_state.last_score       = None
        st.rerun()

# ─────────────────────────────────────────────
#  INTERVIEW FLOW
# ─────────────────────────────────────────────
if st.session_state.questions:
    questions = st.session_state.questions
    idx       = st.session_state.current_q
    total     = len(questions)

    # guard: if all questions done show completion
    if idx >= total:
        st.success("🎉 Interview Complete! Scroll down to see your dashboard.")
    else:
        # ── progress ──
        st.markdown('<div class="section-label">📊 Progress</div>', unsafe_allow_html=True)
        st.progress((idx + 1) / total)
        st.markdown(f"<p style='color:#64748b; font-size:13px;'>Question {idx+1} of {total}</p>",
                    unsafe_allow_html=True)

        # ── question card ──
        st.markdown(f"""
        <div class="q-card">
            <div class="q-number">Question {idx+1}</div>
            <p class="q-text">{questions[idx]}</p>
        </div>
        """, unsafe_allow_html=True)

        # ── AI speaks the question ──
        safe_q = questions[idx].replace("'", "").replace('"', "")
        speak_js = f"""
        <script>
        function speakQ() {{
            window.speechSynthesis.cancel();
            var u = new SpeechSynthesisUtterance("{safe_q}");
            u.rate = 0.92; u.pitch = 1.05;
            var voices = window.speechSynthesis.getVoices();
            var pref = voices.find(v => v.name.includes('Google') && v.lang === 'en-US');
            if (pref) u.voice = pref;
            window.speechSynthesis.speak(u);
        }}
        </script>
        <button onclick="speakQ()" style="
            background:linear-gradient(135deg,#10b981,#059669);
            color:#fff;border:none;border-radius:12px;
            padding:11px 26px;font-size:14px;font-weight:600;
            cursor:pointer;font-family:'DM Sans',sans-serif;
            box-shadow:0 4px 20px rgba(16,185,129,.3);
            transition:all .2s;margin-bottom:16px;"
            onmouseover="this.style.transform='translateY(-2px)'"
            onmouseout="this.style.transform='translateY(0)'">
            🔊 &nbsp;Listen to Question
        </button>
        """
        st.components.v1.html(speak_js, height=65)

        # ── answer + face columns ──
        col_ans, col_face = st.columns([3, 2], gap="large")

        with col_ans:
            st.markdown('<div class="section-label">✍️ Step 2 — Your Answer</div>', unsafe_allow_html=True)

            # browser mic
            voice_html = """
            <div style="margin-bottom:10px;">
            <button id="startBtn" onclick="startRec()" style="
                background:linear-gradient(135deg,#6366f1,#8b5cf6);
                color:#fff;border:none;border-radius:10px;
                padding:10px 20px;font-size:13px;font-weight:600;
                cursor:pointer;margin-right:8px;font-family:'DM Sans',sans-serif;">
                🎤 Start Speaking
            </button>
            <button id="stopBtn" onclick="stopRec()" disabled style="
                background:rgba(239,68,68,.8);color:#fff;border:none;
                border-radius:10px;padding:10px 20px;font-size:13px;
                font-weight:600;cursor:pointer;font-family:'DM Sans',sans-serif;opacity:.5;">
                ⏹ Stop
            </button>
            <p id="recStatus" style="color:#94a3b8;font-size:12px;margin-top:8px;"></p>
            <div id="transcriptBox" style="
                background:rgba(99,102,241,.08);border:1px solid rgba(99,102,241,.2);
                border-radius:10px;padding:12px 16px;color:#c7d2fe;
                font-size:14px;margin-top:8px;min-height:40px;
                font-family:'DM Sans',sans-serif;"></div>
            </div>
            <script>
            let recog, finalText = '';
            function startRec() {
                var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
                if (!SR) { document.getElementById('recStatus').innerText='❌ Use Chrome'; return; }
                recog = new SR();
                recog.continuous = true; recog.interimResults = true; recog.lang = 'en-US';
                recog.onstart = () => {
                    document.getElementById('recStatus').innerText = '🔴 Recording...';
                    document.getElementById('startBtn').disabled = true;
                    document.getElementById('stopBtn').disabled = false;
                    document.getElementById('stopBtn').style.opacity = '1';
                };
                recog.onresult = (e) => {
                    let interim='', fin='';
                    for(let i=e.resultIndex;i<e.results.length;i++){
                        if(e.results[i].isFinal) fin+=e.results[i][0].transcript;
                        else interim+=e.results[i][0].transcript;
                    }
                    finalText+=fin;
                    document.getElementById('transcriptBox').innerText = finalText+interim;
                };
                recog.onerror = (e)=>{ document.getElementById('recStatus').innerText='⚠️ '+e.error; };
                recog.start();
            }
            function stopRec() {
                if(recog) recog.stop();
                document.getElementById('recStatus').innerText = '✅ Done — copy text above into the answer box';
                document.getElementById('startBtn').disabled = false;
                document.getElementById('stopBtn').disabled = true;
                document.getElementById('stopBtn').style.opacity = '0.5';
            }
            </script>
            """
            st.components.v1.html(voice_html, height=200)

            answer = st.text_area(
                "Answer box",
                height=150,
                placeholder="Speak above then paste here — or type directly...",
                label_visibility="collapsed"
            )

        with col_face:
            st.markdown('<div class="section-label">📷 Step 3 — Face Detection</div>', unsafe_allow_html=True)
            st.markdown("<p style='color:#64748b;font-size:13px;'>Keep face visible. +10 bonus points.</p>",
                        unsafe_allow_html=True)
            face_detected = detect_face()
            if face_detected:
                st.success("✅ Face detected — +10 pts")
            else:
                st.warning("⚠️ No face detected")

        # ── submit button ──
        st.markdown("")
        if not st.session_state.answer_submitted:
            if st.button("🚀 Submit Answer & Score"):
                if not answer or answer.strip() == "":
                    st.warning("Please enter your answer first.")
                else:
                    with st.spinner("Analyzing your response..."):
                        time.sleep(0.5)

                        # NLP scoring
                        prediction = predict_sentiment(answer, model, vectorizer)
                        confidence = get_confidence(answer, model, vectorizer)

                        score = int(confidence * 100)
                        if face_detected:
                            score += 10
                        score = min(score, 100)

                        # AI feedback
                        if score >= 80:
                            feedback = "Excellent answer! Strong confidence and clarity."
                            fb_color = "#10b981"
                        elif score >= 60:
                            feedback = "Good attempt. Add more specific examples to strengthen it."
                            fb_color = "#f59e0b"
                        else:
                            feedback = "Needs improvement. Be more structured and confident."
                            fb_color = "#ef4444"

                    st.session_state.answer_submitted = True
                    st.session_state.last_score       = score
                    st.session_state.last_sentiment   = prediction
                    st.session_state.last_face        = face_detected
                    st.session_state.last_feedback    = feedback
                    st.session_state.last_fb_color    = fb_color

                    save_result(st.session_state.user, questions[idx], answer, score)
                    st.rerun()   # rerun so result + Next button appear cleanly

        # ── results (shown after submit) ──
        if st.session_state.answer_submitted and st.session_state.last_score is not None:
            st.markdown("---")
            st.markdown('<div class="section-label">📊 Result</div>', unsafe_allow_html=True)

            r1, r2, r3 = st.columns(3)
            with r1:
                st.metric("Score", f"{st.session_state.last_score}/100")
            with r2:
                st.metric("Sentiment", st.session_state.last_sentiment.title())
            with r3:
                st.metric("Face", "Detected ✅" if st.session_state.last_face else "Not Detected ❌")

            st.markdown(f"""
            <div style="background:rgba(99,102,241,.08);
                 border-left:4px solid {st.session_state.last_fb_color};
                 border-radius:12px;padding:16px 20px;margin-top:12px;">
                <span style="color:{st.session_state.last_fb_color};font-weight:600;">AI Feedback: </span>
                <span style="color:#cbd5e1;">{st.session_state.last_feedback}</span>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("")

            # ── next / finish ──
            if idx + 1 < total:
                if st.button("➡ Next Question"):
                    st.session_state.current_q       += 1
                    st.session_state.answer_submitted = False
                    st.session_state.last_score       = None
                    st.rerun()
            else:
                st.balloons()
                st.success("🎉 Interview Complete! See your dashboard below.")
                if st.button("🔄 Start New Interview"):
                    st.session_state.questions        = []
                    st.session_state.current_q        = 0
                    st.session_state.answer_submitted = False
                    st.session_state.last_score       = None
                    st.rerun()

# ─────────────────────────────────────────────
#  DASHBOARD
# ─────────────────────────────────────────────
st.markdown("---")
st.markdown('<div class="section-label">📈 Performance Dashboard</div>', unsafe_allow_html=True)

if "user" in st.session_state:
    results = get_user_results(st.session_state.user)

    if results:
        import plotly.graph_objects as go

        df = pd.DataFrame(results, columns=["user", "question", "answer", "score"])

        d1, d2, d3 = st.columns(3)
        with d1:
            st.metric("Total Answers", len(df))
        with d2:
            st.metric("Average Score", f"{round(df['score'].mean(), 1)}/100")
        with d3:
            st.metric("Best Score", f"{df['score'].max()}/100")

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            y=df["score"],
            x=list(range(1, len(df) + 1)),
            mode="lines+markers",
            line=dict(color="#6366f1", width=2.5),
            marker=dict(size=8, color="#a5b4fc", line=dict(color="#6366f1", width=2)),
            fill="tozeroy",
            fillcolor="rgba(99,102,241,0.08)"
        ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#94a3b8", family="DM Sans"),
            xaxis=dict(title="Answer #", gridcolor="rgba(255,255,255,.04)", showline=False),
            yaxis=dict(title="Score", gridcolor="rgba(255,255,255,.06)", range=[0, 105]),
            margin=dict(l=0, r=0, t=20, b=0),
            height=280,
        )
        st.plotly_chart(fig, use_container_width=True)

        with st.expander("📋 View Answer History"):
            st.dataframe(
                df[["question", "answer", "score"]].rename(
                    columns={"question": "Question", "answer": "Answer", "score": "Score"}
                ),
                use_container_width=True
            )
    else:
        st.markdown(
            "<p style='color:#475569;font-size:14px;'>Complete your first interview to see analytics here.</p>",
            unsafe_allow_html=True
        )