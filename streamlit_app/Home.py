import sys, os
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

import streamlit as st
from components.load_local_models import load_local_models

# ✅ Page Config
st.set_page_config(
    page_title="EMIPredict AI | Home",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

from theme import apply_theme, hero, sidebar_links, feature_cards
apply_theme()

# ✅ Load trained models
try:
    classifier, regressor, label_encoder = load_local_models()
except:
    pass  # Silent fail for demo purposes

# 🔗 Sidebar with Social Links - FIXED
sidebar_links()

st.sidebar.info("💡 **Tip:** Start with the Eligibility Predictor to check if you qualify for an EMI!")

# 🎯 Hero Section
hero("Know your EMI before you apply", "Next-gen financial risk assessment, powered by machine learning.")

# 👨‍💻 Developer Card
st.markdown("""
<div class="developer-card">
    <p class="developer-name"> Pradeepa Gnanasekaran</p>
    <p class="developer-title">Machine Learning Engineer | Data Scientist</p>
</div>
""", unsafe_allow_html=True)

# 📋 Welcome Section
st.markdown("""
<div class="welcome-card">
    <h2 class="welcome-title"> Welcome to EMIPredict AI</h2>
    <p class="welcome-text">
        A cutting-edge <span class="highlight">financial risk assessment platform</span> powered by 
        <span class="highlight-pink">Machine Learning</span> and built with <span class="highlight-blue">Streamlit</span>.
        Our AI-driven system analyzes financial data to provide accurate predictions for EMI eligibility and capacity.
    </p>
    <br/>
    <p class="welcome-text">
        <strong style="font-size: 1.4rem; color: #38bdf8;">🚀 Our AI Predicts:</strong>
    </p>
    <p class="welcome-text">
        <span style="color: #00FF7F; font-size: 1.5rem;">✅</span> 
        <strong style="color: #38bdf8;">EMI Eligibility Status</strong> 
        <span style="color: #a5a8c9;">(Classification Model)</span>
        <br/><br/>
        <span style="color: #FFD700; font-size: 1.5rem;">💰</span> 
        <strong style="color: #38bdf8;">Maximum EMI Capacity</strong> 
        <span style="color: #a5a8c9;">(Regression Model)</span>
    </p>
    <br/>
    <p class="welcome-text" style="color:#fbbf24;font-weight:700">
        📊 Trained on 400,000+ Realistic Financial Records
    </p>
</div>
""", unsafe_allow_html=True)

# 📊 Stats Section
st.markdown("### 📊 Platform Statistics")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="stat-card">
        <p class="stat-number">400K+</p>
        <p class="stat-label">Training Records</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="stat-card">
        <p class="stat-number">F1 ≈ 0.76</p>
        <p class="stat-label">Classification Score</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="stat-card">
        <p class="stat-number">₹716</p>
        <p class="stat-label">RMSE (Regression)</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ✨ Features Section
st.markdown("### ✨ Platform Features")
feature_cards()

# 📌 Call to Action
st.markdown("""
<div class="cta-container">
    <h3 class="cta-title">👉 Ready to Get Started?</h3>
    <p class="cta-text">
        Navigate to the pages in the sidebar to start predicting EMI eligibility and capacity!
    </p>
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