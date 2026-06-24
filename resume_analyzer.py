import streamlit as st
import fitz  # PyMuPDF
import requests
import json
from pathlib import Path

# ─── PAGE CONFIG ─────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Resume Analyzer",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CUSTOM CSS ──────────────────────────────────────────────────────────────

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Dark background */
.stApp {
    background-color: #0d0f14;
    color: #e2e8f0;
}

/* Hide Streamlit branding */
#MainMenu, footer, header { visibility: hidden; }

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #111318;
    border-right: 1px solid #1e2130;
}

[data-testid="stSidebar"] .stMarkdown h1,
[data-testid="stSidebar"] .stMarkdown h2,
[data-testid="stSidebar"] .stMarkdown h3 {
    color: #a78bfa;
}

/* Metric cards */
.metric-card {
    background: #161922;
    border: 1px solid #1e2538;
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 12px;
}

.metric-label {
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #64748b;
    margin-bottom: 6px;
}

.metric-value {
    font-size: 28px;
    font-weight: 700;
    color: #e2e8f0;
    line-height: 1;
}

/* Score bar */
.score-bar-wrap {
    background: #1e2538;
    border-radius: 6px;
    height: 10px;
    width: 100%;
    margin: 10px 0 6px;
    overflow: hidden;
}

.score-bar-fill {
    height: 10px;
    border-radius: 6px;
    transition: width 0.8s ease;
}

/* Skill chips */
.skill-chip {
    display: inline-block;
    background: #1a1f35;
    border: 1px solid #2d3561;
    color: #818cf8;
    font-size: 12px;
    font-weight: 500;
    font-family: 'JetBrains Mono', monospace;
    padding: 4px 12px;
    border-radius: 20px;
    margin: 3px;
}

/* Achievement row */
.ach-row {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    padding: 10px 0;
    border-bottom: 1px solid #1a1f2e;
    color: #cbd5e1;
    font-size: 14px;
    line-height: 1.5;
}
.ach-dot {
    width: 7px;
    height: 7px;
    min-width: 7px;
    border-radius: 50%;
    background: #34d399;
    margin-top: 6px;
}

/* Red flag row */
.flag-row {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    padding: 10px 0;
    border-bottom: 1px solid #1a1f2e;
    color: #fca5a5;
    font-size: 14px;
    line-height: 1.5;
}
.flag-dot {
    width: 7px;
    height: 7px;
    min-width: 7px;
    border-radius: 50%;
    background: #f87171;
    margin-top: 6px;
}

/* Junk chips */
.junk-chip {
    display: inline-block;
    background: #1f1510;
    border: 1px solid #3d2010;
    color: #9a6440;
    font-size: 12px;
    padding: 3px 10px;
    border-radius: 20px;
    margin: 3px;
    text-decoration: line-through;
    text-decoration-color: #7c4a28;
}

/* Section headers */
.section-header {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #475569;
    margin: 28px 0 14px;
    padding-bottom: 8px;
    border-bottom: 1px solid #1e2538;
}

/* Summary box */
.summary-box {
    background: #13171f;
    border-left: 3px solid #6366f1;
    padding: 16px 20px;
    border-radius: 0 8px 8px 0;
    color: #94a3b8;
    font-size: 14px;
    line-height: 1.7;
    margin: 4px 0;
}

/* Upload area */
[data-testid="stFileUploader"] {
    background: #111318;
    border: 2px dashed #1e2538;
    border-radius: 12px;
    padding: 8px;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    padding: 10px 24px;
    width: 100%;
    transition: opacity 0.2s;
}
.stButton > button:hover {
    opacity: 0.85;
    color: white;
    border: none;
}

/* Input fields */
.stTextInput > div > input,
.stSelectbox > div > div,
.stTextArea > div > textarea {
    background: #161922 !important;
    border: 1px solid #1e2538 !important;
    border-radius: 8px !important;
    color: #e2e8f0 !important;
}

/* Chat messages */
.chat-user {
    background: #1a1f35;
    border-radius: 12px 12px 4px 12px;
    padding: 12px 16px;
    margin: 8px 0;
    color: #e2e8f0;
    font-size: 14px;
    text-align: right;
}
.chat-ai {
    background: #111318;
    border: 1px solid #1e2538;
    border-radius: 12px 12px 12px 4px;
    padding: 12px 16px;
    margin: 8px 0;
    color: #94a3b8;
    font-size: 14px;
}

/* Edu card */
.edu-card {
    background: #0f1520;
    border: 1px solid #1a2540;
    border-radius: 10px;
    padding: 16px 20px;
    margin-top: 4px;
}

/* Status dot */
.status-online { color: #34d399; }
.status-offline { color: #f87171; }
</style>
""", unsafe_allow_html=True)


# ─── OLLAMA HELPERS ───────────────────────────────────────────────────────────

OLLAMA_BASE = "http://localhost:11434"

@st.cache_data(ttl=10)
def check_ollama():
    try:
        r = requests.get(f"{OLLAMA_BASE}/api/tags", timeout=3)
        return r.status_code == 200
    except:
        return False

@st.cache_data(ttl=30)
def list_models():
    try:
        r = requests.get(f"{OLLAMA_BASE}/api/tags", timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return models if models else ["llama3"]
    except:
        return ["llama3"]

def ollama_generate(prompt, model, max_tokens=2000):
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.2, "num_predict": max_tokens}
    }
    r = requests.post(f"{OLLAMA_BASE}/api/generate", json=payload, timeout=180)
    r.raise_for_status()
    return r.json().get("response", "").strip()


# ─── PDF EXTRACTION ───────────────────────────────────────────────────────────

def extract_text(uploaded_file):
    ext = Path(uploaded_file.name).suffix.lower()
    if ext == ".pdf":
        doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
        text = "\n".join(page.get_text("text") for page in doc)
        doc.close()
        return text.strip()
    else:
        return uploaded_file.read().decode("utf-8", errors="ignore").strip()


# ─── PROMPTS ──────────────────────────────────────────────────────────────────

def analysis_prompt(resume_text, job_title=""):
    job_ctx = f"\nTarget Job: {job_title}" if job_title else ""
    return f"""You are a senior technical recruiter. Analyze this resume and extract ONLY what matters. Ignore all fluff and filler.{job_ctx}

RESUME:
\"\"\"
{resume_text[:4000]}
\"\"\"

Return ONLY a raw JSON object. No markdown, no explanation, no extra text. Just JSON:

{{
  "candidate_name": "full name or Unknown",
  "years_of_experience": number or null,
  "current_or_last_title": "job title",
  "core_skills": ["real technical skills only", "max 12"],
  "achievements": ["quantified achievement with numbers/impact", "list all you find"],
  "education": {{"degree": "...", "field": "...", "institution": "..."}},
  "red_flags": ["specific issues found like job hopping, gaps, vague claims, no metrics"],
  "signal_score": number from 1 to 10,
  "signal_score_reason": "one sentence why this score",
  "summary": "2-3 sentence brutally honest recruiter assessment",
  "junk_detected": ["vague buzzwords found like synergy, results-driven, team player, etc"]
}}"""

def qa_prompt(resume_text, question):
    return f"""You are analyzing a resume. Answer directly and concisely in 2-4 sentences. No fluff.

RESUME:
\"\"\"
{resume_text[:4000]}
\"\"\"

QUESTION: {question}"""


# ─── SCORE COLOR ──────────────────────────────────────────────────────────────

def score_color(score):
    if score <= 3: return "#f87171", "#3d1515"
    if score <= 5: return "#fb923c", "#3d2010"
    if score <= 7: return "#facc15", "#3d3510"
    return "#34d399", "#0f3d25"


# ─── SIDEBAR ─────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("## 🔍 Resume Analyzer")
    st.markdown("---")

    online = check_ollama()
    status = "● Online" if online else "● Offline"
    color_class = "status-online" if online else "status-offline"
    st.markdown(f'<span class="{color_class}">**Ollama** {status}</span>', unsafe_allow_html=True)

    if not online:
        st.error("Ollama not running.\n\n`ollama serve`")

    st.markdown("### Model")
    models = list_models()
    selected_model = st.selectbox("", models, label_visibility="collapsed")

    st.markdown("### Target Job *(optional)*")
    job_title = st.text_input("", placeholder="e.g. Senior Python Dev", label_visibility="collapsed")

    st.markdown("---")
    st.markdown("""
**Setup**
1. [Download Ollama](https://ollama.com)
2. `ollama pull llama3`
3. `ollama serve`

**Signal Score**
- **8-10** Strong candidate
- **6-7** Solid, verify gaps
- **4-5** Needs screening
- **1-3** Weak signal
    """)


# ─── MAIN AREA ────────────────────────────────────────────────────────────────

st.markdown('<h1 style="font-size:28px; font-weight:700; color:#e2e8f0; margin-bottom:4px;">Resume Analyzer</h1>', unsafe_allow_html=True)
st.markdown('<p style="color:#475569; font-size:14px; margin-bottom:28px;">Cut through the fluff. See what actually matters.</p>', unsafe_allow_html=True)

uploaded = st.file_uploader("Drop a resume", type=["pdf", "txt", "md"], label_visibility="collapsed")

if uploaded:
    if "resume_text" not in st.session_state or st.session_state.get("last_file") != uploaded.name:
        st.session_state.resume_text = extract_text(uploaded)
        st.session_state.last_file = uploaded.name
        st.session_state.analysis = None
        st.session_state.chat = []

    resume_text = st.session_state.resume_text

    if len(resume_text) < 80:
        st.error("Could not extract readable text from this file.")
        st.stop()

    # Analyze button
    col_btn, col_info = st.columns([2, 5])
    with col_btn:
        analyze_clicked = st.button("Analyze Resume", disabled=not online)
    with col_info:
        st.markdown(f'<p style="color:#475569; font-size:13px; padding-top:10px;">📄 {uploaded.name} &nbsp;·&nbsp; {len(resume_text):,} chars extracted</p>', unsafe_allow_html=True)

    if analyze_clicked:
        with st.spinner(f"Analyzing with {selected_model}..."):
            raw = ollama_generate(analysis_prompt(resume_text, job_title), selected_model)
        try:
            s = raw.find("{"); e = raw.rfind("}") + 1
            st.session_state.analysis = json.loads(raw[s:e])
        except:
            st.error("Model returned unexpected output. Try again or use a different model.")
            with st.expander("Raw output"):
                st.code(raw)
            st.stop()

    # ── RESULTS ──────────────────────────────────────────────────────────────
    if st.session_state.get("analysis"):
        d = st.session_state.analysis
        score = d.get("signal_score", 0)
        fg, bg = score_color(score)

        st.markdown("---")

        # Top metrics row
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Candidate</div>
                <div class="metric-value" style="font-size:18px;">{d.get('candidate_name','—')}</div>
            </div>""", unsafe_allow_html=True)
        with c2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Last Title</div>
                <div class="metric-value" style="font-size:16px;">{d.get('current_or_last_title','—')}</div>
            </div>""", unsafe_allow_html=True)
        with c3:
            yoe = d.get('years_of_experience')
            yoe_str = f"{yoe} yrs" if yoe else "N/A"
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Experience</div>
                <div class="metric-value">{yoe_str}</div>
            </div>""", unsafe_allow_html=True)
        with c4:
            bar_w = score * 10
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Signal Score</div>
                <div class="metric-value" style="color:{fg};">{score}<span style="font-size:16px; color:#475569;">/10</span></div>
                <div class="score-bar-wrap"><div class="score-bar-fill" style="width:{bar_w}%; background:{fg};"></div></div>
                <div style="font-size:11px; color:#475569;">{d.get('signal_score_reason','')}</div>
            </div>""", unsafe_allow_html=True)

        # Two column layout
        left, right = st.columns([3, 2])

        with left:
            # Skills
            skills = d.get("core_skills", [])
            if skills:
                st.markdown('<div class="section-header">⚡ Core Skills</div>', unsafe_allow_html=True)
                chips = "".join(f'<span class="skill-chip">{s}</span>' for s in skills)
                st.markdown(f'<div style="margin-bottom:8px;">{chips}</div>', unsafe_allow_html=True)

            # Achievements
            achievements = d.get("achievements", [])
            st.markdown('<div class="section-header">📈 Quantified Achievements</div>', unsafe_allow_html=True)
            if achievements:
                rows = "".join(f'<div class="ach-row"><div class="ach-dot"></div><div>{a}</div></div>' for a in achievements)
                st.markdown(rows, unsafe_allow_html=True)
            else:
                st.markdown('<p style="color:#f87171; font-size:13px;">⚠ No quantified achievements found — major red flag.</p>', unsafe_allow_html=True)

            # Summary
            summary = d.get("summary", "")
            if summary:
                st.markdown('<div class="section-header">📋 Honest Assessment</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="summary-box">{summary}</div>', unsafe_allow_html=True)

        with right:
            # Red flags
            flags = d.get("red_flags", [])
            if flags:
                st.markdown('<div class="section-header">🚩 Red Flags</div>', unsafe_allow_html=True)
                rows = "".join(f'<div class="flag-row"><div class="flag-dot"></div><div>{f}</div></div>' for f in flags)
                st.markdown(rows, unsafe_allow_html=True)

            # Junk detected
            junk = d.get("junk_detected", [])
            if junk:
                st.markdown('<div class="section-header">🗑 Fluff Detected</div>', unsafe_allow_html=True)
                chips = "".join(f'<span class="junk-chip">{j}</span>' for j in junk[:10])
                st.markdown(f'<div>{chips}</div>', unsafe_allow_html=True)

            # Education
            edu = d.get("education", {})
            if edu and any(edu.values()):
                st.markdown('<div class="section-header">🎓 Education</div>', unsafe_allow_html=True)
                st.markdown(f"""
                <div class="edu-card">
                    <div style="color:#e2e8f0; font-weight:600; font-size:14px;">{edu.get('degree','')} in {edu.get('field','')}</div>
                    <div style="color:#64748b; font-size:13px; margin-top:4px;">{edu.get('institution','')}</div>
                </div>""", unsafe_allow_html=True)

        # ── Q&A CHAT ─────────────────────────────────────────────────────────
        st.markdown("---")
        st.markdown('<div class="section-header">💬 Ask About This Resume</div>', unsafe_allow_html=True)

        # Chat history
        for msg in st.session_state.chat:
            if msg["role"] == "user":
                st.markdown(f'<div class="chat-user">{msg["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="chat-ai">{msg["content"]}</div>', unsafe_allow_html=True)

        # Quick question buttons
        quick_qs = [
            "Is this candidate worth interviewing?",
            "What skills are missing for a senior role?",
            "How strong is this candidate's technical background?",
            "Any signs of exaggeration or dishonesty?",
        ]
        cols = st.columns(2)
        for i, q in enumerate(quick_qs):
            with cols[i % 2]:
                if st.button(q, key=f"quick_{i}"):
                    with st.spinner("Thinking..."):
                        ans = ollama_generate(qa_prompt(resume_text, q), selected_model, max_tokens=400)
                    st.session_state.chat.append({"role": "user", "content": q})
                    st.session_state.chat.append({"role": "ai", "content": ans})
                    st.rerun()

        # Custom question
        with st.form("chat_form", clear_on_submit=True):
            q_col, btn_col = st.columns([5, 1])
            with q_col:
                user_q = st.text_input("", placeholder="Ask anything about this candidate...", label_visibility="collapsed")
            with btn_col:
                submitted = st.form_submit_button("Ask")
            if submitted and user_q.strip():
                with st.spinner("Thinking..."):
                    ans = ollama_generate(qa_prompt(resume_text, user_q), selected_model, max_tokens=400)
                st.session_state.chat.append({"role": "user", "content": user_q})
                st.session_state.chat.append({"role": "ai", "content": ans})
                st.rerun()

else:
    # Empty state
    st.markdown("""
    <div style="text-align:center; padding:80px 20px; color:#2d3748;">
        <div style="font-size:56px; margin-bottom:20px;">📄</div>
        <div style="font-size:18px; font-weight:600; color:#374151; margin-bottom:10px;">Drop a resume to get started</div>
        <div style="font-size:14px; color:#4b5563;">Supports PDF and TXT · Powered by Ollama (local, free)</div>
    </div>
    """, unsafe_allow_html=True) 