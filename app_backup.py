from pathlib import Path
from math import ceil

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="CanteenWise | Food Analytics",
    page_icon="🍃",
    layout="wide",
    initial_sidebar_state="expanded"
)

DATA_FILE = Path(__file__).parent / "sample_data.csv"

EMERALD = "#10B981"
MINT = "#6EE7B7"
TEAL = "#2DD4BF"
ORANGE = "#F59E0B"
RED = "#FB7185"

PLOT_COLORS = [EMERALD, TEAL, ORANGE, "#8B5CF6"]


# =========================================================
# 2. APPLE VISION GLASS DESIGN SYSTEM
# =========================================================

st.markdown("""
<style>

/* ---------- GLOBAL ---------- */

.stApp {
    background:
        radial-gradient(
            circle at 10% 5%,
            rgba(16, 185, 129, 0.13),
            transparent 32%
        ),
        radial-gradient(
            circle at 90% 15%,
            rgba(45, 212, 191, 0.09),
            transparent 28%
        ),
        radial-gradient(
            circle at 55% 100%,
            rgba(16, 185, 129, 0.07),
            transparent 35%
        ),
        #080F12;

    color: #E5F5EF;
}

.block-container {
    max-width: 1550px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* ---------- TYPOGRAPHY ---------- */

html, body, [class*="css"] {
    font-family: Inter, -apple-system, BlinkMacSystemFont,
                 "Segoe UI", sans-serif;
}

h1, h2, h3 {
    color: #F0FDF8 !important;
    letter-spacing: -0.7px;
}

h1 {
    font-weight: 800 !important;
}

h2, h3 {
    font-weight: 700 !important;
}

p, label, span {
    color: #C1D5CD;
}

[data-testid="stCaptionContainer"] {
    color: #91AAA0 !important;
}

/* ---------- SIDEBAR ---------- */

[data-testid="stSidebar"] {
    background:
        linear-gradient(
            180deg,
            rgba(13, 29, 27, 0.98),
            rgba(7, 17, 18, 0.99)
        );

    border-right: 1px solid rgba(110, 231, 183, 0.13);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}

.sidebar-logo {
    text-align: left;
    padding: 22px 17px;
    margin-bottom: 25px;

    background: linear-gradient(
        145deg,
        rgba(30, 70, 59, 0.65),
        rgba(12, 35, 31, 0.8)
    );

    border: 1px solid rgba(110, 231, 183, 0.22);
    border-radius: 20px;

    box-shadow:
        0 15px 35px rgba(0, 0, 0, 0.25),
        inset 0 1px 0 rgba(255,255,255,0.08);

    transition: 0.3s ease;
}

.sidebar-logo:hover {
    transform: translateY(-3px);
    border-color: rgba(110, 231, 183, 0.5);
}

.logo-symbol {
    font-size: 30px;
    margin-bottom: 8px;
}

.logo-name {
    color: #ECFDF5;
    font-size: 25px;
    font-weight: 850;
    letter-spacing: -1px;
}

.logo-name span {
    color: #34D399;
}

.logo-tagline {
    color: #8EB8A6;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-top: 7px;
}

/* Sidebar radio navigation */

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 10px 12px;
    border-radius: 12px;
    transition: all 0.25s ease;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(16, 185, 129, 0.10);
    transform: translateX(3px);
}

[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    color: #C6D9D1 !important;
    font-size: 13px;
    font-weight: 550;
}

.sidebar-footer {
    margin-top: 30px;
    padding: 15px;
    border-radius: 15px;
    background: rgba(16, 185, 129, 0.08);
    border: 1px solid rgba(16, 185, 129, 0.15);
    color: #A7F3D0;
    font-size: 12px;
}

/* ---------- GLASS CARDS ---------- */

.glass-card {
    position: relative;
    overflow: hidden;

    background: linear-gradient(
        145deg,
        rgba(30, 48, 47, 0.76),
        rgba(13, 27, 28, 0.82)
    );

    border: 1px solid rgba(167, 243, 208, 0.13);
    border-radius: 20px;

    padding: 22px;

    box-shadow:
        0 15px 35px rgba(0, 0, 0, 0.22),
        inset 0 1px 0 rgba(255,255,255,0.06);

    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);

    transition: transform 0.3s ease,
                border-color 0.3s ease,
                box-shadow 0.3s ease;

    animation: cardEnter 0.6s ease both;
}

.glass-card:hover {
    transform: translateY(-5px);
    border-color: rgba(52, 211, 153, 0.38);

    box-shadow:
        0 20px 45px rgba(0, 0, 0, 0.30),
        0 0 20px rgba(16, 185, 129, 0.07);
}

@keyframes cardEnter {
    from {
        opacity: 0;
        transform: translateY(12px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.metric-label {
    font-size: 12px;
    color: #9BB9AC;
    font-weight: 650;
    letter-spacing: 0.5px;
}

.metric-value {
    font-size: clamp(23px, 3vw, 32px);
    font-weight: 850;
    color: #F0FDF4;
    margin-top: 12px;
    letter-spacing: -1px;
}

.metric-icon {
    float: right;
    font-size: 23px;
    padding: 8px;
    background: rgba(16, 185, 129, 0.12);
    border-radius: 12px;
}

.metric-note {
    color: #6EE7B7;
    font-size: 11px;
    margin-top: 8px;
}

/* ---------- SECTION HEADER ---------- */

.section-heading {
    color: #ECFDF5;
    font-size: 19px;
    font-weight: 750;
    margin-top: 24px;
    margin-bottom: 5px;
}

.section-subheading {
    color: #8CA99C;
    font-size: 12px;
    margin-bottom: 17px;
}

/* ---------- PLOTLY / DATAFRAME ---------- */

[data-testid="stPlotlyChart"] {
    background: rgba(18, 32, 32, 0.62);
    border: 1px solid rgba(167, 243, 208, 0.10);
    border-radius: 18px;
    padding: 10px;
    transition: 0.3s ease;
}

[data-testid="stPlotlyChart"]:hover {
    border-color: rgba(16, 185, 129, 0.25);
}

[data-testid="stDataFrame"] {
    border: 1px solid rgba(167, 243, 208, 0.12);
    border-radius: 15px;
    overflow: hidden;
}

/* ---------- INPUTS ---------- */

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
div[data-baseweb="textarea"] > div {
    background: rgba(20, 38, 36, 0.9) !important;
    border: 1px solid rgba(110, 231, 183, 0.20) !important;
    border-radius: 12px !important;
}

.stNumberInput input,
.stTextInput input {
    color: #ECFDF5 !important;
}

.stButton button,
.stDownloadButton button,
[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(
        120deg,
        #059669,
        #10B981
    ) !important;

    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    padding: 10px 18px !important;
    transition: all 0.25s ease !important;
}

.stButton button:hover,
.stDownloadButton button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 22px rgba(16,185,129,0.24);
}

/* ---------- DIVIDERS ---------- */

hr {
    border-color: rgba(167, 243, 208, 0.12) !important;
}

/* ---------- ALERTS ---------- */

[data-testid="stAlert"] {
    border-radius: 14px;
    border: 1px solid rgba(167, 243, 208, 0.12);
}

/* ---------- RESPONSIVE ---------- */

@media (max-width: 768px) {
    .block-container {
        padding: 1rem;
    }

    .glass-card {
        padding: 16px;
    }

    .metric-value {
        font-size: 24px;
    }

    .sidebar-logo {
        padding: 16px;
    }
}

/* ---------- ACCESSIBILITY ---------- */

@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: 0.01ms !important;
        transition-duration: 0.01ms !important;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. HELPER FUNCTIONS
# =========================================================

def section_header(title, subtitle=""):
    st.markdown(
        f"""
        <div class="section-heading">{title}</div>
        <div class="section-subheading">{subtitle}</div>
        """,
        unsafe_allow_html=True
    )


def glass_metric(label, value, icon, note):
    st.markdown(
        f"""
        <div class="glass-card">
            <div class="metric-icon">{icon}</div>
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def style_chart(fig, height=380):
    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter, Segoe UI, sans-serif",
            color="#B8D0C5",
            size=12
        ),
        title_font=dict(
            size=16,
            color="#ECFDF5"
        ),
        margin=dict(l=20, r=20, t=65, b=25),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),
        hoverlabel=dict(
            bgcolor="#10231E",
            font_color="#ECFDF5"
        )
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False,
        color="#9BB9AC"
    )

    fig.update_yaxes(
        gridcolor="rgba(167,243,208,0.08)",
        zeroline=False,
        color="#9BB9AC"
    )

    return fig


def load_data():
    if not DATA_FILE.exists():
        st.error(
            f"Data file not found: {DATA_FILE.name}. "
            "Please keep it in the same folder as app.py."
        )
        st.stop()

    try:
        data = pd.read_csv(DATA_FILE)
    except Exception as error:
        st.error(f"Unable to read CSV file: {error}")
        st.stop()

    required = [
        "date",
        "food_item",
        "prepared_qty",
        "sold_qty"
    ]

    missing = [col for col in required if col not in data.columns]

    if missing:
        st.error(f"Missing columns in CSV: {missing}")
        st.stop()

    data["date"] = pd.to_datetime(
        data["date"],
        errors="coerce"
    )

    data["food_item"] = data["food_item"].astype(str).str.strip()

    data["prepared_qty"] = pd.to_numeric(
        data["prepared_qty"],
        errors="coerce"
    )

    data["sold_qty"] = pd.to_numeric(
        data["sold_qty"],
        errors="coerce"
    )

    if data[required].isnull().any().any():
        st.error(
            "Your dataset contains invalid or missing values. "
            "Please check the CSV file."
        )
        st.stop()

    if (data["prepared_qty"] < 0).any():
        st.error("Negative prepared quantities are not allowed.")
        st.stop()

    if (data["sold_qty"] < 0).any():
        st.error("Negative sold quantities are not allowed.")
        st.stop()

    if (data["sold_qty"] > data["prepared_qty"]).any():
        st.error("Sold quantity cannot exceed prepared quantity.")
        st.stop()

    if (data["food_item"] == "").any():
        st.error("Food item names cannot be empty.")
        st.stop()

    data["leftover_qty"] = (
        data["prepared_qty"] - data["sold_qty"]
    )

    return data


def build_report(data):
    report_data = data.groupby(
        "food_item",
        as_index=False
    ).agg(
        Prepared=("prepared_qty", "sum"),
        Sold=("sold_qty", "sum"),
        Leftover=("leftover_qty", "sum")
    )

    report_data["Leftover Percentage"] = (
        report_data["Leftover"]
        .div(report_data["Prepared"].replace(0, pd.NA))
        .mul(100)
        .fillna(0)
        .round(2)
    )

    return report_data


# =========================================================
# 4. LOAD DATA AND CALCULATE METRICS
# =========================================================

df = load_data()

report = build_report(df)

total_prepared = df["prepared_qty"].sum()
total_sold = df["sold_qty"].sum()
total_leftover = df["leftover_qty"].sum()

leftover_percentage = (
    total_leftover / total_prepared * 100
    if total_prepared > 0 else 0
)

total_food_items = df["food_item"].nunique()
total_records = len(df)


# =========================================================
# 5. SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    st.markdown("""
    <div class="sidebar-logo">
        <div class="logo-symbol">🍃</div>
        <div class="logo-name">Canteen<span>Wise</span></div>
        <div class="logo-tagline">SMART FOOD • LESS WASTE</div>
    </div>
    """, unsafe_allow_html=True)

    st.caption("WORKSPACE")

    page = st.radio(
        "MAIN MENU",
        [
            "🏠 Dashboard",
            "📊 Food Analytics",
            "💡 Smart Recommendations",
            "🔮 Demand Forecast",
            "📈 Sales Insights",
            "♻️ Waste Management",
            "💰 Cost Analysis",
            "➕ Add Daily Data",
            "📥 Download Reports",
            "ℹ️ About"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown(
        f"""
        <div class="sidebar-footer">
            <b>🌱 Sustainability Mode</b><br><br>
            Records available: {total_records}<br>
            Food categories: {total_food_items}<br><br>
            Better planning. Less leftover.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption("CanteenWise v2.0 • Food Intelligence")


# =========================================================
# 6. DASHBOARD
# =========================================================

if page == "🏠 Dashboard":

    st.title("Good day, Canteen Manager 👋")

    st.caption(
        "Your intelligent overview of food preparation, sales "
        "and leftover performance."
    )

    st.divider()

    # KPI cards

    section_header(
        "Performance Overview",
        "A snapshot of your canteen operations."
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        glass_metric(
            "TOTAL PREPARED",
            f"{total_prepared:,.0f}",
            "🍲",
            "Total plates prepared"
        )

    with c2:
        glass_metric(
            "TOTAL SOLD",
            f"{total_sold:,.0f}",
            "🥗",
            "Total plates sold"
        )

    with c3:
        glass_metric(
            "TOTAL LEFTOVER",
            f"{total_leftover:,.0f}",
            "♻️",
            "Unsold plates"
        )

    with c4:
        glass_metric(
            "LEFTOVER RATE",
            f"{leftover_percentage:.2f}%",
            "📉",
            "Based on total preparation"
        )

    st.write("")

    # Main chart

    section_header(
        "Food Performance",
        "Compare preparation, sales and leftovers across food categories."
    )

    col_chart, col_info = st.columns([2.1, 1])

    with col_chart:

        chart = px.bar(
            report,
            x="food_item",
            y=["Prepared", "Sold", "Leftover"],
            barmode="group",
            color_discrete_sequence=PLOT_COLORS,
            labels={
                "food_item": "Food item",
                "value": "Quantity (plates)",
                "variable": "Category"
            },
            title="Preparation vs Sales vs Leftovers"
        )

        chart.update_traces(
            marker_line_width=0,
            opacity=0.92,
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Quantity: %{y}<extra>%{fullData.name}</extra>"
            )
        )

        style_chart(chart, 410)

        st.plotly_chart(
            chart,
            width="stretch",
            key="dashboard_performance"
        )

    with col_info:

        section_header(
            "Quick Insights",
            "Important numbers from your dataset."
        )

        best_selling = (
            report.loc[report["Sold"].idxmax(), "food_item"]
            if not report.empty else "N/A"
        )

        highest_leftover = (
            report.loc[
                report["Leftover"].idxmax(),
                "food_item"
            ]
            if not report.empty else "N/A"
        )

        st.markdown(
            f"""
            <div class="glass-card">
                <div class="metric-label">TOP SELLING ITEM</div>
                <div class="metric-value" style="font-size:21px">
                    {best_selling}
                </div>
                <div class="metric-note">
                    Highest total sales
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        st.markdown(
            f"""
            <div class="glass-card">
                <div class="metric-label">HIGHEST LEFTOVER</div>
                <div class="metric-value" style="font-size:21px">
                    {highest_leftover}
                </div>
                <div class="metric-note">
                    Review preparation levels
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    # Table

    section_header(
        "Food Summary",
        "Consolidated performance by food item."
    )

    st.dataframe(
        report,
        width="stretch",
        hide_index=True,
        column_config={
            "Leftover Percentage": st.column_config.ProgressColumn(
                "Leftover %",
                format="%.2f%%",
                min_value=0,
                max_value=100
            )
        }
    )


# =========================================================
# 7. FOOD ANALYTICS
# =========================================================

elif page == "📊 Food Analytics":

    st.title("Food Intelligence")

    st.caption(
        "Explore food-wise and day-wise preparation and sales patterns."
    )

    st.divider()

    section_header(
        "Explore Your Data",
        "Select a food item to inspect its performance."
    )

    selected_food = st.selectbox(
        "Choose Food Item",
        ["All Food Items"] + sorted(df["food_item"].unique().tolist())
    )

    if selected_food == "All Food Items":
        filtered_df = df.copy()
    else:
        filtered_df = df[
            df["food_item"] == selected_food
        ].copy()

    filtered_df = filtered_df.sort_values("date")

    a, b, c = st.columns(3)

    a.metric(
        "Prepared",
        f"{filtered_df['prepared_qty'].sum():,.0f} plates"
    )

    b.metric(
        "Sold",
        f"{filtered_df['sold_qty'].sum():,.0f} plates"
    )

    c.metric(
        "Leftover",
        f"{filtered_df['leftover_qty'].sum():,.0f} plates"
    )

    section_header(
        "Daily Quantity Trends",
        "Understand how preparation and sales change over time."
    )

    daily_chart = px.line(
        filtered_df,
        x="date",
        y=["prepared_qty", "sold_qty", "leftover_qty"],
        markers=True,
        color_discrete_sequence=PLOT_COLORS,
        labels={
            "date": "Date",
            "value": "Quantity",
            "variable": "Metric"
        }
    )

    daily_chart.update_traces(
        line=dict(width=3),
        marker=dict(size=8)
    )

    style_chart(daily_chart, 420)

    st.plotly_chart(
        daily_chart,
        width="stretch",
        key="analytics_daily_trend"
    )

    section_header(
        "Food Comparison",
        "Compare the total quantities across selected food items."
    )

    comparison = build_report(filtered_df)

    comparison_chart = px.bar(
        comparison,
        x="food_item",
        y=["Prepared", "Sold", "Leftover"],
        barmode="group",
        color_discrete_sequence=PLOT_COLORS
    )

    style_chart(comparison_chart, 380)

    st.plotly_chart(
        comparison_chart,
        width="stretch",
        key="analytics_food_comparison"
    )

    section_header("Detailed Records")

    st.dataframe(
        filtered_df,
        width="stretch",
        hide_index=True
    )


# =========================================================
# 8. SMART RECOMMENDATIONS
# =========================================================

elif page == "💡 Smart Recommendations":

    st.title("Smart Preparation Planner")

    st.caption(
        "Use historical sales to calculate practical preparation quantities."
    )

    st.divider()

    section_header(
        "Preparation Settings",
        "Adjust the safety buffer to calculate suggested quantities."
    )

    safety_buffer = st.slider(
        "Demand safety buffer",
        min_value=0,
        max_value=30,
        value=10,
        step=5,
        format="%d%%"
    )

    recommendations = []

    for food in df["food_item"].unique():

        food_records = df[
            df["food_item"] == food
        ]

        average_sales = food_records["sold_qty"].mean()

        average_prepared = food_records["prepared_qty"].mean()

        recommended_qty = ceil(
            average_sales * (1 + safety_buffer / 100)
        )

        difference = average_prepared - recommended_qty

        recommendations.append({
            "Food Item": food,
            "Average Daily Sales": round(average_sales, 2),
            "Average Prepared": round(average_prepared, 2),
            "Suggested Preparation": recommended_qty,
            "Difference": round(difference, 2)
        })

    recommendation_df = pd.DataFrame(recommendations)

    st.write("")

    section_header(
        "Recommended Quantities",
        "Suggestions calculated from average historical sales."
    )

    st.dataframe(
        recommendation_df,
        width="stretch",
        hide_index=True
    )

    # Recommendation chart

    rec_chart = px.bar(
        recommendation_df,
        x="Food Item",
        y=[
            "Average Daily Sales",
            "Suggested Preparation"
        ],
        barmode="group",
        color_discrete_sequence=[TEAL, EMERALD],
        title="Average Sales vs Suggested Preparation"
    )

    style_chart(rec_chart, 390)

    st.plotly_chart(
        rec_chart,
        width="stretch",
        key="recommendation_chart"
    )

    section_header(
        "Actionable Insights",
        "Suggestions to help improve preparation planning."
    )

    for _, row in recommendation_df.iterrows():

        food = row["Food Item"]

        difference = row["Difference"]

        if difference > 0:

            st.warning(
                f"**{food}:** Historical average preparation is "
                f"{difference:.0f} plates above the current suggestion. "
                "Consider reviewing the preparation quantity."
            )

        else:

            st.success(
                f"**{food}:** Current preparation is close to or below "
                "the suggested quantity."
            )

    st.info(
        "These recommendations use average historical sales and a "
        "user-selected safety buffer. They are planning estimates, "
        "not guaranteed demand forecasts."
    )




# =========================================================
# 9. DEMAND FORECAST
# =========================================================

elif page == "🔮 Demand Forecast":

    st.title("Demand Forecast")
    st.caption(
        "Estimate next-day sales using a simple 7-day historical average. "
        "This is a statistical planning estimate, not an AI prediction."
    )
    st.divider()

    section_header(
        "Forecast Settings",
        "Choose a food item and adjust the preparation safety buffer."
    )

    food_options = sorted(df["food_item"].unique().tolist())
    selected_forecast_food = st.selectbox(
        "Choose Food Item",
        food_options,
        key="forecast_food"
    )

    forecast_buffer = st.slider(
        "Preparation safety buffer",
        min_value=0,
        max_value=30,
        value=10,
        step=5,
        format="%d%%",
        key="forecast_buffer"
    )

    food_history = (
        df[df["food_item"] == selected_forecast_food]
        .groupby("date")["sold_qty"]
        .sum()
        .sort_index()
    )

    if len(food_history) < 2:
        st.warning(
            "Add at least two different dates of sales records for this food "
            "item before viewing a historical forecast."
        )
    else:
        full_dates = pd.date_range(
            start=food_history.index.min(),
            end=food_history.index.max(),
            freq="D"
        )
        daily_sales = food_history.reindex(full_dates, fill_value=0)
        recent_sales = daily_sales.tail(7)
        average_demand = float(recent_sales.mean())
        suggested_preparation = ceil(
            average_demand * (1 + forecast_buffer / 100)
        )
        next_day = daily_sales.index.max() + pd.Timedelta(days=1)

        f1, f2, f3 = st.columns(3)
        with f1:
            glass_metric(
                "7-DAY AVERAGE SALES",
                f"{average_demand:.1f}",
                "📊",
                "Plates per day"
            )
        with f2:
            glass_metric(
                "NEXT-DAY ESTIMATE",
                f"{average_demand:.1f}",
                "🔮",
                next_day.strftime("%d %b %Y")
            )
        with f3:
            glass_metric(
                "SUGGESTED PREPARATION",
                f"{suggested_preparation}",
                "🍲",
                f"Includes {forecast_buffer}% buffer"
            )

        forecast_plot = pd.DataFrame({
            "Date": daily_sales.index,
            "Actual Sales": daily_sales.values
        })
        forecast_plot = forecast_plot.tail(14)

        fig = px.line(
            forecast_plot,
            x="Date",
            y="Actual Sales",
            markers=True,
            title=f"Recent Daily Sales — {selected_forecast_food}",
            color_discrete_sequence=[TEAL]
        )
        fig.add_scatter(
            x=[next_day],
            y=[average_demand],
            mode="markers",
            name="Next-day estimate",
            marker=dict(size=13, color=ORANGE, symbol="diamond")
        )
        style_chart(fig, 400)
        st.plotly_chart(
            fig,
            width="stretch",
            key="demand_forecast_chart"
        )

        st.info(
            "Method: average of the most recent seven calendar days "
            "(missing dates are treated as zero sales). This method does not "
            "account for holidays, weekdays, events, weather or seasonality."
        )


# =========================================================
# 10. SALES INSIGHTS
# =========================================================

elif page == "📈 Sales Insights":

    st.title("Sales Insights")
    st.caption(
        "Quickly identify strong-selling and slow-moving food items "
        "from the recorded data."
    )
    st.divider()

    insight_report = build_report(df).copy()
    insight_report["Sell-through Rate"] = (
        insight_report["Sold"]
        .div(insight_report["Prepared"].replace(0, pd.NA))
        .mul(100)
        .fillna(0)
        .round(2)
    )

    best_item = insight_report.loc[
        insight_report["Sold"].idxmax(), "food_item"
    ]
    slow_item = insight_report.loc[
        insight_report["Sold"].idxmin(), "food_item"
    ]
    best_rate_item = insight_report.loc[
        insight_report["Sell-through Rate"].idxmax(), "food_item"
    ]

    i1, i2, i3 = st.columns(3)

    with i1:
        glass_metric(
            "TOP SELLING ITEM",
            best_item,
            "🏆",
            "Highest total plates sold"
        )

    with i2:
        glass_metric(
            "LOWEST SELLING ITEM",
            slow_item,
            "🔎",
            "Lowest total plates sold"
        )

    with i3:
        glass_metric(
            "BEST SELL-THROUGH",
            best_rate_item,
            "📈",
            "Highest sold / prepared rate"
        )