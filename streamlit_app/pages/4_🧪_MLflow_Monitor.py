import streamlit as st
import os

# 🪙 Page Config
st.set_page_config(
    page_title="MLflow Monitor",
    page_icon="🪙",
    layout="wide",
    initial_sidebar_state="expanded"
)

from theme import apply_theme, hero, sidebar_links
apply_theme()

# ─── Sidebar ───────────────────────────────────────────────────────────────────
sidebar_links()

# ─── Header ───────────────────────────────────────────────────────────────────
hero("MLflow Model Monitor", "Track experiments, compare versions, monitor metrics.")

# Info Banner
st.markdown("""
<div class="info-banner">
    📡 Track your <span>experiment runs</span>, model metrics, and compare model versions in one place.
    Launch the <span>MLflow Tracking UI</span> directly from here to inspect every logged run — classification & regression.
    <div class="pill-row">
        <span class="pill">📊 Experiment Tracking</span>
        <span class="pill">🔁 Model Versioning</span>
        <span class="pill">📈 Metric Comparison</span>
        <span class="pill">🗂️ Run Registry</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ─── MLflow URI ────────────────────────────────────────────────────────────────
MLFLOW_URI = "http://127.0.0.1:5000"

st.markdown(f"""
<div class="uri-card">
    <div>
        <p class="uri-label">🚀 MLflow Tracking Server</p>
        <p class="uri-value">{MLFLOW_URI}</p>
    </div>
</div>
""", unsafe_allow_html=True)

# ─── Launch Button ─────────────────────────────────────────────────────────────
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("🧭 Launch MLflow in Browser", width="stretch"):
        os.system(f"start {MLFLOW_URI}")
        st.markdown("""
        <div style='text-align:center; color:#38bdf8; font-size:1rem; font-weight:600; margin-top:0.75rem;'>
            ✅ Attempting to open MLflow UI — make sure the server is running!
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# ─── Instructions Section ──────────────────────────────────────────────────────
with st.container(border=True, key="glass_1"):
    st.markdown('<p class="section-title">📌 How to Start the MLflow Server</p>', unsafe_allow_html=True)

    st.code("mlflow ui --backend-store-uri mlruns", language="bash")

    st.markdown("""
    <div style="margin-top: 1.5rem;">
        <div class="step-card">
            <div class="step-number">1</div>
            <p class="step-text">Open your <span>terminal</span> in the project root folder</p>
        </div>
        <div class="step-card">
            <div class="step-number">2</div>
            <p class="step-text">Run the command above — <span>mlflow ui --backend-store-uri mlruns</span></p>
        </div>
        <div class="step-card">
            <div class="step-number">3</div>
            <p class="step-text">MLflow UI will be available at <span>http://127.0.0.1:5000</span></p>
        </div>
        <div class="step-card">
            <div class="step-number">4</div>
            <p class="step-text">Every model training run is logged there — <span>classification</span> &amp; <span>regression</span> both</p>
        </div>
        <div class="step-card">
            <div class="step-number">5</div>
            <p class="step-text">Click <span>🧭 Launch MLflow in Browser</span> above or open the URL directly</p>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ─── Tip Box ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="tip-box">
    <p>✅ Tip: You can <strong>register and compare multiple model versions</strong> easily inside the MLflow UI — filter by metrics, parameters, or tags.</p>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="footer">
    <p style="font-size: 1.2rem;">Built with ❤️ using <strong>Streamlit</strong> & <strong>Machine Learning</strong></p>
    <p>Data Science Project | <strong>GUVI Trainee</strong></p>
    <p style="margin-top: 1rem; color: #38bdf8; font-weight: 600;">© 2025 EMIPredict AI. All rights reserved.</p>
</div>
""", unsafe_allow_html=True)