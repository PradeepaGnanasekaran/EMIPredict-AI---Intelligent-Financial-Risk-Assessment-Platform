"""Neon-glass theme for EMI Predict AI. Call apply_theme() on every page."""
import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600&display=swap');

:root{--violet:#8b5cf6;--blue:#38bdf8;--gold:#fbbf24;--text:#eef0ff;--muted:#a5a8c9;
--glass:rgba(22,20,52,.55);--line:rgba(160,150,255,.22)}

.stApp{color:var(--text);font-family:'Inter',sans-serif;
background:
 radial-gradient(ellipse 60% 45% at 12% 8%,rgba(139,92,246,.30),transparent 70%),
 radial-gradient(ellipse 50% 40% at 90% 18%,rgba(56,189,248,.20),transparent 70%),
 radial-gradient(ellipse 70% 35% at 55% 105%,rgba(251,191,36,.18),transparent 70%),
 #070617;background-attachment:fixed}
header[data-testid="stHeader"]{background:transparent}
.block-container{max-width:1180px;padding-top:3.5rem}
h1,h2,h3{font-family:'Space Grotesk',sans-serif!important;letter-spacing:-.02em}

section[data-testid="stSidebar"]{background:rgba(12,10,34,.82);backdrop-filter:blur(18px);
border-right:1px solid var(--line)}
[data-testid="stSidebarNav"] a{border-radius:12px;border:1px solid transparent;transition:.25s}
[data-testid="stSidebarNav"] a:hover,[data-testid="stSidebarNav"] a[aria-current="page"]{
background:linear-gradient(90deg,rgba(139,92,246,.35),rgba(56,189,248,.12));
border-color:var(--line);box-shadow:0 0 18px rgba(139,92,246,.35)}

/* Glass panels: st.form and st.container(border=True) */
[data-testid="stForm"],[data-testid="stVerticalBlockBorderWrapper"]:has(>div>[data-testid="stVerticalBlock"]){
border-radius:22px}
[data-testid="stForm"]{background:var(--glass);border:1px solid var(--line);backdrop-filter:blur(16px);
padding:1.8rem;box-shadow:0 20px 60px rgba(0,0,0,.45),inset 0 1px 0 rgba(255,255,255,.08)}

[data-testid="stWidgetLabel"] p{color:var(--muted)!important;font-weight:500}
[data-baseweb="input"],[data-baseweb="select"]>div{background:rgba(8,7,28,.75)!important;
border-color:var(--line)!important;border-radius:12px!important}
[data-baseweb="input"]:focus-within,[data-baseweb="select"]>div:focus-within{
border-color:var(--blue)!important;box-shadow:0 0 0 2px rgba(56,189,248,.3)}

.stButton>button,.stFormSubmitButton>button{width:100%;border:0;border-radius:14px;padding:.8rem 1.4rem;
color:#fff;font-weight:600;background:linear-gradient(100deg,#7c3aed,#2563eb 60%,#0ea5e9);
box-shadow:0 8px 30px rgba(99,102,241,.45);transition:.25s}
.stButton>button:hover,.stFormSubmitButton>button:hover{color:#fff;transform:translateY(-2px);
box-shadow:0 12px 40px rgba(56,189,248,.55)}

[data-testid="stMetric"]{background:var(--glass);border:1px solid var(--line);border-radius:18px;padding:1rem 1.2rem}

/* Hero */
.hero{position:relative;overflow:hidden;border-radius:28px;border:1px solid var(--line);
min-height:330px;padding:3.2rem;margin-bottom:1.6rem;
background:linear-gradient(180deg,#0d0a2b 0%,#1b1250 62%,#3a1d5c 100%);
box-shadow:0 30px 80px rgba(76,29,149,.45)}
.hero .copy{position:relative;z-index:3;max-width:62%}
.hero .tag{color:var(--gold);font-size:.9rem;font-weight:600}
.hero .title{font:700 clamp(2.2rem,4.6vw,3.8rem)/1.05 'Space Grotesk',sans-serif;margin:.6rem 0 1rem;
background:linear-gradient(95deg,#fff 20%,#c4b5fd 55%,#7dd3fc);-webkit-background-clip:text;
background-clip:text;color:transparent}
.hero .sub{color:var(--muted);font-size:1.05rem}
.sun{position:absolute;right:7%;bottom:24%;width:230px;height:230px;border-radius:50%;
background:linear-gradient(180deg,#fde68a,#f59e0b 45%,#db2777);filter:blur(1px);
box-shadow:0 0 90px rgba(251,191,36,.55);opacity:.75}
.floor{position:absolute;left:-50%;right:-50%;bottom:0;height:34%;
background-color:#0a0824;
background-image:linear-gradient(rgba(56,189,248,.55) 1px,transparent 1px),
linear-gradient(90deg,rgba(139,92,246,.6) 1px,transparent 1px);
background-size:48px 28px;transform:perspective(220px) rotateX(48deg);transform-origin:bottom;
animation:drive 2.4s linear infinite}
.coin{position:absolute;z-index:2;right:calc(7% + 55px);top:70px;width:120px;height:120px;border-radius:50%;
display:flex;align-items:center;justify-content:center;font:700 4rem 'Space Grotesk',sans-serif;color:#fff7d6;
background:radial-gradient(circle at 30% 28%,#fff3b0,#f59e0b 55%,#92400e);
box-shadow:8px 8px 0 #78350f,0 0 50px rgba(251,191,36,.7);animation:float 6s ease-in-out infinite}
@keyframes drive{to{background-position:0 28px,0 0}}
@keyframes float{0%,100%{transform:translateY(0) rotateY(-22deg)}50%{transform:translateY(-16px) rotateY(22deg)}}

/* Feature cards */
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(175px,1fr));gap:1rem;margin:1rem 0}
a.card{display:block;text-decoration:none!important;background:var(--glass);border:1px solid var(--line);
border-top:2px solid var(--c);border-radius:20px;padding:1.4rem;backdrop-filter:blur(14px);transition:.3s}
a.card:hover{transform:translateY(-6px);box-shadow:0 16px 45px color-mix(in srgb,var(--c) 40%,transparent)}
.card .icon{font-size:1.8rem}
.card .name{color:var(--text);font:700 1.15rem 'Space Grotesk',sans-serif;margin:.6rem 0 .3rem}
.card .desc{color:var(--muted);font-size:.9rem;line-height:1.5}

@media(max-width:800px){.hero{padding:1.8rem}.hero .copy{max-width:100%}.coin,.sun{display:none}}
@media(prefers-reduced-motion:reduce){.floor,.coin{animation:none}}

[class*="st-key-glass"],[data-testid="stExpander"] details{background:var(--glass);border:1px solid var(--line)!important;
border-radius:22px;backdrop-filter:blur(16px);box-shadow:0 18px 50px rgba(0,0,0,.35)}
[class*="st-key-glass"]{padding:1.5rem}
.section-title{font:700 1.35rem 'Space Grotesk',sans-serif;color:var(--text);text-align:center}
.metric-card,.stat-card{background:var(--glass);border:1px solid var(--line);border-top:2px solid var(--violet);
border-radius:18px;padding:1.3rem;text-align:center;margin-bottom:1rem;transition:.3s}
.metric-card:hover,.stat-card:hover{transform:translateY(-5px);box-shadow:0 14px 40px rgba(139,92,246,.35)}
.metric-value,.stat-number{font:700 1.9rem 'Space Grotesk',sans-serif!important;color:#fff;margin:0}
.developer-name{font-size:1.6rem!important;font-weight:700}
.metric-label,.stat-label{color:var(--muted);margin:.3rem 0 0}
.developer-card,.welcome-card,.insight-box,.cta-container,.info-banner,.uri-card,.step-card,.tip-box{
background:var(--glass);border:1px solid var(--line);border-radius:20px;padding:1.4rem 1.8rem;margin-bottom:1.2rem;color:var(--muted)}
.developer-card,.welcome-card,.cta-container{text-align:center}
.developer-name,.welcome-title,.insight-title,.cta-title{font-family:'Space Grotesk',sans-serif;color:var(--text);margin:0}
.welcome-text,.insight-text{line-height:1.8}
.highlight,.highlight-pink,.highlight-blue,.info-banner span,.step-text span,.uri-value{color:var(--blue);font-weight:600}
.pill-row{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem}
.pill{border:1px solid var(--line);border-radius:30px;padding:.3rem 1rem}
.step-card{display:flex;gap:1rem;align-items:center}.step-card p{margin:0}
.step-number{width:34px;height:34px;flex-shrink:0;border-radius:50%;display:flex;align-items:center;justify-content:center;
color:#fff;font-weight:700;background:linear-gradient(135deg,#7c3aed,#0ea5e9)}
.success-box,.error-box,.result-box{border-radius:22px;padding:2rem;text-align:center;margin-top:1.2rem;
background:var(--glass);border:1px solid var(--tone);box-shadow:0 0 45px color-mix(in srgb,var(--tone) 40%,transparent)}
.success-box{--tone:#34d399}.error-box{--tone:#fb7185}.result-box{--tone:#fbbf24}
.result-amount{font:700 3.2rem 'Space Grotesk',sans-serif!important;color:var(--gold);margin:.4rem 0}
.delete-warning{border:1px solid #fb7185;background:rgba(251,113,133,.12);border-radius:14px;padding:1rem;margin-bottom:1rem}
.footer{text-align:center;color:var(--muted);padding:2rem;margin-top:2rem;border-top:1px solid var(--line)}
</style>

"""


def apply_theme():
    st.markdown(CSS, unsafe_allow_html=True)


def hero(title, subtitle, tag="EMI Predict AI"):
    st.markdown(
        f'<div class="hero"><div class="sun"></div><div class="floor"></div><div class="coin">₹</div>'
        f'<div class="copy"><div class="tag">{tag}</div><div class="title">{title}</div>'
        f'<div class="sub">{subtitle}</div></div></div>',
        unsafe_allow_html=True,
    )


def feature_cards():
    items = [
        ("✅", "Eligibility Predictor", "Check whether an EMI is likely to be approved.", "Eligibility_Predictor", "#8b5cf6"),
        ("💰", "Max EMI Predictor", "Estimate the highest monthly EMI you can carry.", "Max_EMI_Predictor", "#fbbf24"),
        ("📊", "EDA Dashboard", "Explore patterns in the financial data.", "EDA_Dashboard", "#38bdf8"),
        ("🧪", "MLflow Monitor", "Compare model runs and metrics.", "MLflow_Monitor", "#e879f9"),
        ("🗂️", "Admin CRUD", "Add, edit and remove records.", "Admin_CRUD", "#34d399"),
    ]
    html = "".join(
        f'<a class="card" href="{url}" target="_self" style="--c:{color}">'
        f'<div class="icon">{icon}</div><div class="name">{name}</div><div class="desc">{desc}</div></a>'
        for icon, name, desc, url, color in items
    )
    st.markdown(f'<div class="cards">{html}</div>', unsafe_allow_html=True)


def sidebar_links():
    badges = [
        ("mailto:pradeepagnanasekaran7@gmail.com", "Email-D14836?logo=gmail"),
        ("https://github.com/PradeepaGnanasekaran", "GitHub-100000?logo=github"),
        ("https://www.linkedin.com/in/pradeepa-gnanasekaran-1998ad263/", "LinkedIn-0077B5?logo=linkedin"),
    ]
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 👨‍💻 Connect With Me")
    st.sidebar.markdown("<div style='text-align:center'>" + "<br/><br/>".join(
        f"<a href='{url}' target='_blank'><img src='https://img.shields.io/badge/{b}&style=for-the-badge&logoColor=white'/></a>"
        for url, b in badges) + "</div>", unsafe_allow_html=True)
    st.sidebar.markdown("---")
