import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

# ─────────────────────────── PAGE CONFIG ────────────────────────────
st.set_page_config(
    page_title="Student Performance Analyzer",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────── CUSTOM CSS ─────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');

    html, body, [class*="css"] { font-family: 'Poppins', sans-serif; }

    .header-box {
        background: linear-gradient(135deg, #1a237e 0%, #283593 50%, #3949ab 100%);
        border-radius: 16px;
        padding: 28px 36px;
        text-align: center;
        color: white;
        margin-bottom: 28px;
        box-shadow: 0 8px 32px rgba(26,35,126,0.3);
    }
    .header-box .college { font-size: 22px; font-weight: 700; letter-spacing: 1px; }
    .header-box .dept    { font-size: 16px; font-weight: 500; margin-top: 4px; opacity: .9; }
    .header-box .title   { font-size: 26px; font-weight: 700; margin: 14px 0 6px;
                           color: #ffd54f; text-shadow: 1px 1px 4px rgba(0,0,0,.4); }
    .header-box .team    { font-size: 13px; opacity: .85; line-height: 1.7; margin-top: 8px; }
    .header-box .guide   { font-size: 14px; font-weight: 600; color: #ffd54f; margin-top: 6px; }
    .logo-circle {
        width: 80px; height: 80px; border-radius: 50%;
        background: white; display: flex; align-items: center; justify-content: center;
        font-size: 36px; margin: 0 auto 12px; box-shadow: 0 4px 12px rgba(0,0,0,.2);
    }

    .risk-high   { background: #ffebee; border-left: 5px solid #f44336;
                   padding: 12px 16px; border-radius: 8px; margin: 6px 0; }
    .risk-medium { background: #fff8e1; border-left: 5px solid #ff9800;
                   padding: 12px 16px; border-radius: 8px; margin: 6px 0; }
    .risk-low    { background: #e8f5e9; border-left: 5px solid #4caf50;
                   padding: 12px 16px; border-radius: 8px; margin: 6px 0; }

    .metric-card {
        background: white; border-radius: 12px; padding: 20px;
        box-shadow: 0 2px 12px rgba(0,0,0,.08); text-align: center; height: 100%;
    }
    .metric-card .val { font-size: 32px; font-weight: 700; }
    .metric-card .lbl { font-size: 13px; color: #666; margin-top: 4px; }

    .stButton>button {
        background: linear-gradient(135deg, #1a237e, #3949ab);
        color: white; border: none; border-radius: 8px;
        padding: 10px 24px; font-weight: 600; width: 100%;
    }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────── HEADER ─────────────────────────────────
st.markdown("""
<div class="header-box">
    <div class="logo-circle">🎓</div>
    <div class="college">SRI VENKATESHWARA COLLEGE OF ENGINEERING & TECHNOLOGY</div>
    <div class="dept">Department of Computer Science & Engineering</div>
    <div class="title">🔍 Student Performance Analyzer — At-Risk Early Detection System</div>
    <div class="team">
        <b>Team Members:</b><br>
        Roll No: 21CS001 &nbsp;|&nbsp; Name: Aisha Mehta &nbsp;&nbsp;
        Roll No: 21CS002 &nbsp;|&nbsp; Name: Rahul Sharma<br>
        Roll No: 21CS003 &nbsp;|&nbsp; Name: Priya Nair &nbsp;&nbsp;&nbsp;
        Roll No: 21CS004 &nbsp;|&nbsp; Name: Kiran Reddy
    </div>
    <div class="guide">Project Guide: Dr. D. Radhika, Associate Professor</div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────── HELPERS ────────────────────────────────
def generate_sample_data(n=30):
    np.random.seed(42)
    names = [f"Student_{i+1:02d}" for i in range(n)]
    data = {
        "Name": names,
        "Roll_No": [f"21CS{i+1:03d}" for i in range(n)],
        "Internal_Marks": np.clip(np.random.normal(65, 18, n), 10, 100).astype(int),
        "Attendance_%": np.clip(np.random.normal(72, 20, n), 20, 100).astype(int),
        "Assignment_Score": np.clip(np.random.normal(70, 15, n), 10, 100).astype(int),
        "Lab_Score": np.clip(np.random.normal(68, 16, n), 10, 100).astype(int),
        "Mid_Term": np.clip(np.random.normal(60, 20, n), 10, 100).astype(int),
    }
    return pd.DataFrame(data)

def compute_risk(row):
    score = 0
    score += max(0, (50 - row["Internal_Marks"]) * 0.4)
    score += max(0, (60 - row["Attendance_%"]) * 0.35)
    score += max(0, (50 - row["Assignment_Score"]) * 0.15)
    score += max(0, (50 - row["Lab_Score"]) * 0.10)
    risk_pct = min(100, score * 1.5)
    if risk_pct >= 60:
        label = "🔴 High"
    elif risk_pct >= 30:
        label = "🟡 Medium"
    else:
        label = "🟢 Low"
    return round(risk_pct, 1), label

def get_suggestions(row, risk_label):
    tips = []
    if row["Attendance_%"] < 60:
        tips.append("📅 Attendance is critically low — arrange a parent meeting immediately.")
    elif row["Attendance_%"] < 75:
        tips.append("📅 Attendance below 75% — issue formal warning and monitor weekly.")
    if row["Internal_Marks"] < 40:
        tips.append("📚 Internal marks very poor — schedule remedial classes & extra assessments.")
    elif row["Internal_Marks"] < 55:
        tips.append("📚 Internal marks below average — assign peer tutoring sessions.")
    if row["Assignment_Score"] < 50:
        tips.append("📝 Assignment completion poor — set strict deadlines with faculty follow-up.")
    if row["Lab_Score"] < 50:
        tips.append("🔬 Lab performance weak — provide additional lab practice hours.")
    if not tips:
        tips.append("✅ Student is performing well — keep motivating with merit recognition.")
    return tips

# ─────────────────────────── SIDEBAR ────────────────────────────────
st.sidebar.image("https://via.placeholder.com/280x80/1a237e/ffffff?text=Teacher+Dashboard",
                 use_column_width=True)
st.sidebar.markdown("## ⚙️ Dashboard Controls")

mode = st.sidebar.radio("Data Input Mode", ["📊 Use Sample Data", "✍️ Enter Manually", "📂 Upload CSV"])

# ─────────────────────────── DATA INPUT ─────────────────────────────
df = None

if mode == "📊 Use Sample Data":
    df = generate_sample_data(30)
    st.sidebar.success("Sample data loaded (30 students)")

elif mode == "✍️ Enter Manually":
    st.subheader("✍️ Enter Student Details")
    with st.form("manual_form"):
        cols = st.columns(2)
        s_name  = cols[0].text_input("Student Name")
        s_roll  = cols[1].text_input("Roll Number")
        cols2 = st.columns(3)
        s_int   = cols2[0].slider("Internal Marks", 0, 100, 65)
        s_att   = cols2[1].slider("Attendance %",   0, 100, 75)
        s_asgn  = cols2[2].slider("Assignment Score",0,100, 70)
        cols3 = st.columns(2)
        s_lab   = cols3[0].slider("Lab Score",   0, 100, 68)
        s_mid   = cols3[1].slider("Mid Term",    0, 100, 60)
        submitted = st.form_submit_button("➕ Add & Analyze")
    if submitted and s_name:
        df = pd.DataFrame([{
            "Name": s_name, "Roll_No": s_roll,
            "Internal_Marks": s_int, "Attendance_%": s_att,
            "Assignment_Score": s_asgn, "Lab_Score": s_lab, "Mid_Term": s_mid
        }])

elif mode == "📂 Upload CSV":
    uploaded = st.file_uploader("Upload CSV (columns: Name, Roll_No, Internal_Marks, Attendance_%, Assignment_Score, Lab_Score, Mid_Term)")
    if uploaded:
        df = pd.read_csv(uploaded)
        st.success(f"Loaded {len(df)} students from CSV")

# ─────────────────────────── ANALYSIS ───────────────────────────────
if df is not None and not df.empty:
    df[["Risk_Score", "Risk_Level"]] = df.apply(
        lambda r: pd.Series(compute_risk(r)), axis=1)
    df["Suggestions"] = df.apply(
        lambda r: get_suggestions(r, r["Risk_Level"]), axis=1)

    high   = df[df["Risk_Level"].str.contains("High")]
    medium = df[df["Risk_Level"].str.contains("Medium")]
    low    = df[df["Risk_Level"].str.contains("Low")]

    # ── Summary Metrics ──
    st.markdown("## 📊 Dashboard Overview")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f"""<div class="metric-card">
            <div class="val" style="color:#1a237e">{len(df)}</div>
            <div class="lbl">Total Students</div></div>""", unsafe_allow_html=True)
    with c2:
        st.markdown(f"""<div class="metric-card">
            <div class="val" style="color:#f44336">{len(high)}</div>
            <div class="lbl">🔴 High Risk</div></div>""", unsafe_allow_html=True)
    with c3:
        st.markdown(f"""<div class="metric-card">
            <div class="val" style="color:#ff9800">{len(medium)}</div>
            <div class="lbl">🟡 Medium Risk</div></div>""", unsafe_allow_html=True)
    with c4:
        st.markdown(f"""<div class="metric-card">
            <div class="val" style="color:#4caf50">{len(low)}</div>
            <div class="lbl">🟢 Low Risk</div></div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Visualizations ──
    st.markdown("## 📈 Performance Analytics")
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Risk Distribution", "📉 Score Analysis",
                                       "🌡️ Heatmap", "🏆 Rankings"])

    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            pie_data = df["Risk_Level"].value_counts().reset_index()
            pie_data.columns = ["Risk", "Count"]
            fig = px.pie(pie_data, names="Risk", values="Count",
                         title="Risk Distribution",
                         color_discrete_sequence=["#f44336","#ff9800","#4caf50"])
            fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            fig2 = px.histogram(df, x="Risk_Score", nbins=20,
                                title="Risk Score Distribution",
                                color_discrete_sequence=["#3949ab"])
            fig2.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig2, use_container_width=True)

    with tab2:
        metrics = ["Internal_Marks","Attendance_%","Assignment_Score","Lab_Score","Mid_Term"]
        fig3 = px.box(df.melt(value_vars=metrics, var_name="Metric", value_name="Score"),
                      x="Metric", y="Score", color="Metric",
                      title="Score Distribution Across Parameters",
                      color_discrete_sequence=px.colors.qualitative.Set2)
        fig3.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig3, use_container_width=True)

        fig4 = px.scatter(df, x="Attendance_%", y="Internal_Marks",
                          color="Risk_Level", size="Risk_Score",
                          hover_data=["Name","Roll_No"],
                          title="Attendance vs Internal Marks",
                          color_discrete_map={"🔴 High":"#f44336","🟡 Medium":"#ff9800","🟢 Low":"#4caf50"})
        fig4.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig4, use_container_width=True)

    with tab3:
        heat_df = df[["Name"] + metrics].set_index("Name")
        fig5 = px.imshow(heat_df.T, aspect="auto",
                         color_continuous_scale="RdYlGn",
                         title="Performance Heatmap (Red=Low, Green=High)",
                         zmin=0, zmax=100)
        fig5.update_layout(height=350,
                           plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig5, use_container_width=True)

    with tab4:
        top10 = df.nsmallest(10,"Risk_Score")[["Name","Roll_No","Internal_Marks",
                                               "Attendance_%","Risk_Score","Risk_Level"]]
        st.markdown("#### 🏅 Top 10 Best Performers (Lowest Risk)")
        st.dataframe(top10.style.background_gradient(
            cmap="Greens", subset=["Internal_Marks","Attendance_%"]), use_container_width=True)

    # ── Alert Panel ──
    st.markdown("---")
    st.markdown("## 🚨 At-Risk Student Alerts & Intervention Suggestions")

    filter_risk = st.multiselect("Filter by Risk Level",
                                 ["🔴 High","🟡 Medium","🟢 Low"],
                                 default=["🔴 High","🟡 Medium"])

    filtered = df[df["Risk_Level"].isin(filter_risk)].sort_values("Risk_Score", ascending=False)

    for _, row in filtered.iterrows():
        css_cls = "risk-high" if "High" in row["Risk_Level"] else (
                  "risk-medium" if "Medium" in row["Risk_Level"] else "risk-low")
        with st.expander(f"{row['Risk_Level']}  |  {row['Name']}  ({row['Roll_No']})  "
                         f"—  Risk Score: {row['Risk_Score']}%"):
            c1, c2, c3, c4, c5 = st.columns(5)
            c1.metric("Internal Marks", f"{row['Internal_Marks']}/100")
            c2.metric("Attendance", f"{row['Attendance_%']}%")
            c3.metric("Assignments", f"{row['Assignment_Score']}/100")
            c4.metric("Lab Score", f"{row['Lab_Score']}/100")
            c5.metric("Mid Term", f"{row['Mid_Term']}/100")

            # Radar chart
            categories = ["Internal","Attendance","Assignment","Lab","Mid Term"]
            vals = [row["Internal_Marks"], row["Attendance_%"],
                    row["Assignment_Score"], row["Lab_Score"], row["Mid_Term"]]
            fig_r = go.Figure(go.Scatterpolar(r=vals+[vals[0]],
                                              theta=categories+[categories[0]],
                                              fill='toself',
                                              line_color='#3949ab'))
            fig_r.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0,100])),
                                 height=280, margin=dict(l=40,r=40,t=20,b=20),
                                 paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_r, use_container_width=True)

            st.markdown("**📋 Intervention Suggestions:**")
            for tip in row["Suggestions"]:
                st.markdown(f"- {tip}")
            st.markdown(f"<div class='{css_cls}'>"
                        f"<b>Risk Score: {row['Risk_Score']}%</b> — {row['Risk_Level']}</div>",
                        unsafe_allow_html=True)

    # ── Full Data Table ──
    st.markdown("---")
    st.markdown("## 📋 Complete Student Data")
    display_cols = ["Name","Roll_No","Internal_Marks","Attendance_%",
                    "Assignment_Score","Lab_Score","Mid_Term","Risk_Score","Risk_Level"]
    st.dataframe(
        df[display_cols].style
          .background_gradient(cmap="RdYlGn", subset=["Internal_Marks","Attendance_%","Risk_Score"])
          .format({"Risk_Score": "{:.1f}"}),
        use_container_width=True
    )

    # ── Download ──
    csv = df[display_cols].to_csv(index=False).encode()
    st.download_button("⬇️ Download Report as CSV", csv,
                       "student_risk_report.csv", "text/csv")

else:
    st.info("👈 Please select a data input mode from the sidebar to begin analysis.")
    st.markdown("""
    <div style="background:#e8eaf6;border-radius:12px;padding:24px;text-align:center;margin-top:20px">
        <h3>🎯 How to Use This Dashboard</h3>
        <p><b>Step 1:</b> Choose data input mode from the sidebar</p>
        <p><b>Step 2:</b> Load or enter student data (marks, attendance, assignments)</p>
        <p><b>Step 3:</b> View automated risk analysis, visualizations & intervention suggestions</p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""<div style='text-align:center;color:#9e9e9e;font-size:12px'>
    © 2024 Sri Venkateshwara College of Engineering & Technology | 
    Dept. of CSE | Guide: Dr. D. Radhika
</div>""", unsafe_allow_html=True)
