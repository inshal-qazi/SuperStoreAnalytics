
import sys
from pathlib import Path

# Add project root to Python's module search path
PROJECT_DIR = Path(__file__).resolve().parent.parent

if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

import streamlit as st
import pandas as pd
import plotly.express as px

from backend.gemni import chatbot_response

# Dashboard Colour Palette
COLORS = {
    "Furniture": "#3B82F6",
    "Office Supplies": "#14B8A6",
    "Technology": "#8B5CF6",
    "Sales": "#38BDF8",
    "Profit": "#10B981",
    "Negative": "#F43F5E",
    "Discount": "#F59E0B",
    "Background": "#0E1117",
    "Panel": "#1E293B",
    "Text": "#F8FAFC",
    "Secondary Text": "#94A3B8"
}


#python -m streamlit run .\app\StoreApp.py
# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Superstore | Executive Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 2. CUSTOM CSS
# =========================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #0B1120;
    color: #F1F5F9;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Main headings */
h1, h2, h3 {
    color: #F8FAFC !important;
    font-weight: 700;
}

/* Paragraphs */
p {
    color: #AAB6C5;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111827;
}

/* KPI cards */
div[data-testid="stMetric"] {
    background-color: #172235;
    border: 1px solid #26364D;
    padding: 20px 16px;
    border-radius: 12px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.15);
}

/* KPI labels */
div[data-testid="stMetricLabel"] {
    color: #AAB6C5;
    font-size: 14px;
}

/* KPI values */
div[data-testid="stMetricValue"] {
    color: #F8FAFC;
    font-weight: 700;
}

/* Section headings */
.section-title {
    font-size: 21px;
    font-weight: 700;
    color: #F8FAFC;
    padding-top: 12px;
    padding-bottom: 12px;
}

/* Small description */
.small-text {
    color: #94A3B8;
    font-size: 13px;
}

/* Horizontal separator */
hr {
    border-color: #26364D;
}

/* Dataframe styling */
div[data-testid="stDataFrame"] {
    border: 1px solid #26364D;
    border-radius: 10px;
}
/* Floating green chatbot button */
.st-key-chat_toggle {
    position: fixed !important;
    bottom: 25px !important;
    right: 25px !important;
    z-index: 100000 !important;
}

.st-key-chat_toggle button {
    width: 65px !important;
    height: 65px !important;
    border-radius: 50% !important;
    background: #16C784 !important;
    color: white !important;
    font-size: 28px !important;
    border: 3px solid white !important;
    box-shadow: 0 4px 15px rgba(0,0,0,0.3) !important;
}

/* Floating chatbot window */
.st-key-chat_panel {
    position: fixed !important;
    right: 25px !important;
    bottom: 105px !important;
    width: 380px !important;
    height: 520px !important;
    max-width: calc(100vw - 35px) !important;
    z-index: 99999 !important;
    background: #101820 !important;
    border: 1px solid #263B35 !important;
    border-radius: 18px !important;
    padding: 15px !important;
    box-shadow: 0 8px 30px rgba(0,0,0,0.4) !important;
}

/* Chat conversation area */
.st-key-chat_messages {
    max-height: 320px !important;
    overflow-y: auto !important;
}

/* Chat input */
.st-key-chat_panel input {
    background: #182521 !important;
    color: white !important;
    border: 1px solid #315447 !important;
    border-radius: 25px !important;
}

/* Send button */
.st-key-chat_panel button[kind="primary"] {
    background: #16C784 !important;
    color: white !important;
    border-radius: 25px !important;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. LOAD DATASET
# =========================================================

# Project root: D:\SuperStoreAnalytics
PROJECT_DIR = Path(__file__).resolve().parent.parent

# CSV location
DATA_PATH = PROJECT_DIR / "data" / "Final_file.csv"

if not DATA_PATH.exists():
    st.error(
        f"Final_file.csv was not found at: {DATA_PATH}"
    )
    st.stop()

df = pd.read_csv(DATA_PATH)

# Same date conversion as your notebook
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="mixed"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="mixed"
)


# =========================================================
# 4. SIDEBAR FILTERS
# =========================================================

st.sidebar.title("📊 Dashboard Controls")

st.sidebar.markdown("### Filters")

years = sorted(
    df["Order Date"].dropna().dt.year.unique().tolist()
)

selected_year = st.sidebar.selectbox(
    "Select Year",
    ["All"] + years
)

regions = sorted(
    df["Region"].dropna().unique().tolist()
)

selected_region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + regions
)

# Default All + All means the complete dataset
filtered_df = df.copy()

if selected_year != "All":
    filtered_df = filtered_df[
        filtered_df["Order Date"].dt.year == selected_year
    ]

if selected_region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == selected_region
    ]

st.sidebar.divider()

st.sidebar.caption(
    "Select All for both filters to compare "
    "the dashboard against your complete notebook analysis."
)
# PDF Report Download
PROJECT_DIR = Path(__file__).resolve().parent.parent
REPORT_PATH = PROJECT_DIR / "reports" / "2014_Key_Findings.pdf"

with st.sidebar:
    st.subheader("Reports")

    if REPORT_PATH.exists():
        with open(REPORT_PATH, "rb") as pdf_file:
            st.download_button(
                label="📄 Download 2014 Key Findings",
                data=pdf_file,
                file_name="2014_Key_Findings.pdf",
                mime="application/pdf",
                use_container_width=True
            )
    else:
        st.warning("2014 report not found.")

# =========================================================
# 5. DASHBOARD HEADER
# =========================================================

st.title("📊 Superstore Executive Dashboard")

st.markdown(
    "Business Performance & Profitability Analysis"
)

st.markdown(
    '<p class="small-text">'
    'Explore revenue, profit, products, categories and '
    'monthly performance | Historical data: 2014–2017'
    '</p>',
    unsafe_allow_html=True
)

st.divider()


# =========================================================
# 6. EXECUTIVE KPI CALCULATIONS
# =========================================================

revenue = filtered_df["Sales"].sum().round(2)

profit = filtered_df["Profit"].sum().round(2)

orders = filtered_df["Order ID"].nunique()

a_o_v = (
    round(revenue / orders, 2)
    if orders != 0 else 0
)

profit_margin = (
    round((profit / revenue) * 100, 2)
    if revenue != 0 else 0
)


# =========================================================
# 7. KPI CARDS
# =========================================================

st.markdown(
    '<p class="section-title">Executive Performance KPIs</p>',
    unsafe_allow_html=True
)

k1, k2, k3, k4, k5 = st.columns(5)

k1.metric(
    "Total Revenue",
    f"${revenue / 1_000_000:.2f}M"
)

k2.metric(
    "Total Profit",
    f"${profit / 1_000:.2f}K"
)

k3.metric(
    "Total Orders",
    f"{orders:,}"
)

k4.metric(
    "Average Order Value",
    f"${a_o_v:,.2f}"
)

k5.metric(
    "Profit Margin",
    f"{profit_margin:.2f}%"
)


# =========================================================
# 8. MONTHLY SALES AND PROFIT CALCULATIONS
# =========================================================

extract_month = filtered_df["Order Date"].dt.to_period("M")

group_month = (
    filtered_df.groupby(extract_month)["Sales"]
    .sum()
    .round(2)
)

group_profit = (
    filtered_df.groupby(extract_month)["Profit"]
    .sum()
    .round(2)
)


# Monthly highest and lowest Sales
if not group_month.empty:

    highest_sales_month_idx = group_month.idxmax()
    highest_sales = group_month.max().round(2)

    lowest_sales_month_idx = group_month.idxmin()
    lowest_sales = group_month.min().round(2)


# Monthly highest and lowest Profit
if not group_profit.empty:

    highest_profit_month_idx = group_profit.idxmax()
    highest_profit = group_profit.max().round(2)

    lowest_profit_month_idx = group_profit.idxmin()
    lowest_profit = group_profit.min().round(2)


# =========================================================
# 9. MONTHLY SALES AND PROFIT CHARTS
# =========================================================

st.divider()

st.markdown(
    '<p class="section-title">Monthly Business Trends</p>',
    unsafe_allow_html=True
)

if not group_month.empty:

    monthly_data = pd.DataFrame({
        "Month": group_month.index.astype(str),
        "Sales": group_month.values,
        "Profit": group_profit.reindex(
            group_month.index
        ).values
    })

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### Monthly Sales Trend")

        fig_sales = px.line(
            monthly_data,
            x="Month",
            y="Sales",
            markers=True,
            template="plotly_dark"
        )

        fig_sales.update_traces(
            line=dict(color="#38BDF8", width=3),
            marker=dict(size=6),
            hovertemplate=(
                "Month: %{x}<br>"
                "Sales: $%{y:,.2f}"
                "<extra></extra>"
            )
        )

        fig_sales.update_layout(
            height=390,
            paper_bgcolor="#0B1120",
            plot_bgcolor="#111827",
            xaxis_title="Month",
            yaxis_title="Sales ($)",
            xaxis=dict(tickangle=-45),
            margin=dict(l=20, r=20, t=30, b=50)
        )

        st.plotly_chart(
            fig_sales,
            use_container_width=True
        )

    with col2:

        st.markdown("#### Monthly Profit Trend")

        fig_profit = px.line(
            monthly_data,
            x="Month",
            y="Profit",
            markers=True,
            template="plotly_dark"
        )

        fig_profit.update_traces(
            line=dict(color="#F59E0B", width=3),
            marker=dict(size=6),
            hovertemplate=(
                "Month: %{x}<br>"
                "Profit: $%{y:,.2f}"
                "<extra></extra>"
            )
        )

        fig_profit.update_layout(
            height=390,
            paper_bgcolor="#0B1120",
            plot_bgcolor="#111827",
            xaxis_title="Month",
            yaxis_title="Profit ($)",
            xaxis=dict(tickangle=-45),
            margin=dict(l=20, r=20, t=30, b=50)
        )

        st.plotly_chart(
            fig_profit,
            use_container_width=True
        )


# =========================================================
# 10. MONTHLY PERFORMANCE HIGHLIGHTS
# =========================================================

st.markdown("#### Monthly Performance Highlights")

if not group_month.empty:

    m1, m2, m3, m4 = st.columns(4)

    m1.metric(
        "Highest Sales Month",
        str(highest_sales_month_idx),
        f"${highest_sales:,.2f}"
    )

    m2.metric(
        "Lowest Sales Month",
        str(lowest_sales_month_idx),
        f"${lowest_sales:,.2f}"
    )

    m3.metric(
        "Highest Profit Month",
        str(highest_profit_month_idx),
        f"${highest_profit:,.2f}"
    )

    m4.metric(
        "Lowest Profit Month",
        str(lowest_profit_month_idx),
        f"${lowest_profit:,.2f}"
    )


# =========================================================
# 11. MONTHS WITH ZERO OR NEGATIVE PROFIT
# =========================================================

st.divider()

st.markdown(
    '<p class="section-title">'
    'Months with Zero or Negative Profit'
    '</p>',
    unsafe_allow_html=True
)

neg_profit = group_profit <= 0

non_positive_months = group_profit[neg_profit]

if not non_positive_months.empty:

    non_positive_data = (
        non_positive_months
        .rename("Profit")
        .reset_index()
    )

    non_positive_data.columns = ["Month", "Profit"]

    non_positive_data["Month"] = (
        non_positive_data["Month"].astype(str)
    )

    st.dataframe(
        non_positive_data.style.format({
            "Profit": "${:,.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )

else:
    st.success("No months with zero or negative profit.")


# =========================================================
# 12. CATEGORY ANALYSIS
# =========================================================

st.divider()

st.markdown(
    '<p class="section-title">Category Performance</p>',
    unsafe_allow_html=True
)

category_sales = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .round(2)
)

category_profit = (
    filtered_df.groupby("Category")["Profit"]
    .sum()
    .round(2)
)

category_margin = (
    (category_profit / category_sales) * 100
).round(2)

# Category extremes
highest_sales_category = category_sales.idxmax()
highest_sales_value = category_sales.max()

highest_profit_category = category_profit.idxmax()
highest_profit_value = category_profit.max()

lowest_profit_category = category_profit.idxmin()
lowest_profit_value = category_profit.min()

highest_margin_category = category_margin.idxmax()
highest_margin_value = category_margin.max()


# Category chart data
category_data = pd.DataFrame({
    "Category": category_sales.index,
    "Sales": category_sales.values,
    "Profit": category_profit.reindex(
        category_sales.index
    ).values,
    "Profit Margin": category_margin.reindex(
        category_sales.index
    ).values
})

c1, c2 = st.columns(2)

with c1:
    st.markdown("#### Sales by Category")

    fig_cat_sales = px.bar(
        category_data,
        x="Category",
        y="Sales",
        color="Category",
        color_discrete_map={
            "Furniture": COLORS["Furniture"],
            "Office Supplies": COLORS["Office Supplies"],
            "Technology": COLORS["Technology"]
        },
        template="plotly_dark",
        text_auto=".2s"
    )

    fig_cat_sales.update_layout(
        height=350,
        paper_bgcolor=COLORS["Background"],
        plot_bgcolor=COLORS["Panel"],
        font=dict(color=COLORS["Text"]),
        showlegend=False,
        margin=dict(l=60, r=30, t=50, b=60)
    )

    fig_cat_sales.update_xaxes(
        tickfont=dict(color=COLORS["Text"])
    )

    fig_cat_sales.update_yaxes(
        tickfont=dict(color=COLORS["Text"]),
        gridcolor="#334155"
    )

    st.plotly_chart(fig_cat_sales, use_container_width=True)

with c2:
    st.markdown("#### Profit by Category")

    fig_cat_profit = px.bar(
        category_data,
        x="Category",
        y="Profit",
        color="Category",
        template="plotly_dark",
        text_auto=".2s"
    )

    fig_cat_profit.update_layout(
        height=350,
        paper_bgcolor="#0B1120",
        plot_bgcolor="#111827",
        showlegend=False
    )

    st.plotly_chart(
        fig_cat_profit,
        use_container_width=True
    )


# Category summary table
st.markdown("#### Category Profitability Summary")

st.dataframe(
    category_data.style.format({
        "Sales": "${:,.2f}",
        "Profit": "${:,.2f}",
        "Profit Margin": "{:.2f}%"
    }),
    use_container_width=True,
    hide_index=True
)


# =========================================================
# 13. SUB-CATEGORY ANALYSIS
# =========================================================

st.divider()

st.markdown(
    '<p class="section-title">Sub-Category Highlights</p>',
    unsafe_allow_html=True
)

sub_category_sales = (
    filtered_df.groupby(
        ["Category", "Sub-Category"]
    )["Sales"]
    .sum()
    .round(2)
)

sub_category_profit = (
    filtered_df.groupby(
        ["Category", "Sub-Category"]
    )["Profit"]
    .sum()
    .round(2)
)

if not sub_category_sales.empty:

    sub_high_sales_name = sub_category_sales.idxmax()
    sub_high_sales_value = sub_category_sales.max()

    sub_low_profit_name = sub_category_profit.idxmin()
    sub_low_profit_value = sub_category_profit.min()

    s1, s2 = st.columns(2)

    s1.metric(
        "Highest Sales Sub-Category",
        sub_high_sales_name[1],
        f"${sub_high_sales_value:,.2f}"
    )

    s2.metric(
          "Lowest Profit Sub-Category",
    sub_low_profit_name[1],
    f"-${abs(sub_low_profit_value):,.2f}",
    delta_color="normal"
    )   

    st.caption(
        f"Categories: {sub_high_sales_name[0]} "
        f"(highest sales), {sub_low_profit_name[0]} "
        f"(lowest profit)."
    )


# =========================================================
# 14. PRODUCT ANALYSIS
# =========================================================

st.divider()

st.markdown(
    '<p class="section-title">Product Performance Analysis</p>',
    unsafe_allow_html=True
)

product_sales = (
    filtered_df.groupby(
        ["Product Name", "Category"]
    )["Sales"]
    .sum()
    .round(2)
)

product_profit = (
    filtered_df.groupby(
        ["Product Name", "Category"]
    )["Profit"]
    .sum()
    .round(2)
)

# Combine product Sales and Profit
product_data = pd.concat(
    [product_sales, product_profit],
    axis=1
)

product_data.columns = ["Sales", "Profit"]

# Product rankings
top_5sales = product_sales.nlargest(5)

bottom_5sales = product_sales.nsmallest(5)

top_5profit = product_profit.nlargest(5)

bottom_5profit = product_profit.nsmallest(5)


# Shorten names for charts only
def shorten_name(name, limit=32):
    if len(name) > limit:
        return name[:limit - 3] + "..."
    return name


def make_product_chart(series, metric, chart_title, color):

    chart_data = series.rename(metric).reset_index()

    chart_data["Full Product Name"] = (
        chart_data["Product Name"]
    )

    chart_data["Short Name"] = (
        chart_data["Product Name"]
        .apply(shorten_name)
    )

    chart_data["Display Name"] = (
        chart_data["Short Name"]
        + " | "
        + chart_data["Category"]
    )

    chart_data = chart_data.sort_values(metric)

    fig = px.bar(
        chart_data,
        x=metric,
        y="Display Name",
        orientation="h",
        template="plotly_dark",
        color_discrete_sequence=[color],
        hover_data={
            "Full Product Name": True,
            "Category": True,
            metric: ":$,.2f",
            "Display Name": False,
            "Short Name": False
        }
    )

    fig.update_layout(
        title=chart_title,
        height=360,
        paper_bgcolor="#0B1120",
        plot_bgcolor="#111827",
        yaxis_title="Product",
        xaxis_title=metric + " ($)",
        showlegend=False,
        margin=dict(l=10, r=20, t=55, b=30)
    )

    fig.update_traces(
        marker_line_width=0,
        hovertemplate=(
            "Product: %{customdata[0]}<br>"
            "Category: %{customdata[1]}<br>"
            + metric + ": $%{x:,.2f}"
            "<extra></extra>"
        )
    )

    return fig


# Four product charts
p1, p2 = st.columns(2)

with p1:

    st.markdown("#### Top 5 Products by Sales")

    fig_top_sales = make_product_chart(
        top_5sales,
        "Sales",
        "Top 5 Products by Sales",
        "#38BDF8"
    )

    st.plotly_chart(
        fig_top_sales,
        use_container_width=True
    )

with p2:

    st.markdown("#### Bottom 5 Products by Sales")

    fig_bottom_sales = make_product_chart(
        bottom_5sales,
        "Sales",
        "Bottom 5 Products by Sales",
        "#F59E0B"
    )

    st.plotly_chart(
        fig_bottom_sales,
        use_container_width=True
    )


p3, p4 = st.columns(2)

with p3:

    st.markdown("#### Top 5 Products by Profit")

    fig_top_profit = make_product_chart(
        top_5profit,
        "Profit",
        "Top 5 Products by Profit",
        "#34D399"
    )

    st.plotly_chart(
        fig_top_profit,
        use_container_width=True
    )

with p4:

    st.markdown("#### Bottom 5 Products by Profit")

    fig_bottom_profit = make_product_chart(
        bottom_5profit,
        "Profit",
        "Bottom 5 Products by Profit",
        "#FB7185"
    )

    st.plotly_chart(
        fig_bottom_profit,
        use_container_width=True
    )


# =========================================================
# 15. PRODUCTS WITH NEGATIVE PROFIT
# =========================================================

st.divider()

st.markdown(
    '<p class="section-title">'
    'Products Generating Negative Profit'
    '</p>',
    unsafe_allow_html=True
)

# Preserving your notebook's exact selection logic
negative_profit = (
    product_sales[product_profit < 0]
    .sort_values(ascending=False)
)

if not negative_profit.empty:

    negative_product_data = (
        product_data.loc[negative_profit.index]
        .reset_index()
    )

    negative_product_data = negative_product_data.sort_values(
        "Sales",
        ascending=False
    )

    st.markdown(
        "Products with negative total profit, "
        "ranked by their total Sales."
    )

    st.dataframe(
        negative_product_data.style.format({
            "Sales": "${:,.2f}",
            "Profit": "${:,.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )

else:
    st.success("No products with negative total profit.")


# =========================================================
# 16. FOOTER
# =========================================================
# =========================================================
# FLOATING SUPERSTORE AI CHATBOT
# =========================================================

if "chat_open" not in st.session_state:
    st.session_state.chat_open = False

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# Floating green button
if st.button("💬", key="chat_toggle"):
    st.session_state.chat_open = not st.session_state.chat_open


# Chat window
if st.session_state.chat_open:

    with st.container(key="chat_panel"):

        # Header
        col1, col2 = st.columns([5, 1])

        with col1:
            st.markdown("### 🤖 Superstore AI")

        with col2:
            if st.button("✕", key="close_chat"):
                st.session_state.chat_open = False
                st.rerun()

        st.caption("Your intelligent business assistant")

        st.divider()

        # Conversation history
        with st.container(key="chat_messages"):

            if not st.session_state.chat_history:
                st.markdown(
                    "👋 Hello! Ask me anything about your "
                    "Superstore sales and profitability."
                )

            for message in st.session_state.chat_history:

                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

        # Message input
        with st.form("chat_form", clear_on_submit=True):

            col1, col2 = st.columns([5, 1])

            with col1:
                user_question = st.text_input(
                    "Message",
                    placeholder="Ask anything...",
                    label_visibility="collapsed"
                )

            with col2:
                send_button = st.form_submit_button(
                    "➤",
                    type="primary"
                )

        # Process user message
        if send_button and user_question.strip():

            st.session_state.chat_history.append({
                "role": "user",
                "content": user_question
            })

            with st.spinner("Thinking..."):

                answer = chatbot_response(user_question)

            st.session_state.chat_history.append({
                "role": "assistant",
                "content": answer
            })

            st.rerun()