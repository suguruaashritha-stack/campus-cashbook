from datetime import date
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st


DATA_FILE = Path("student_expenses.csv")

CATEGORIES = {
    "Food": {"icon": "Food", "color": "#ef476f"},
    "Transport": {"icon": "Bus", "color": "#118ab2"},
    "Books": {"icon": "Books", "color": "#073b4c"},
    "Rent": {"icon": "Room", "color": "#8d99ae"},
    "Entertainment": {"icon": "Fun", "color": "#ffd166"},
    "Health": {"icon": "Care", "color": "#06d6a0"},
    "Shopping": {"icon": "Shop", "color": "#f77f00"},
    "Other": {"icon": "More", "color": "#8338ec"},
}


st.set_page_config(
    page_title="Campus Cashbook",
    page_icon="CC",
    layout="wide",
)


def inject_styles():
    st.markdown(
        """
        <style>
            .stApp {
                background:
                    radial-gradient(circle at top left, rgba(6, 214, 160, .20), transparent 32rem),
                    linear-gradient(135deg, #f8fafc 0%, #eef6f4 46%, #fdf7ed 100%);
                color: #102027;
            }
            [data-testid="stSidebar"] {
                background: #102027;
            }
            [data-testid="stSidebar"] * {
                color: #f8fafc;
            }
            .title-wrap {
                padding: 1.2rem 0 .7rem;
                border-bottom: 1px solid rgba(16, 32, 39, .12);
                margin-bottom: 1rem;
            }
            .app-title {
                font-size: clamp(2rem, 5vw, 4rem);
                font-weight: 850;
                line-height: .95;
                color: #102027;
                margin: 0;
            }
            .app-subtitle {
                color: #41545c;
                font-size: 1.05rem;
                margin-top: .55rem;
                max-width: 58rem;
            }
            .metric-card {
                background: rgba(255, 255, 255, .82);
                border: 1px solid rgba(16, 32, 39, .10);
                border-radius: 8px;
                padding: 1rem;
                box-shadow: 0 12px 30px rgba(16, 32, 39, .08);
                min-height: 7.2rem;
            }
            .metric-label {
                color: #607178;
                font-size: .82rem;
                text-transform: uppercase;
                letter-spacing: .04rem;
                font-weight: 700;
            }
            .metric-value {
                color: #102027;
                font-size: 1.75rem;
                font-weight: 850;
                margin-top: .3rem;
            }
            .metric-note {
                color: #607178;
                font-size: .9rem;
                margin-top: .25rem;
            }
            .insight-strip {
                background: #102027;
                color: #f8fafc;
                border-radius: 8px;
                padding: 1rem 1.1rem;
                margin: 1rem 0;
                font-weight: 650;
            }
            .section-title {
                color: #102027;
                font-size: 1.15rem;
                font-weight: 800;
                margin: .4rem 0 .6rem;
            }
            div[data-testid="stMetricValue"] {
                color: #102027;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def load_expenses():
    if DATA_FILE.exists():
        df = pd.read_csv(DATA_FILE)
    else:
        df = pd.DataFrame(
            columns=["date", "category", "amount", "note", "payment_mode"]
        )

    if not df.empty:
        df["date"] = pd.to_datetime(df["date"]).dt.date
        df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0)

    return df


def save_expense(expense):
    df = load_expenses()
    df = pd.concat([df, pd.DataFrame([expense])], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)


def money(value):
    return f"₹{value:,.0f}"


def build_month_frame(df, selected_month):
    if df.empty:
        return df

    working = df.copy()
    working["date"] = pd.to_datetime(working["date"])
    working["month"] = working["date"].dt.to_period("M").astype(str)
    return working[working["month"] == selected_month].copy()


def make_pie_chart(category_totals):
    fig, ax = plt.subplots(figsize=(5.5, 5.5), facecolor="none")
    colors = [CATEGORIES.get(cat, CATEGORIES["Other"])["color"] for cat in category_totals.index]
    wedges, texts, autotexts = ax.pie(
        category_totals.values,
        labels=category_totals.index,
        autopct="%1.0f%%",
        startangle=110,
        colors=colors,
        wedgeprops={"linewidth": 2, "edgecolor": "white"},
        textprops={"color": "#102027", "fontsize": 10},
    )
    for autotext in autotexts:
        autotext.set_color("white")
        autotext.set_weight("bold")
    ax.set_title("Where the money went", fontsize=14, fontweight="bold", color="#102027")
    return fig


def make_trend_chart(month_df):
    daily = (
        month_df.groupby("date", as_index=False)["amount"]
        .sum()
        .sort_values("date")
    )

    fig, ax = plt.subplots(figsize=(9, 4.2), facecolor="none")
    ax.plot(
        daily["date"],
        daily["amount"],
        color="#118ab2",
        linewidth=3,
        marker="o",
        markersize=6,
    )
    ax.fill_between(daily["date"], daily["amount"], color="#118ab2", alpha=.15)
    ax.set_title("Daily spending trend", fontsize=14, fontweight="bold", color="#102027")
    ax.set_ylabel("Amount spent")
    ax.grid(axis="y", alpha=.22)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(axis="x", rotation=25)
    return fig


def get_insight(month_df, budget):
    if month_df.empty:
        return "Start logging today's tiny expenses. The quiet ones are usually the plot twist."

    total = month_df["amount"].sum()
    top_category = month_df.groupby("category")["amount"].sum().idxmax()
    top_value = month_df.groupby("category")["amount"].sum().max()
    daily_average = month_df.groupby("date")["amount"].sum().mean()

    if budget and total > budget:
        return (
            f"Budget alert: you are {money(total - budget)} over. "
            f"{top_category} is leading the story at {money(top_value)}."
        )

    if budget:
        remaining = budget - total
        return (
            f"You have {money(remaining)} left this month. "
            f"Average daily spend is {money(daily_average)}, with {top_category} on top."
        )

    return (
        f"{top_category} is your biggest category at {money(top_value)}. "
        f"Your average tracked day costs {money(daily_average)}."
    )


inject_styles()

df = load_expenses()
today_month = date.today().strftime("%Y-%m")

if df.empty:
    month_options = [today_month]
else:
    month_options = sorted(
        pd.to_datetime(df["date"]).dt.to_period("M").astype(str).unique(),
        reverse=True,
    )
    if today_month not in month_options:
        month_options.insert(0, today_month)

with st.sidebar:
    st.header("Add Expense")
    with st.form("expense_form", clear_on_submit=True):
        expense_date = st.date_input("Date", value=date.today())
        category = st.selectbox("Category", list(CATEGORIES.keys()))
        amount = st.number_input("Amount", min_value=0.0, step=10.0, format="%.2f")
        payment_mode = st.selectbox(
            "Payment mode",
            ["UPI", "Cash", "Card", "Net banking", "Borrowed"],
        )
        note = st.text_input("Note", placeholder="chai, metro pass, lab printout...")
        submitted = st.form_submit_button("Log expense", use_container_width=True)

    if submitted:
        if amount <= 0:
            st.warning("Add an amount greater than zero.")
        else:
            save_expense(
                {
                    "date": expense_date.isoformat(),
                    "category": category,
                    "amount": amount,
                    "note": note.strip() or "No note",
                    "payment_mode": payment_mode,
                }
            )
            st.success("Expense added.")
            st.rerun()

    st.divider()
    selected_month = st.selectbox("Analytics month", month_options)
    monthly_budget = st.number_input(
        "Monthly budget",
        min_value=0.0,
        value=8000.0,
        step=500.0,
        format="%.0f",
    )

st.markdown(
    """
    <div class="title-wrap">
        <h1 class="app-title">Campus Cashbook</h1>
        <p class="app-subtitle">
            A student expense tracker with daily logging, monthly analytics,
            category breakdowns, and spending trends that make your money habits visible.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

month_df = build_month_frame(df, selected_month)

total_spent = month_df["amount"].sum() if not month_df.empty else 0
expense_count = len(month_df)
daily_average = month_df.groupby("date")["amount"].sum().mean() if not month_df.empty else 0
remaining_budget = monthly_budget - total_spent

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">Month Spend</div>
            <div class="metric-value">{money(total_spent)}</div>
            <div class="metric-note">{expense_count} logged expenses</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col2:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">Budget Left</div>
            <div class="metric-value">{money(remaining_budget)}</div>
            <div class="metric-note">{'Still breathing' if remaining_budget >= 0 else 'Time to slow down'}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col3:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">Daily Average</div>
            <div class="metric-value">{money(daily_average)}</div>
            <div class="metric-note">Across tracked days</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col4:
    top_category = (
        month_df.groupby("category")["amount"].sum().idxmax()
        if not month_df.empty
        else "None"
    )
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">Top Category</div>
            <div class="metric-value">{top_category}</div>
            <div class="metric-note">Biggest slice this month</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    f"""<div class="insight-strip">{get_insight(month_df, monthly_budget)}</div>""",
    unsafe_allow_html=True,
)

if monthly_budget > 0:
    progress = min(total_spent / monthly_budget, 1)
    st.progress(progress, text=f"{money(total_spent)} of {money(monthly_budget)} used")

if month_df.empty:
    st.info("No expenses for this month yet. Add one from the sidebar to wake up the dashboard.")
else:
    left, right = st.columns([1, 1])

    with left:
        category_totals = month_df.groupby("category")["amount"].sum().sort_values(ascending=False)
        st.pyplot(make_pie_chart(category_totals), use_container_width=True)

    with right:
        st.pyplot(make_trend_chart(month_df), use_container_width=True)

    st.markdown('<div class="section-title">Category Scoreboard</div>', unsafe_allow_html=True)
    scoreboard = category_totals.reset_index()
    scoreboard.columns = ["Category", "Total"]
    scoreboard["Share"] = (scoreboard["Total"] / total_spent * 100).round(1).astype(str) + "%"
    scoreboard["Total"] = scoreboard["Total"].map(money)
    st.dataframe(scoreboard, use_container_width=True, hide_index=True)

    st.markdown('<div class="section-title">Recent Expense Log</div>', unsafe_allow_html=True)
    log_df = month_df.sort_values("date", ascending=False)[
        ["date", "category", "amount", "payment_mode", "note"]
    ].copy()
    log_df["amount"] = log_df["amount"].map(money)
    st.dataframe(log_df, use_container_width=True, hide_index=True)

    csv = month_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download this month's CSV",
        data=csv,
        file_name=f"expenses_{selected_month}.csv",
        mime="text/csv",
        use_container_width=True,
    )
