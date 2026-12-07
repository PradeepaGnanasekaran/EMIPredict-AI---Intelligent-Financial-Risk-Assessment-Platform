import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
from components.load_local_models import load_local_models

# ✅ Page Config
st.set_page_config(
    page_title="Eligibility Predictor",
    page_icon="✅",
    layout="wide",
    initial_sidebar_state="expanded"
)

from theme import apply_theme, hero, sidebar_links
apply_theme()

# ---------------- LOAD MODELS SILENTLY ---------------- #
@st.cache_resource
def load_models_silently():
    try:
        import sys
        import os
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        sys.stdout = open(os.devnull, 'w')
        sys.stderr = open(os.devnull, 'w')
        
        classifier, regressor, label_encoder = load_local_models()
        
        sys.stdout = old_stdout
        sys.stderr = old_stderr
        
        return classifier, regressor, label_encoder
    except Exception as e:
        sys.stdout = old_stdout
        sys.stderr = old_stderr
        return None, None, None

classifier, regressor, label_encoder = load_models_silently()

# ---------------- SIDEBAR ---------------- #
sidebar_links()

# ---------------- HEADER ---------------- #
hero("EMI Eligibility Predictor", "AI-powered loan approval check.")

# ---------------- INPUT SECTION ---------------- #
with st.container(border=True, key="glass_1"):
    st.markdown('<p class="section-title">📝 Enter Your Financial Details</p>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("🎂 Age", 18, 75, 30)
        salary = st.number_input("💰 Monthly Salary (₹)", 0, 500000, 50000, step=5000)
        rent = st.number_input("🏠 Monthly Rent (₹)", 0, 100000, 10000, step=1000)
        dependents = st.number_input("👶 Dependents", 0, 10, 2)

    with col2:
        credit_score = st.number_input("📊 Credit Score", 300, 850, 700, step=10)
        emi_scenario = st.selectbox(
            "📋 EMI Scenario",
            ["E-commerce", "Home Appliances", "Vehicle", "Personal Loan", "Education"]
        )
        requested_amount = st.number_input("💰 Requested Amount (₹)", 10000, 5000000, 300000, step=10000)
        requested_tenure = st.number_input("📅 Tenure (months)", 6, 120, 36, step=6)


# ---------------- FEATURE ENGINEERING ---------------- #
monthly_expenses = rent + 5000 + 4000 + 3000
expense_to_income = monthly_expenses / max(salary, 1)
dti = requested_amount / max((salary * requested_tenure), 1)
affordability = salary - monthly_expenses

# ---------------- FINANCIAL METRICS ---------------- #
st.markdown("### 📊 Your Financial Snapshot")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <p class="metric-value">₹{salary:,}</p>
        <p class="metric-label">💼 Monthly Income</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <p class="metric-value">₹{monthly_expenses:,}</p>
        <p class="metric-label">💸 Total Expenses</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <p class="metric-value">₹{affordability:,}</p>
        <p class="metric-label">⚡ Surplus</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="metric-card">
        <p class="metric-value">{credit_score}</p>
        <p class="metric-label">📈 Credit Score</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- BUILD DATAFRAME ---------------- #
sample = pd.DataFrame([{
    "age": age,
    "gender": "Male",
    "marital_status": "Single",
    "education": "Graduate",
    "monthly_salary": salary,
    "employment_type": "Salaried",
    "years_of_employment": 3,
    "company_type": "Private",
    "house_type": "Rented",
    "monthly_rent": rent,
    "family_size": dependents + 1,
    "dependents": dependents,
    "school_fees": 0,
    "college_fees": 0,
    "travel_expenses": 3000,
    "groceries_utilities": 4000,
    "other_monthly_expenses": 3000,
    "existing_loans": 0,
    "current_emi_amount": 0,
    "credit_score": credit_score,
    "bank_balance": salary * 3,
    "emergency_fund": salary * 2,
    "emi_scenario": emi_scenario,
    "requested_amount": requested_amount,
    "requested_tenure": requested_tenure,
    "affordability": affordability,
    "expense_to_income": expense_to_income,
    "dti": dti
}])

# ---------------- PREDICTION BUTTON ---------------- #
st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    predict_button = st.button("🚀 Predict My Eligibility", width="stretch")

if predict_button:
    if classifier is None:
        st.error("⚠️ Models not loaded. Please ensure models are trained and available.")
    else:
        with st.spinner("🔮 Analyzing your financial profile..."):
            try:
                pred = classifier.predict(sample)
                result = label_encoder.inverse_transform(pred)[0]

                # CORRECT CONDITION
                if result.lower().strip() == "eligible":
                    st.markdown("""
                    <div class="success-box">
                        <h2>✅ ELIGIBLE FOR EMI</h2>
                        <p>Congratulations! You qualify for the loan</p>
                    </div>
                    """, unsafe_allow_html=True)
                    st.balloons()
                else:
                    st.markdown("""
                    <div class="error-box">
                        <h2>❌ NOT ELIGIBLE FOR EMI</h2>
                        <p>Sorry, you don't qualify at this time</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
            except Exception as e:
                st.error(f"❌ Prediction Error: {str(e)}")

# ---------------- FOOTER ---------------- #
st.markdown("---")
st.markdown("""
<div class="footer">
    <p style="font-size: 1.2rem;">Built with ❤️ using <strong>Streamlit</strong> & <strong>Machine Learning</strong></p>
    <p style="font-size: 0.9rem; color: #c7c9e8;">Data Science Project | GUVI Trainee</p>
    <p style="margin-top: 1rem; color: #38bdf8; font-weight: 600;">© 2025 EMIPredict AI</p>
</div>
""", unsafe_allow_html=True)