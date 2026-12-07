# 📊 EDA Dashboard for EMI Prediction 
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ✅ Page Config 
st.set_page_config(
    page_title="EDA Dashboard | EMI Prediction",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

from theme import apply_theme, hero, sidebar_links
apply_theme()

# ✅ Load Dataset
DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "interim" / "emi_prediction_dataset.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH, low_memory=False)
    return df

# 🔗 Sidebar with Social Links - FIXED
sidebar_links()

# 🎯 Header Section
hero("EDA Dashboard", "Explore 400K+ financial records with interactive analytics.")

# Load data
try:
    df = load_data()
except FileNotFoundError:
    st.error("❌ Dataset not found. Make sure your dataset is in `data/interim/`.")
    st.stop()

# 📊 Key Metrics Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="stat-card">
        <p class="stat-number">{df.shape[0]:,}</p>
        <p class="stat-label">Total Records</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="stat-card">
        <p class="stat-number">{df.shape[1]}</p>
        <p class="stat-label">Features</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    numeric_count = len(df.select_dtypes(include=["int64", "float64"]).columns)
    st.markdown(f"""
    <div class="stat-card">
        <p class="stat-number">{numeric_count}</p>
        <p class="stat-label">Numeric Columns</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    categorical_count = len(df.select_dtypes(include=["object"]).columns)
    st.markdown(f"""
    <div class="stat-card">
        <p class="stat-number">{categorical_count}</p>
        <p class="stat-label">Categorical Columns</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# 📊 Feature Selection
numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns.tolist()
categorical_cols = df.select_dtypes(include=["object"]).columns.tolist()

# 🎨 Sidebar with Modern Design
st.sidebar.markdown("### 🔍 Analysis Controls")
st.sidebar.markdown("---")

# Analysis type selector
analysis_type = st.sidebar.radio(
    "Select Analysis Type",
    ["📈 Distribution Analysis", "🔗 Correlation Analysis", "📊 Categorical Analysis", "📋 Data Preview"],
    label_visibility="collapsed"
)

st.sidebar.markdown("---")

if analysis_type == "📈 Distribution Analysis":
    st.sidebar.markdown("#### Feature Selection")
    selected_col = st.sidebar.selectbox("Choose Feature", options=numeric_cols)
    bins = st.sidebar.slider("Number of Bins", 10, 100, 50)
    
elif analysis_type == "🔗 Correlation Analysis":
    st.sidebar.markdown("#### Correlation Settings")
    corr_method = st.sidebar.selectbox("Method", ["pearson", "spearman", "kendall"])
    show_values = st.sidebar.checkbox("Show Values", value=False)
    
elif analysis_type == "📊 Categorical Analysis":
    st.sidebar.markdown("#### Category Selection")
    selected_cat = st.sidebar.selectbox("Choose Category", options=categorical_cols if categorical_cols else ["No categorical columns"])

# 📊 Main Content Area
if analysis_type == "📈 Distribution Analysis":
    st.markdown("### 📈 Distribution Analysis")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        with st.container(border=True, key="glass_1"):
        
            # Create distribution plot with sunset colors
            fig = px.histogram(
                df, 
                x=selected_col, 
                nbins=bins,
                color_discrete_sequence=['#8b5cf6']
            )
        
            fig.update_layout(
                title=f"Distribution of {selected_col}",
                title_font=dict(size=20, color="#38bdf8"),
                plot_bgcolor='rgba(22,20,52,0.5)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#c7c9e8'),
                xaxis=dict(showgrid=True, gridcolor='rgba(160,150,255,0.18)'),
                yaxis=dict(showgrid=True, gridcolor='rgba(160,150,255,0.18)')
            )
        
            st.plotly_chart(fig, width="stretch")
    
    with col2:
        with st.container(border=True, key="glass_2"):
            st.markdown(f"####  Statistics for {selected_col}")
        
            stats = df[selected_col].describe()
        
            for stat_name, stat_value in stats.items():
                st.metric(label=stat_name.capitalize(), value=f"{stat_value:,.2f}")
        

elif analysis_type == "🔗 Correlation Analysis":
    st.markdown("### 🔗 Correlation Matrix")
    
    if len(numeric_cols) > 1:
        with st.container(border=True, key="glass_3"):
        
            corr = df[numeric_cols].corr(method=corr_method)
        
            # Create interactive heatmap with sunset colors
            fig = go.Figure(data=go.Heatmap(
                z=corr.values,
                x=corr.columns,
                y=corr.columns,
                colorscale=[[0, '#38bdf8'], [0.5, '#17143a'], [1, '#fbbf24']],
                zmid=0,
                text=corr.values if show_values else None,
                texttemplate='%{text:.2f}' if show_values else None,
                textfont={"size": 10, "color": "white"},
                colorbar=dict(title="Correlation", tickfont=dict(color='#c7c9e8'))
            ))
        
            fig.update_layout(
                title=f"Feature Correlation Matrix ({corr_method.capitalize()})",
                title_font=dict(size=20, color="#38bdf8"),
                width=900,
                height=700,
                plot_bgcolor='rgba(22,20,52,0.5)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#c7c9e8')
            )
        
            st.plotly_chart(fig, width="stretch")
        
        # Top correlations
        st.markdown("#### 🔝 Top Correlations")
        corr_pairs = corr.unstack()
        corr_pairs = corr_pairs[corr_pairs < 1].sort_values(ascending=False).head(10)
        
        col1, col2 = st.columns(2)
        with col1:
            with st.container(border=True, key="glass_4"):
                st.markdown("**Strongest Positive Correlations**")
                for (var1, var2), val in corr_pairs.items():
                    st.write(f"**{var1}** ↔ **{var2}**: `{val:.3f}`")
    else:
        st.info("❌ Not enough numeric columns for correlation analysis")

elif analysis_type == "📊 Categorical Analysis":
    if categorical_cols:
        st.markdown("### 📊 Categorical Distribution")
        
        col1, col2 = st.columns([3, 2])
        with col1:
            with st.container(border=True, key="glass_5"):
            
                value_counts = df[selected_cat].value_counts().reset_index()
                value_counts.columns = [selected_cat, "Count"]
            
                fig = px.bar(
                    value_counts,
                    x=selected_cat,
                    y="Count",
                    color="Count",
                    color_continuous_scale=[[0, '#8b5cf6'], [0.5, '#38bdf8'], [1, '#fbbf24']]
                )
            
                fig.update_layout(
                    title=f"Distribution of {selected_cat}",
                    title_font=dict(size=20, color="#38bdf8"),
                    plot_bgcolor='rgba(22,20,52,0.5)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#c7c9e8')
                )
            
                st.plotly_chart(fig, width="stretch")
        
        with col2:
            with st.container(border=True, key="glass_6"):
            
                fig_pie = px.pie(
                    value_counts,
                    names=selected_cat,
                    values="Count",
                    color_discrete_sequence=['#8b5cf6', '#38bdf8', '#fbbf24', '#e879f9', '#6366f1', '#34d399']
                )
            
                fig_pie.update_layout(
                    title="Proportion View",
                    title_font=dict(size=16, color="#38bdf8"),
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#c7c9e8')
                )
            
                st.plotly_chart(fig_pie, width="stretch")
    else:
        st.warning("No categorical columns available")

elif analysis_type == "📋 Data Preview":
    st.markdown("### 📋 Dataset Preview")
    
    with st.container(border=True, key="glass_7"):
        st.dataframe(df.head(20), width="stretch", height=400)
    
    with st.expander("📊 Detailed Statistical Summary"):
        st.write(df.describe(include="all"))

# 🧠 Insights Section
st.markdown("---")
st.markdown("""
<div class="insight-box">
    <h3 class="insight-title">🧠 Key Insights & Findings</h3>
    <div class="insight-text">
        <p style='margin: 15px 0;'>
            <span style='color: #00FF7F; font-size: 1.3rem;'>📊</span> 
            <strong style='color: #38bdf8;'>Scenario Distribution:</strong> Most EMI applications are for 
            Vehicle, Personal Loan, and E-commerce purchases
        </p>
        <p style='margin: 15px 0;'>
            <span style='color: #FFD700; font-size: 1.3rem;'>📈</span> 
            <strong style='color: #38bdf8;'>Key Predictors:</strong> Income, rent, credit score, and number of 
            dependents show strong influence on EMI eligibility
        </p>
        <p style='margin: 15px 0;'>
            <span style='color: #8b5cf6; font-size: 1.3rem;'>🔗</span> 
            <strong style='color: #38bdf8;'>Feature Relationships:</strong> Correlation analysis reveals 
            interconnected financial indicators for better prediction accuracy
        </p>
        <p style='margin: 15px 0;'>
            <span style='color: #fbbf24; font-size: 1.3rem;'>🎯</span> 
            <strong style='color: #38bdf8;'>Data Quality:</strong> 400K+ clean records provide robust foundation 
            for machine learning models
        </p>
    </div>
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