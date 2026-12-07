import streamlit as st
import sqlite3
import pandas as pd

# 📁 Page Config
st.set_page_config(
    page_title="Admin CRUD Panel",
    page_icon="📁",
    layout="wide",
    initial_sidebar_state="expanded"
)

from theme import apply_theme, hero, sidebar_links
apply_theme()

# ─── DB Setup ─────────────────────────────────────────────────────────────────
conn = sqlite3.connect('emi_data.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS records
             (id INTEGER PRIMARY KEY AUTOINCREMENT,
              name TEXT, age INTEGER, salary REAL, rent REAL,
              dependents INTEGER, credit_score INTEGER,
              emi_scenario TEXT, eligibility TEXT, max_emi REAL)''')
conn.commit()

# ─── Sidebar ──────────────────────────────────────────────────────────────────
sidebar_links()

# ─── Header ───────────────────────────────────────────────────────────────────
hero("Admin CRUD Panel", "Add, view, update and delete EMI records.")

# Info Banner
st.markdown("""
<div class="info-banner">
    🗄️ Full <span>CRUD control</span> over your EMI data records. Add new entries, browse the full dataset,
    update eligibility and EMI values, or remove outdated records — all from one place.
    <div style='display:flex; gap:0.75rem; flex-wrap:wrap; margin-top:0.8rem;'>
        <span style='padding:0.35rem 1rem; border-radius:30px; border:1.5px solid #00CC66; color:#00FF7F; font-weight:700; font-size:0.85rem; background:#00CC6615;'>➕ Add</span>
        <span style='padding:0.35rem 1rem; border-radius:30px; border:1.5px solid #38bdf8; color:#38bdf8; font-weight:700; font-size:0.85rem; background:#38bdf815;'>📋 View</span>
        <span style='padding:0.35rem 1rem; border-radius:30px; border:1.5px solid #fbbf24; color:#fbbf24; font-weight:700; font-size:0.85rem; background:#fbbf2415;'>✏️ Update</span>
        <span style='padding:0.35rem 1rem; border-radius:30px; border:1.5px solid #8b5cf6; color:#8b5cf6; font-weight:700; font-size:0.85rem; background:#8b5cf615;'>🗑️ Delete</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ─── Live Record Count ─────────────────────────────────────────────────────────
total = c.execute("SELECT COUNT(*) FROM records").fetchone()[0]
eligible = c.execute("SELECT COUNT(*) FROM records WHERE eligibility='Eligible'").fetchone()[0]
high_risk = c.execute("SELECT COUNT(*) FROM records WHERE eligibility='High_Risk'").fetchone()[0]
not_elig = c.execute("SELECT COUNT(*) FROM records WHERE eligibility='Not_Eligible'").fetchone()[0]

col1, col2, col3, col4 = st.columns(4)
for col, val, label in zip(
    [col1, col2, col3, col4],
    [total, eligible, high_risk, not_elig],
    ["🗂️ Total Records", "✅ Eligible", "⚠️ High Risk", "❌ Not Eligible"]
):
    with col:
        st.markdown(f'<div class="metric-card"><p class="metric-value">{val}</p><p class="metric-label">{label}</p></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ─── ➕ ADD RECORD ─────────────────────────────────────────────────────────────
with st.expander("➕ Add New Record", expanded=False):
    st.markdown('<p class="section-title">📝 New Entry Details</p>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        name       = st.text_input("👤 Name")
        age        = st.number_input("🎂 Age", 18, 75, 30)
        salary     = st.number_input("💰 Monthly Salary (₹)", 0, 1000000, 50000, step=5000)
        rent       = st.number_input("🏠 Monthly Rent (₹)", 0, 500000, 10000, step=1000)
    with col2:
        dependents = st.number_input("👶 Dependents", 0, 10, 2)
        credit     = st.number_input("📊 Credit Score", 300, 850, 700, step=10)
        scenario   = st.selectbox("📋 EMI Scenario", ["E-commerce", "Home Appliances", "Vehicle", "Personal Loan", "Education"])
        eligibility = st.selectbox("✅ Eligibility", ["Eligible", "High_Risk", "Not_Eligible"])
        max_emi    = st.number_input("💸 Max EMI (₹)", 0, 500000, 20000, step=1000)

    st.markdown("<br>", unsafe_allow_html=True)
    colA, colB, colC = st.columns([1, 2, 1])
    with colB:
        if st.button("💾 Save Record", width="stretch"):
            c.execute('''INSERT INTO records (name,age,salary,rent,dependents,credit_score,emi_scenario,eligibility,max_emi)
                         VALUES (?,?,?,?,?,?,?,?,?)''',
                      (name, age, salary, rent, dependents, credit, scenario, eligibility, max_emi))
            conn.commit()
            st.success("✅ Record saved successfully!")
            st.rerun()

# ─── 📋 VIEW RECORDS ──────────────────────────────────────────────────────────
with st.expander("📋 View All Records", expanded=False):
    st.markdown('<p class="section-title">🗂️ All EMI Records</p>', unsafe_allow_html=True)
    df = pd.read_sql_query("SELECT * FROM records", conn)
    if df.empty:
        st.markdown("""
        <div style='text-align:center;color:#38bdf8;padding:2rem;font-size:1.1rem;font-weight:600;'>
            📭 No records found. Add some entries first!
        </div>
        """, unsafe_allow_html=True)
    else:
        st.dataframe(df, width="stretch")
        st.markdown(f"""
        <div style='text-align:right;color:#fbbf24;font-size:0.9rem;font-weight:600;margin-top:0.5rem;'>
            Showing {len(df)} record(s)
        </div>
        """, unsafe_allow_html=True)

# ─── ✏️ UPDATE RECORD ─────────────────────────────────────────────────────────
with st.expander("✏️ Update Record", expanded=False):
    st.markdown('<p class="section-title">🔄 Modify Existing Entry</p>', unsafe_allow_html=True)
    ids = [row[0] for row in c.execute("SELECT id FROM records").fetchall()]
    if ids:
        col1, col2 = st.columns(2)
        with col1:
            selected_id     = st.selectbox("🔢 Select Record ID", ids)
            new_eligibility = st.selectbox("✅ New Eligibility", ["Eligible", "High_Risk", "Not_Eligible"])
        with col2:
            new_max_emi = st.number_input("💸 New Max EMI (₹)", 0, 500000, 20000, step=1000)
            # Preview current record
            row = c.execute("SELECT name, eligibility, max_emi FROM records WHERE id=?", (selected_id,)).fetchone()
            if row:
                st.markdown(f"""
                <div style='background:#0d0b26;border:1.5px solid #fbbf24;border-radius:10px;
                            padding:1rem;margin-top:1.8rem;color:#c7c9e8;font-size:0.9rem;'>
                    <b style='color:#38bdf8;'>Current:</b> {row[0]} &nbsp;|&nbsp;
                    {row[1]} &nbsp;|&nbsp; ₹{row[2]:,.0f}
                </div>
                """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        colA, colB, colC = st.columns([1, 2, 1])
        with colB:
            if st.button("🔄 Update Record", width="stretch"):
                c.execute("UPDATE records SET eligibility=?, max_emi=? WHERE id=?",
                          (new_eligibility, new_max_emi, selected_id))
                conn.commit()
                st.success(f"✅ Record ID {selected_id} updated successfully!")
                st.rerun()
    else:
        st.markdown("""
        <div style='text-align:center;color:#38bdf8;padding:1.5rem;font-size:1rem;font-weight:600;'>
            📭 No records available to update.
        </div>
        """, unsafe_allow_html=True)

# ─── 🗑️ DELETE RECORD ─────────────────────────────────────────────────────────
with st.expander("🗑️ Delete Record", expanded=False):
    st.markdown('<p class="section-title">❌ Remove Entry</p>', unsafe_allow_html=True)
    ids = [row[0] for row in c.execute("SELECT id FROM records").fetchall()]
    if ids:
        st.markdown("""
        <div class="delete-warning">
            ⚠️ Warning: Deletion is permanent and cannot be undone. Please confirm before proceeding.
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            del_id = st.selectbox("🔢 Select ID to Delete", ids)
            row    = c.execute("SELECT name, age, eligibility FROM records WHERE id=?", (del_id,)).fetchone()
            if row:
                st.markdown(f"""
                <div style='background:#0d0b26;border:1.5px solid #8b5cf6;border-radius:10px;
                            padding:1rem;color:#c7c9e8;font-size:0.9rem;margin-top:0.5rem;'>
                    <b style='color:#38bdf8;'>Selected:</b> {row[0]} &nbsp;|&nbsp; Age {row[1]} &nbsp;|&nbsp; {row[2]}
                </div>
                """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        colA, colB, colC = st.columns([1, 2, 1])
        with colB:
            if st.button("❌ Confirm Delete", width="stretch"):
                c.execute("DELETE FROM records WHERE id=?", (del_id,))
                conn.commit()
                st.success(f"✅ Record ID {del_id} deleted successfully!")
                st.rerun()
    else:
        st.markdown("""
        <div style='text-align:center;color:#38bdf8;padding:1.5rem;font-size:1rem;font-weight:600;'>
            📭 No records available to delete.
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