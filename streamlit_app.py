import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
from ml_engine import predict_expense, calculate_health_score, get_feature_importance
from automation_engine import run_automation

st.set_page_config(layout="wide", page_title="AI Finance Dashboard", page_icon="💰")

# -----------------------------
# PREMIUM DARK THEME CSS
# -----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Global Reset ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #080C14;
    color: #E2E8F0;
}

/* ── App Background ── */
.stApp {
    background: linear-gradient(135deg, #080C14 0%, #0D1520 50%, #080C14 100%);
}

/* ── Hide default Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container {
    padding: 2rem 3rem 3rem 3rem;
    max-width: 1400px;
}

/* ── Dashboard Title ── */
.dash-header {
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 28px 0 8px 0;
    border-bottom: 1px solid rgba(99, 179, 237, 0.12);
    margin-bottom: 32px;
}
.dash-title {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    background: linear-gradient(90deg, #63B3ED, #9F7AEA, #4FD1C5);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0;
    letter-spacing: -0.5px;
}
.dash-subtitle {
    color: #4A5568;
    font-size: 13px;
    font-weight: 400;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-top: 4px;
}

/* ── Section Headings ── */
.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
    color: #A0AEC0;
    text-transform: uppercase;
    letter-spacing: 2px;
    margin: 40px 0 16px 0;
    display: flex;
    align-items: center;
    gap: 10px;
}
.section-title::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, rgba(99,179,237,0.3), transparent);
}

/* ── KPI Cards ── */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 16px;
    margin-bottom: 8px;
}
.kpi-card {
    background: linear-gradient(145deg, #111827, #0F1923);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 16px;
    padding: 24px 20px;
    position: relative;
    overflow: hidden;
    transition: transform 0.2s, box-shadow 0.2s;
}
.kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    border-radius: 16px 16px 0 0;
}
.kpi-card.blue::before  { background: linear-gradient(90deg, #63B3ED, #4299E1); }
.kpi-card.red::before   { background: linear-gradient(90deg, #FC8181, #F56565); }
.kpi-card.green::before { background: linear-gradient(90deg, #68D391, #48BB78); }
.kpi-card.purple::before{ background: linear-gradient(90deg, #B794F4, #9F7AEA); }

.kpi-icon {
    font-size: 20px;
    margin-bottom: 12px;
    display: block;
}
.kpi-label {
    font-size: 11px;
    font-weight: 600;
    color: #4A5568;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 8px;
}
.kpi-value {
    font-family: 'Syne', sans-serif;
    font-size: 1.9rem;
    font-weight: 800;
    line-height: 1;
    margin-bottom: 6px;
}
.kpi-card.blue  .kpi-value { color: #63B3ED; }
.kpi-card.red   .kpi-value { color: #FC8181; }
.kpi-card.green .kpi-value { color: #68D391; }
.kpi-card.purple .kpi-value { color: #B794F4; }

.kpi-tag {
    display: inline-block;
    font-size: 11px;
    padding: 3px 10px;
    border-radius: 20px;
    font-weight: 500;
}
.kpi-card.blue   .kpi-tag { background: rgba(99,179,237,0.12);  color: #63B3ED; }
.kpi-card.red    .kpi-tag { background: rgba(252,129,129,0.12); color: #FC8181; }
.kpi-card.green  .kpi-tag { background: rgba(104,211,145,0.12); color: #68D391; }
.kpi-card.purple .kpi-tag { background: rgba(183,148,244,0.12); color: #B794F4; }

/* ── Health Score Badge ── */
.health-wrapper {
    background: linear-gradient(145deg, #111827, #0F1923);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 16px;
    padding: 28px 32px;
    display: flex;
    align-items: center;
    gap: 32px;
    margin-bottom: 8px;
}
.health-score-ring {
    width: 110px;
    height: 110px;
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    font-family: 'Syne', sans-serif;
}
.health-score-ring.excellent { background: conic-gradient(#48BB78 0deg, rgba(72,187,120,0.1) 0deg); border: 4px solid #48BB78; box-shadow: 0 0 24px rgba(72,187,120,0.3); }
.health-score-ring.good      { background: conic-gradient(#63B3ED 0deg, rgba(99,179,237,0.1) 0deg); border: 4px solid #63B3ED; box-shadow: 0 0 24px rgba(99,179,237,0.3); }
.health-score-ring.poor      { background: conic-gradient(#FC8181 0deg, rgba(252,129,129,0.1) 0deg); border: 4px solid #FC8181; box-shadow: 0 0 24px rgba(252,129,129,0.3); }

.health-num {
    font-size: 2rem;
    font-weight: 800;
    line-height: 1;
}
.health-score-ring.excellent .health-num { color: #48BB78; }
.health-score-ring.good      .health-num { color: #63B3ED; }
.health-score-ring.poor      .health-num { color: #FC8181; }

.health-denom {
    font-size: 12px;
    color: #4A5568;
    font-weight: 500;
}
.health-text h3 {
    font-family: 'Syne', sans-serif;
    font-size: 1.2rem;
    font-weight: 700;
    margin: 0 0 8px 0;
}
.health-text p {
    font-size: 14px;
    color: #718096;
    margin: 0;
    line-height: 1.6;
}
.health-badge {
    display: inline-block;
    padding: 5px 14px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
    margin-top: 12px;
}
.badge-excellent { background: rgba(72,187,120,0.15);  color: #48BB78; border: 1px solid rgba(72,187,120,0.3); }
.badge-good      { background: rgba(99,179,237,0.15);  color: #63B3ED; border: 1px solid rgba(99,179,237,0.3); }
.badge-poor      { background: rgba(252,129,129,0.15); color: #FC8181; border: 1px solid rgba(252,129,129,0.3); }

/* ── Chart Containers ── */
.chart-card {
    background: linear-gradient(145deg, #111827, #0F1923);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 16px;
    padding: 8px 8px 4px 8px;
    margin-bottom: 8px;
}

/* ── Recommendation Cards ── */
.rec-card {
    background: linear-gradient(145deg, #111827, #0F1923);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 14px;
    padding: 20px 18px;
    margin-bottom: 12px;
    position: relative;
    overflow: hidden;
    transition: border-color 0.2s, box-shadow 0.2s;
}
.rec-card:hover {
    border-color: rgba(159,122,234,0.3);
    box-shadow: 0 8px 32px rgba(0,0,0,0.4);
}
.rec-card::before {
    content: '';
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 3px;
    background: linear-gradient(180deg, #9F7AEA, #63B3ED);
    border-radius: 14px 0 0 14px;
}
.rec-cat {
    font-size: 11px;
    font-weight: 600;
    color: #9F7AEA;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 6px;
}
.rec-label {
    font-size: 12px;
    color: #4A5568;
    margin-bottom: 8px;
}
.rec-val {
    font-family: 'Syne', sans-serif;
    font-size: 1.4rem;
    font-weight: 800;
    color: #E2E8F0;
}

/* ── Savings Overview ── */
.savings-row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
    margin-bottom: 16px;
}
.savings-box {
    border-radius: 14px;
    padding: 22px 24px;
    border: 1px solid transparent;
}
.savings-box.current {
    background: rgba(252,129,129,0.07);
    border-color: rgba(252,129,129,0.2);
}
.savings-box.projected {
    background: rgba(104,211,145,0.07);
    border-color: rgba(104,211,145,0.2);
}
.savings-box-label {
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 8px;
}
.savings-box.current   .savings-box-label { color: #FC8181; }
.savings-box.projected .savings-box-label { color: #68D391; }
.savings-box-value {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
}
.savings-box.current   .savings-box-value { color: #FC8181; }
.savings-box.projected .savings-box-value { color: #68D391; }

.info-pill {
    background: rgba(99,179,237,0.1);
    border: 1px solid rgba(99,179,237,0.2);
    border-radius: 10px;
    padding: 14px 20px;
    color: #63B3ED;
    font-size: 14px;
    font-weight: 500;
    display: flex;
    align-items: center;
    gap: 10px;
}

/* ── Automation Alerts ── */
.alert-item {
    display: flex;
    align-items: flex-start;
    gap: 14px;
    background: linear-gradient(145deg, #111827, #0F1923);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 12px;
    padding: 16px 18px;
    margin-bottom: 10px;
}
.alert-icon {
    width: 36px;
    height: 36px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 16px;
    flex-shrink: 0;
}
.alert-warn  .alert-icon { background: rgba(246,173,85,0.15);  color: #F6AD55; }
.alert-error .alert-icon { background: rgba(252,129,129,0.15); color: #FC8181; }
.alert-info  .alert-icon { background: rgba(99,179,237,0.15);  color: #63B3ED; }
.alert-text {
    font-size: 14px;
    color: #CBD5E0;
    line-height: 1.5;
    padding-top: 6px;
}
.alert-warn  { border-left: 3px solid #F6AD55; }
.alert-error { border-left: 3px solid #FC8181; }
.alert-info  { border-left: 3px solid #63B3ED; }

.all-clear {
    background: rgba(104,211,145,0.08);
    border: 1px solid rgba(104,211,145,0.2);
    border-radius: 12px;
    padding: 18px 24px;
    color: #68D391;
    font-size: 15px;
    font-weight: 500;
    display: flex;
    align-items: center;
    gap: 12px;
}

/* ── Forecast Alert Boxes ── */
.forecast-alert {
    border-radius: 12px;
    padding: 14px 20px;
    font-size: 14px;
    font-weight: 500;
    margin-top: 12px;
    display: flex;
    align-items: center;
    gap: 10px;
}
.forecast-alert.danger  { background: rgba(252,129,129,0.1); border: 1px solid rgba(252,129,129,0.3); color: #FC8181; }
.forecast-alert.warning { background: rgba(246,173,85,0.1);  border: 1px solid rgba(246,173,85,0.3);  color: #F6AD55; }
.forecast-alert.success { background: rgba(104,211,145,0.1); border: 1px solid rgba(104,211,145,0.3); color: #68D391; }

/* ── Prediction Value Box ── */
.pred-box {
    background: rgba(99,179,237,0.08);
    border: 1px solid rgba(99,179,237,0.25);
    border-radius: 12px;
    padding: 16px 22px;
    color: #63B3ED;
    font-size: 15px;
    font-weight: 600;
    display: flex;
    align-items: center;
    gap: 12px;
    margin-top: 12px;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0D1520, #080C14) !important;
    border-right: 1px solid rgba(255,255,255,0.05) !important;
}
[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #3B82F6, #6366F1);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px;
    font-weight: 600;
    font-size: 14px;
    letter-spacing: 0.5px;
    cursor: pointer;
    transition: opacity 0.2s;
    margin-top: 8px;
}
[data-testid="stSidebar"] .stButton > button:hover {
    opacity: 0.88;
}
[data-testid="stSidebar"] label {
    color: #718096 !important;
    font-size: 12px !important;
    font-weight: 600 !important;
    text-transform: uppercase !important;
    letter-spacing: 1px !important;
}
[data-testid="stSidebar"] input,
[data-testid="stSidebar"] select,
[data-testid="stSidebar"] .stSelectbox > div > div {
    background: #111827 !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 8px !important;
    color: #E2E8F0 !important;
}
.sidebar-header {
    font-family: 'Syne', sans-serif;
    font-size: 1rem;
    font-weight: 700;
    color: #E2E8F0;
    margin-bottom: 20px;
    padding-bottom: 12px;
    border-bottom: 1px solid rgba(255,255,255,0.06);
}

/* ── No Data State ── */
.no-data {
    text-align: center;
    padding: 80px 40px;
    color: #4A5568;
}
.no-data h2 {
    font-family: 'Syne', sans-serif;
    font-size: 1.5rem;
    color: #718096;
    margin-bottom: 12px;
}

/* ── Plotly chart bg fix ── */
.js-plotly-plot .plotly .bg { fill: transparent !important; }
</style>
""", unsafe_allow_html=True)

# -----------------------------
# DASHBOARD HEADER
# -----------------------------
st.markdown("""
<div class="dash-header">
    <div>
        <div class="dash-title">💰 AI Financial Intelligence</div>
        <div class="dash-subtitle">Personal Finance Dashboard · Powered by ML</div>
    </div>
</div>
""", unsafe_allow_html=True)

# -----------------------------
# SIDEBAR INPUT
# -----------------------------
st.sidebar.markdown('<div class="sidebar-header">📥 Monthly Data Entry</div>', unsafe_allow_html=True)

month = st.sidebar.selectbox("Month", [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
])

income = st.sidebar.number_input("Income", min_value=0)

st.sidebar.markdown("---")
st.sidebar.markdown('<div style="font-size:11px;color:#4A5568;text-transform:uppercase;letter-spacing:1px;font-weight:600;margin-bottom:8px;">Expense Categories</div>', unsafe_allow_html=True)

rent          = st.sidebar.number_input("Rent")
bills         = st.sidebar.number_input("Bills")
food          = st.sidebar.number_input("Food")
travel        = st.sidebar.number_input("Travel")
shopping      = st.sidebar.number_input("Shopping")
entertainment = st.sidebar.number_input("Entertainment")
other         = st.sidebar.number_input("Other")
emi           = st.sidebar.number_input("EMI")

if st.sidebar.button("💾  Save Entry"):
    payload = {
        "month": month,
        "income": income,
        "rent": rent,
        "bills": bills,
        "food": food,
        "travel": travel,
        "shopping": shopping,
        "entertainment": entertainment,
        "other_exp": other,
        "emi": emi
    }
    requests.post("http://127.0.0.1:8000/save", json=payload)
    st.sidebar.success("✅ Entry saved successfully!")

# -----------------------------
# FETCH DATA
# -----------------------------
res  = requests.get("http://127.0.0.1:8000/data")
data = res.json()

if data:
    df = pd.DataFrame(data)

    order = [
        "January","February","March","April","May","June",
        "July","August","September","October","November","December"
    ]

    df["month"] = pd.Categorical(df["month"], categories=order, ordered=True)
    df = df.sort_values("month")

    latest = df.iloc[-1]

    # ── Plotly base layout ──────────────────────────────────────────────
    def base_layout(title=""):
        return dict(
            title=dict(text=title, font=dict(family="Syne, sans-serif", size=15, color="#A0AEC0"), x=0.02),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="DM Sans, sans-serif", color="#718096", size=12),
            margin=dict(l=20, r=20, t=50, b=20),
            xaxis=dict(
                gridcolor="rgba(255,255,255,0.04)",
                linecolor="rgba(255,255,255,0.06)",
                tickfont=dict(color="#4A5568", size=11),
                showgrid=True,
            ),
            yaxis=dict(
                gridcolor="rgba(255,255,255,0.04)",
                linecolor="rgba(255,255,255,0.06)",
                tickfont=dict(color="#4A5568", size=11),
                showgrid=True,
            ),
            legend=dict(
                bgcolor="rgba(0,0,0,0)",
                font=dict(color="#718096", size=12),
                bordercolor="rgba(255,255,255,0.06)",
                borderwidth=1,
            ),
            hoverlabel=dict(
                bgcolor="#111827",
                font_color="#E2E8F0",
                font_size=13,
                bordercolor="rgba(255,255,255,0.1)",
            ),
        )

    # ─────────────────────────────────────────────
    # KPI CARDS
    # ─────────────────────────────────────────────
    st.markdown('<div class="section-title">📊 Overview</div>', unsafe_allow_html=True)

    score = calculate_health_score(data)

    st.markdown(f"""
    <div class="kpi-grid">
        <div class="kpi-card blue">
            <span class="kpi-icon">💵</span>
            <div class="kpi-label">Monthly Income</div>
            <div class="kpi-value">₹{int(latest["income"]):,}</div>
            <span class="kpi-tag">This Month</span>
        </div>
        <div class="kpi-card red">
            <span class="kpi-icon">📤</span>
            <div class="kpi-label">Total Expenses</div>
            <div class="kpi-value">₹{int(latest["total_expense"]):,}</div>
            <span class="kpi-tag">This Month</span>
        </div>
        <div class="kpi-card green">
            <span class="kpi-icon">🏦</span>
            <div class="kpi-label">Net Savings</div>
            <div class="kpi-value">₹{int(latest["savings"]):,}</div>
            <span class="kpi-tag">This Month</span>
        </div>
        <div class="kpi-card purple">
            <span class="kpi-icon">🧬</span>
            <div class="kpi-label">Health Score</div>
            <div class="kpi-value">{score}<span style="font-size:1rem;color:#9F7AEA;font-weight:500;">/100</span></div>
            <span class="kpi-tag">AI Score</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ─────────────────────────────────────────────
    # HEALTH SCORE
    # ─────────────────────────────────────────────
    st.markdown('<div class="section-title">🧬 Financial Health</div>', unsafe_allow_html=True)

    if score > 80:
        ring_cls = "excellent"
        badge_cls = "badge-excellent"
        badge_txt = "🎉 Excellent"
        health_msg = "Your finances are in outstanding shape. You're saving well and managing expenses responsibly."
        health_headline = "Excellent Financial Health"
    elif score > 60:
        ring_cls = "good"
        badge_cls = "badge-good"
        badge_txt = "📈 Good"
        health_msg = "Solid financial position with room for improvement. Review discretionary spending to boost savings."
        health_headline = "Good Financial Standing"
    else:
        ring_cls = "poor"
        badge_cls = "badge-poor"
        badge_txt = "⚠️ Needs Attention"
        health_msg = "Your expenses are outpacing your income. Immediate action on spending categories is recommended."
        health_headline = "Financial Health Needs Attention"

    st.markdown(f"""
    <div class="health-wrapper">
        <div class="health-score-ring {ring_cls}">
            <span class="health-num">{score}</span>
            <span class="health-denom">/ 100</span>
        </div>
        <div class="health-text">
            <h3>{health_headline}</h3>
            <p>{health_msg}</p>
            <span class="health-badge {badge_cls}">{badge_txt}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ─────────────────────────────────────────────
    # EXPENSE + SAVINGS TREND
    # ─────────────────────────────────────────────
    st.markdown('<div class="section-title">📈 Trends</div>', unsafe_allow_html=True)

    col_exp, col_sav = st.columns(2)

    with col_exp:
        fig_exp = go.Figure()
        fig_exp.add_trace(go.Scatter(
            x=df["month"], y=df["total_expense"],
            mode='lines+markers',
            name='Expenses',
            line=dict(color='#FC8181', width=2.5, shape='spline', smoothing=0.6),
            marker=dict(size=7, color='#FC8181', line=dict(color='#0F1923', width=2)),
            fill='tozeroy',
            fillcolor='rgba(252,129,129,0.07)',
            hovertemplate='<b>%{x}</b><br>Expenses: ₹%{y:,.0f}<extra></extra>'
        ))
        layout = base_layout("Expense Trend")
        layout["xaxis"]["title"] = dict(text="Month", font=dict(color="#4A5568", size=11))
        layout["yaxis"]["title"] = dict(text="Amount (₹)", font=dict(color="#4A5568", size=11))
        fig_exp.update_layout(**layout)
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig_exp, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_sav:
        fig_sav = go.Figure()
        fig_sav.add_trace(go.Scatter(
            x=df["month"], y=df["savings"],
            mode='lines+markers',
            name='Savings',
            line=dict(color='#68D391', width=2.5, shape='spline', smoothing=0.6),
            marker=dict(size=7, color='#68D391', line=dict(color='#0F1923', width=2)),
            fill='tozeroy',
            fillcolor='rgba(104,211,145,0.07)',
            hovertemplate='<b>%{x}</b><br>Savings: ₹%{y:,.0f}<extra></extra>'
        ))
        layout2 = base_layout("Savings Trend")
        layout2["xaxis"]["title"] = dict(text="Month", font=dict(color="#4A5568", size=11))
        layout2["yaxis"]["title"] = dict(text="Amount (₹)", font=dict(color="#4A5568", size=11))
        fig_sav.update_layout(**layout2)
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig_sav, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ─────────────────────────────────────────────
    # DONUT + FEATURE IMPORTANCE
    # ─────────────────────────────────────────────
    st.markdown('<div class="section-title">🔍 Breakdown</div>', unsafe_allow_html=True)

    col_pie, col_imp = st.columns(2)

    with col_pie:
        donut_colors = ['#63B3ED','#F6AD55','#9F7AEA','#FC8181','#68D391','#4FD1C5']
        fig_pie = go.Figure(data=[go.Pie(
            labels=["Food","Travel","Shopping","Bills","Entertainment","Other"],
            values=[
                latest["food"], latest["travel"], latest["shopping"],
                latest["bills"], latest["entertainment"], latest["other_exp"]
            ],
            hole=0.62,
            marker=dict(colors=donut_colors, line=dict(color='#080C14', width=2)),
            textfont=dict(family="DM Sans", color="#E2E8F0", size=12),
            hovertemplate='<b>%{label}</b><br>₹%{value:,.0f} (%{percent})<extra></extra>',
            textinfo='label+percent',
        )])
        layout3 = base_layout("Expense Distribution")
        layout3["showlegend"] = True
        layout3["legend"]["orientation"] = "v"
        layout3["annotations"] = [dict(
            text=f"<b style='font-size:14px'>₹{int(latest['total_expense']):,}</b><br><span style='font-size:10px'>Total</span>",
            x=0.5, y=0.5, font_size=13, showarrow=False, font_color="#A0AEC0"
        )]
        fig_pie.update_layout(**layout3)
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig_pie, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_imp:
        imp_df = get_feature_importance(data)
        if imp_df is not None:
            bar_colors = ['#9F7AEA' if v == imp_df["Importance"].max() else '#4A5568' for v in imp_df["Importance"]]
            fig_imp = go.Figure([go.Bar(
                x=imp_df["Feature"],
                y=imp_df["Importance"],
                marker=dict(
                    color=bar_colors,
                    line=dict(color='rgba(0,0,0,0)', width=0),
                    opacity=0.9,
                ),
                hovertemplate='<b>%{x}</b><br>Importance: %{y:.4f}<extra></extra>',
            )])
            layout4 = base_layout("🧠 Feature Importance (ML Explainability)")
            layout4["xaxis"]["title"] = dict(text="Expense Category", font=dict(color="#4A5568", size=11))
            layout4["yaxis"]["title"] = dict(text="Importance Score", font=dict(color="#4A5568", size=11))
            layout4["bargap"] = 0.4
            fig_imp.update_layout(**layout4)
            st.markdown('<div class="chart-card">', unsafe_allow_html=True)
            st.plotly_chart(fig_imp, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

    # ─────────────────────────────────────────────
    # ML FORECAST
    # ─────────────────────────────────────────────
    st.markdown('<div class="section-title">🔮 ML Forecast</div>', unsafe_allow_html=True)

    pred = predict_expense(data)

    if pred:
        months   = df["month"].astype(str).tolist()
        expenses = df["total_expense"].tolist()

        fig_fc = go.Figure()
        fig_fc.add_trace(go.Scatter(
            x=months, y=expenses,
            mode='lines+markers',
            name='Past Expenses',
            line=dict(color='#63B3ED', width=2.5, shape='spline', smoothing=0.6),
            marker=dict(size=7, color='#63B3ED', line=dict(color='#0F1923', width=2)),
            hovertemplate='<b>%{x}</b><br>₹%{y:,.0f}<extra></extra>',
        ))
        fig_fc.add_trace(go.Scatter(
            x=[months[-1], "Next Month"],
            y=[expenses[-1], pred],
            mode='lines+markers',
            name='Forecast',
            line=dict(color='#F6AD55', dash='dot', width=2.5),
            marker=dict(size=9, color='#F6AD55', symbol='diamond', line=dict(color='#0F1923', width=2)),
            hovertemplate='<b>%{x}</b><br>Forecast: ₹%{y:,.0f}<extra></extra>',
        ))
        layout5 = base_layout("Expense Trend & Next Month Forecast")
        layout5["xaxis"]["title"] = dict(text="Month", font=dict(color="#4A5568", size=11))
        layout5["yaxis"]["title"] = dict(text="Amount (₹)", font=dict(color="#4A5568", size=11))
        fig_fc.update_layout(**layout5)
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig_fc, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown(f'<div class="pred-box">🔮 &nbsp; Predicted Next Month Expense: &nbsp;<b>₹{int(pred):,}</b></div>', unsafe_allow_html=True)

        if pred > latest["income"]:
            st.markdown('<div class="forecast-alert danger">⚠️ &nbsp; Next month predicted overspending! Expenses may exceed income.</div>', unsafe_allow_html=True)
        elif pred > latest["total_expense"]:
            st.markdown('<div class="forecast-alert warning">📈 &nbsp; Expenses likely to increase next month. Plan accordingly.</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="forecast-alert success">✅ &nbsp; Stable financial trend predicted for next month.</div>', unsafe_allow_html=True)

    # ─────────────────────────────────────────────
    # RECOMMENDATIONS
    # ─────────────────────────────────────────────
    st.markdown('<div class="section-title">💡 Smart Recommendations</div>', unsafe_allow_html=True)

    recommendations = {
        "Bills":         latest["bills"] * 0.15,
        "Food":          latest["food"] * 0.1,
        "Travel":        latest["travel"] * 0.15,
        "Shopping":      latest["shopping"] * 0.2,
        "Entertainment": latest["entertainment"] * 0.2,
        "Other":         latest["other_exp"] * 0.1,
        "EMI":           latest["emi"] * 0.1
    }

    rec_icons = {
        "Bills": "🧾", "Food": "🍽️", "Travel": "🚗",
        "Shopping": "🛍️", "Entertainment": "🎬", "Other": "📦", "EMI": "🏦"
    }

    cols = st.columns(4)
    for i, (cat, val) in enumerate(recommendations.items()):
        with cols[i % 4]:
            st.markdown(f"""
            <div class="rec-card">
                <div class="rec-cat">{rec_icons.get(cat, '📌')} {cat}</div>
                <div class="rec-label">Suggested Reduction</div>
                <div class="rec-val">₹{int(val):,}</div>
            </div>
            """, unsafe_allow_html=True)

    # ─────────────────────────────────────────────
    # SAVINGS OVERVIEW
    # ─────────────────────────────────────────────
    st.markdown('<div class="section-title">💰 Savings Overview</div>', unsafe_allow_html=True)

    total_exp  = latest["total_expense"]
    reduction  = sum(recommendations.values())
    new_exp    = total_exp - reduction
    new_savings = latest["income"] - new_exp

    st.markdown(f"""
    <div class="savings-row">
        <div class="savings-box current">
            <div class="savings-box-label">📉 Current Savings</div>
            <div class="savings-box-value">₹{int(latest["savings"]):,}</div>
        </div>
        <div class="savings-box projected">
            <div class="savings-box-label">📈 After Recommendations</div>
            <div class="savings-box-value">₹{int(new_savings):,}</div>
        </div>
    </div>
    <div class="info-pill">
        💡 &nbsp; Applying all recommendations saves an additional &nbsp;<b>₹{int(reduction):,}</b>&nbsp; per month.
    </div>
    """, unsafe_allow_html=True)

    # ─────────────────────────────────────────────
    # AUTOMATION ENGINE
    # ─────────────────────────────────────────────
    st.markdown('<div class="section-title">⚡ Automation Engine</div>', unsafe_allow_html=True)

    actions = run_automation(data)

    if actions:
        for a in actions:
            txt_lower = a.lower()
            if any(w in txt_lower for w in ["critical","overspend","danger","exceed"]):
                cls = "alert-error"; icon = "🚨"
            elif any(w in txt_lower for w in ["warning","increase","risk","watch"]):
                cls = "alert-warn"; icon = "⚠️"
            else:
                cls = "alert-info"; icon = "ℹ️"

            st.markdown(f"""
            <div class="alert-item {cls}">
                <div class="alert-icon">{icon}</div>
                <div class="alert-text">{a}</div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="all-clear">
            ✅ &nbsp; All systems clear — your budget is healthy and within optimal thresholds.
        </div>
        """, unsafe_allow_html=True)

else:
    st.markdown("""
    <div class="no-data">
        <h2>No Data Yet</h2>
        <p>Add your first monthly entry using the sidebar to get started.</p>
    </div>
    """, unsafe_allow_html=True)