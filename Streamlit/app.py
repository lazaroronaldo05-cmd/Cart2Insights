import streamlit as st
import pandas as pd
import mysql.connector
import plotly.express as px


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Cart2Insights | E-Commerce Analytics",
    page_icon="🛒",
    layout="wide"
)
if st.session_state.get("db_connected", False):
    st.markdown(
        """
        <style>
        section[data-testid="stSidebar"] {
            display: none;
        }
        </style>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* PASSWORD INPUT SIZE */

section[data-testid="stSidebar"] div[data-baseweb="input"] {
    min-height: 52px;
    border-radius: 11px;
}

section[data-testid="stSidebar"] input {
    font-size: 15px !important;
}

/* INSTRUCTION BELOW INPUT */

section[data-testid="stSidebar"] div[data-testid="stCaptionContainer"] {
    color: #94A3B8;
    font-size: 12px;
    margin-top: 4px;
    margin-bottom: 10px;
}

/* MAIN BACKGROUND */

.stApp {
    background: #0B1220;
    color: #E2E8F0;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}


/* HERO BANNER */

.hero-banner {
    background: linear-gradient(
        120deg,
        #111827 0%,
        #1E293B 55%,
        #115E59 100%
    );
    padding: 42px 20px;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 32px;
    border: 1px solid #334155;
    box-shadow: 0 8px 28px rgba(0,0,0,0.25);
}

.hero-banner h1 {
    color: #F8FAFC;
    font-size: 46px;
    font-weight: 800;
    margin: 0;
    letter-spacing: 1px;
}

.hero-banner p {
    color: #CBD5E1;
    font-size: 17px;
    margin-top: 10px;
    margin-bottom: 0;
}


/* HEADINGS */

h1, h2, h3 {
    color: #F1F5F9 !important;
}

h2 {
    color: #5EEAD4 !important;
    font-weight: 700 !important;
    border-bottom: 2px solid #26364D;
    padding-bottom: 12px;
    margin-top: 18px !important;
}

h3 {
    color: #5EEAD4 !important;
    font-weight: 600 !important;
}


/* KPI CARDS */

div[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        #17263B,
        #1B3047
    );
    padding: 24px 20px;
    border-radius: 16px;
    border: 1px solid #334B63;
    box-shadow: 0 6px 18px rgba(0,0,0,0.18);
    min-height: 125px;
    transition: all 0.25s ease;
}

div[data-testid="stMetric"]:hover {
    border-color: #2DD4BF;
    transform: translateY(-3px);
    box-shadow: 0 9px 22px rgba(45,212,191,0.10);
}

div[data-testid="stMetricLabel"] {
    color: #A5B4C7 !important;
    font-size: 14px !important;
    font-weight: 500 !important;
}

div[data-testid="stMetricValue"] {
    color: #5EEAD4 !important;
    font-size: 27px !important;
    font-weight: 750 !important;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #111D30 0%,
        #0B1728 100%
    );
    border-right: 1px solid #263B50;
}

/* Sidebar content spacing */

section[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}

/* Sidebar headings */

section[data-testid="stSidebar"] h2 {
    color: #F1F5F9 !important;
    font-size: 23px !important;
    font-weight: 750 !important;
    border-bottom: none;
}

section[data-testid="stSidebar"] h3 {
    color: #5EEAD4 !important;
    font-size: 17px !important;
    border-bottom: none;
}

/* Sidebar labels */

section[data-testid="stSidebar"] label {
    color: #CBD5E1 !important;
    font-weight: 500;
}

/* Sidebar password input */

section[data-testid="stSidebar"] div[data-baseweb="input"] {
    background: #17263B;
    border: 1px solid #334B63;
    border-radius: 10px;
}

section[data-testid="stSidebar"] input {
    color: #F8FAFC !important;
}

/* Sidebar connection button */

section[data-testid="stSidebar"] .stFormSubmitButton button {
    background: linear-gradient(
        90deg,
        #0F766E,
        #0D9488
    );
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    min-height: 44px;
    transition: 0.2s ease;
}

section[data-testid="stSidebar"] .stFormSubmitButton button:hover {
    background: #14B8A6;
    color: white;
    border: none;
}


/* CHART CONTAINERS */

div[data-testid="stPlotlyChart"] {
    background: #111D30;
    border: 1px solid #26364D;
    border-radius: 14px;
    padding: 10px;
    margin-bottom: 18px;
}


/* DATA TABLES */

div[data-testid="stDataFrame"] {
    border: 1px solid #334155;
    border-radius: 12px;
    overflow: hidden;
}


/* BUTTONS */

.stButton > button {
    background: linear-gradient(
        90deg,
        #0F766E,
        #0D9488
    );
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #14B8A6;
    color: white;
    border: none;
}


/* DIVIDERS */

hr {
    border-color: #26364D !important;
}


/* ALERTS */

div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* BUTTON STYLING */

.stButton > button {
    background: #0F766E;
    color: #FFFFFF !important;
    border: 1px solid #2DD4BF;
    border-radius: 10px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background: #115E59;
    border-color: #5EEAD4;
    color: #FFFFFF !important;
}

/* SIDEBAR STYLING */

section[data-testid="stSidebar"] {
    background: #111D30;
    border-right: 1px solid #26364D;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #5EEAD4 !important;
}

section[data-testid="stSidebar"] label {
    color: #E2E8F0 !important;
}

/* INPUTS AND DROPDOWNS */

div[data-baseweb="input"] input,
div[data-baseweb="select"] {
    background-color: #17263B !important;
    color: #F1F5F9 !important;
}

div[data-baseweb="input"],
div[data-baseweb="select"] > div {
    border: 1px solid #334B63 !important;
    border-radius: 9px !important;
}

div[data-baseweb="input"]:focus-within,
div[data-baseweb="select"]:focus-within > div {
    border-color: #2DD4BF !important;
}

/* TABS AND EXPANDERS */

button[data-baseweb="tab"] {
    color: #A5B4C7 !important;
    font-weight: 600;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #5EEAD4 !important;
    border-bottom-color: #2DD4BF !important;
}

div[data-testid="stExpander"] {
    background: #111D30;
    border: 1px solid #334B63;
    border-radius: 12px;
}

/* DASHBOARD SPACING */

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

div[data-testid="stVerticalBlock"] {
    gap: 1.2rem;
}

hr {
    border-color: #334B63 !important;
    margin-top: 1.5rem;
    margin-bottom: 1.5rem;
}

/* SCROLL-TRIGGERED CHART ANIMATIONS */

@keyframes chartSlideIn {
    from {
        opacity: 0;
        transform: translateY(65px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

div[data-testid="stPlotlyChart"] {
    animation: chartSlideIn linear both;
    animation-timeline: view();
    animation-range: entry 0% entry 100%;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# COMMON CHART STYLING
# =====================================================

def style_chart(fig, height=420):

    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor="#111D30",
        plot_bgcolor="#111D30",
        font=dict(
            family="Arial",
            color="#CBD5E1",
            size=12
        ),
        title=dict(
            x=0.02,
            font=dict(
                size=18,
                color="#F1F5F9"
            )
        ),
        margin=dict(
            l=25,
            r=25,
            t=65,
            b=35
        ),
        legend=dict(
            bgcolor="rgba(0,0,0,0)"
        )
    )

    fig.update_xaxes(
        gridcolor="#26364D",
        zerolinecolor="#334155"
    )

    fig.update_yaxes(
        gridcolor="#26364D",
        zerolinecolor="#334155"
    )

    return fig


# =====================================================
# DATABASE CONNECTION
# =====================================================

def connect_to_mysql():

    password = st.session_state["mysql_password"]

    try:
        test_connection = mysql.connector.connect(
            host="localhost",
            port=3306,
            user="root",
            password=password,
            database="cart2insights"
        )

        test_connection.close()

        st.session_state["db_connected"] = True
        st.session_state["db_password"] = password
        st.session_state["db_error"] = None

    except mysql.connector.Error as error:

        st.session_state["db_connected"] = False
        st.session_state["db_error"] = str(error)


st.sidebar.markdown("## ⚙️ Dashboard Settings")
st.sidebar.divider()
st.sidebar.markdown("### Database Connection")

if not st.session_state.get("db_connected", False):

    st.sidebar.header("🔐 Database Connection")

    st.sidebar.text_input(
        "Enter MySQL Password",
        type="password",
        key="mysql_password",
        on_change=connect_to_mysql
    )

else:
    st.sidebar.success("🟢 Database Connected")

if st.session_state.get("db_connected", False):
    st.sidebar.success("MySQL: Connected")

elif st.session_state.get("db_error"):
    st.sidebar.error(
        f"Connection failed: {st.session_state['db_error']}"
    )


# =====================================================
# MAIN DASHBOARD
# =====================================================

if st.session_state.get("db_connected", False):

    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=st.session_state["db_password"],
        database="cart2insights"
    )

    # =================================================
    # LOAD DASHBOARD DATA
    # =================================================

    dashboard_query = """
    SELECT
        o.order_id,
        o.order_purchase_timestamp,
        o.order_delivered_customer_date,
        o.order_estimated_delivery_date,

        c.customer_unique_id,

        oi.product_id,
        oi.seller_id,
        oi.price,
        oi.freight_value,

        COALESCE(
            t.product_category_name_english,
            p.product_category_name,
            'Unknown'
        ) AS category,

        r.review_score,

        CASE
            WHEN ct.order_count = 1
                THEN 'One-time Customer'
            ELSE 'Repeat Customer'
        END AS customer_type,

        CASE
            WHEN o.order_delivered_customer_date IS NULL
              OR o.order_estimated_delivery_date IS NULL
                THEN 'Unknown'

            WHEN DATE(o.order_delivered_customer_date)
                 < DATE(o.order_estimated_delivery_date)
                THEN 'Early'

            WHEN DATE(o.order_delivered_customer_date)
                 = DATE(o.order_estimated_delivery_date)
                THEN 'On Time'

            ELSE 'Late'
        END AS delivery_status

    FROM orders o

    INNER JOIN customers c
        ON o.customer_id = c.customer_id

    INNER JOIN order_items oi
        ON o.order_id = oi.order_id

    INNER JOIN products p
        ON oi.product_id = p.product_id

    LEFT JOIN category_translation t
        ON p.product_category_name = t.product_category_name

    LEFT JOIN (
        SELECT
            order_id,
            AVG(review_score) AS review_score
        FROM order_reviews
        GROUP BY order_id
    ) r
        ON o.order_id = r.order_id

    INNER JOIN (
        SELECT
            c2.customer_unique_id,
            COUNT(DISTINCT o2.order_id) AS order_count

        FROM orders o2

        INNER JOIN customers c2
            ON o2.customer_id = c2.customer_id

        INNER JOIN order_items oi2
            ON o2.order_id = oi2.order_id

        GROUP BY c2.customer_unique_id
    ) ct
        ON c.customer_unique_id = ct.customer_unique_id
    """

    dashboard_df = pd.read_sql(
        dashboard_query,
        connection
    )

    dashboard_df["order_purchase_timestamp"] = pd.to_datetime(
        dashboard_df["order_purchase_timestamp"]
    )

    dashboard_df["month"] = (
        dashboard_df["order_purchase_timestamp"].dt.strftime("%Y-%m")
    )

    dashboard_df["year"] = (
        dashboard_df["order_purchase_timestamp"].dt.year.astype(str)
    )

    dashboard_df["item_revenue"] = (
        dashboard_df["price"] + dashboard_df["freight_value"]
    )

    # =================================================
    # DASHBOARD FILTER TOOLBAR
    # =================================================
    def reset_filters():

        st.session_state["filter_month"] = "All"
        st.session_state["filter_category"] = "All"
        st.session_state["filter_customer"] = "All"
        st.session_state["filter_delivery"] = "All"
        st.session_state["filter_review"] = "All"
        
    with st.popover("🔎 Filters"):

        st.markdown("### Filter Pane")

        filter_col1, filter_col2 = st.columns(2)

        # MONTH FILTER

        months = ["All"] + sorted(
            dashboard_df["month"].dropna().unique().tolist(),
            reverse=True
        )

        selected_month = filter_col1.selectbox(
            "Month",
            months,
            key="filter_month"
        )

        # CATEGORY FILTER

        categories = ["All"] + sorted(
            dashboard_df["category"].dropna().unique().tolist()
        )

        selected_category = filter_col2.selectbox(
            "Product Category",
            categories,
            key="filter_category"
        )

        filter_col3, filter_col4 = st.columns(2)

        # CUSTOMER TYPE FILTER

        customer_types = [
            "All",
            "One-time Customer",
            "Repeat Customer"
        ]

        selected_customer_type = filter_col4.selectbox(
            "Customer Type",
            customer_types,
            key="filter_customer"
        )

        filter_col5, filter_col6 = st.columns(2)

        # DELIVERY STATUS FILTER

        delivery_statuses = [
            "All",
            "Early",
            "On Time",
            "Late",
            "Unknown"
        ]

        selected_delivery = filter_col5.selectbox(
            "Delivery Status",
            delivery_statuses,
            key="filter_delivery"
        )

        # REVIEW SCORE FILTER

        selected_review = filter_col6.selectbox(
            "Review Score",
            ["All", 1, 2, 3, 4, 5],
            key="filter_review"
        )

        st.divider()

        st.button(
    "Clear Filters",
    use_container_width=True,
    on_click=reset_filters
)


    # =================================================
    # HERO BANNER
    # =================================================

    st.markdown("""
    <div class="hero-banner">
        <h1>🛒 Cart2Insights</h1>
        <p>E-Commerce Business Intelligence Dashboard</p>
        <p>Turning Data into Business Decisions</p>
    </div>
    """, unsafe_allow_html=True)


    # =================================================
    # APPLY FILTERS
    # =================================================

    filtered_df = dashboard_df.copy()

    if selected_month != "All":

        filtered_df = filtered_df[
            filtered_df["month"] == selected_month
        ]

    if selected_category != "All":

        filtered_df = filtered_df[
            filtered_df["category"] == selected_category
        ]

    if selected_customer_type != "All":

        filtered_df = filtered_df[
            filtered_df["customer_type"] == selected_customer_type
        ]

    if selected_delivery != "All":

        filtered_df = filtered_df[
            filtered_df["delivery_status"] == selected_delivery
        ]

    if selected_review != "All":

        filtered_df = filtered_df[
            filtered_df["review_score"] == selected_review
        ]

    st.caption(
        f"Showing {len(filtered_df):,} order-item records "
        f"from {filtered_df['order_id'].nunique():,} orders."
    )


    # =================================================
    # CHECK FILTER RESULTS
    # =================================================

    if filtered_df.empty:

        st.warning(
            "No records match the selected filters. "
            "Please change your filter selections."
        )

    else:

        # =================================================
        # BUSINESS OVERVIEW
        # =================================================

        st.divider()
        st.header("📊 Business Overview")

        order_totals = (
            filtered_df.groupby("order_id")["item_revenue"]
            .sum()
        )

        order_summary = (
            filtered_df.drop_duplicates("order_id")
        )

        revenue = filtered_df["item_revenue"].sum()
        orders = filtered_df["order_id"].nunique()
        customers = filtered_df["customer_unique_id"].nunique()
        sellers = filtered_df["seller_id"].nunique()
        aov = order_totals.mean()
        rating = order_summary["review_score"].mean()

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "💰 Total Revenue",
            f"R$ {revenue:,.2f}"
        )

        col2.metric(
            "📦 Total Orders",
            f"{orders:,.0f}"
        )

        col3.metric(
            "👥 Unique Customers",
            f"{customers:,.0f}"
        )

        col4, col5, col6 = st.columns(3)

        col4.metric(
            "🏪 Total Sellers",
            f"{sellers:,.0f}"
        )

        col5.metric(
            "🛍️ Average Order Value",
            f"R$ {aov:,.2f}"
        )

        col6.metric(
            "⭐ Average Review Score",
            f"{rating:.2f} / 5"
            if pd.notna(rating) else "N/A"
        )


        # =================================================
        # SALES ANALYSIS
        # =================================================

        st.divider()
        st.header("📈 Sales Analysis")

        # MONTHLY REVENUE

        monthly_df = (
            filtered_df.groupby("month")["item_revenue"]
            .sum()
            .reset_index()
            .sort_values("month")
        )

        st.subheader("Monthly Revenue Trend")

        fig1 = px.line(
            monthly_df,
            x="month",
            y="item_revenue",
            markers=True,
            title="Monthly Revenue",
            color_discrete_sequence=["#2DD4BF"]
        )

        fig1.update_traces(
            line=dict(width=3),
            marker=dict(size=8)
        )

        fig1.update_xaxes(title="Month")
        fig1.update_yaxes(title="Revenue (R$)")

        st.plotly_chart(
            style_chart(fig1),
            use_container_width=True
        )

        # REVENUE BY CATEGORY

        category_df = (
            filtered_df.groupby("category")["item_revenue"]
            .sum()
            .reset_index(name="revenue")
            .sort_values("revenue", ascending=False)
            .head(10)
        )

        st.subheader("Top 10 Categories by Revenue")

        fig2 = px.bar(
            category_df,
            x="revenue",
            y="category",
            orientation="h",
            title="Revenue by Product Category",
            color="revenue",
            color_continuous_scale=[
                "#164E63",
                "#0D9488",
                "#5EEAD4"
            ]
        )

        fig2.update_layout(
            yaxis={"categoryorder": "total ascending"},
            coloraxis_showscale=False
        )

        st.plotly_chart(
            style_chart(fig2),
            use_container_width=True
        )

        # TOP PRODUCTS BY REVENUE

        product_df = (
            filtered_df.groupby("product_id")
            .agg(
                revenue=("item_revenue", "sum"),
                units_sold=("product_id", "count")
            )
            .reset_index()
            .sort_values("revenue", ascending=False)
            .head(10)
        )

        st.subheader("Top 10 Products by Revenue")

        fig3 = px.bar(
            product_df,
            x="revenue",
            y="product_id",
            orientation="h",
            title="Top Products",
            color="revenue",
            color_continuous_scale=[
                "#164E63",
                "#0F766E",
                "#2DD4BF",
                "#99F6E4"
            ],
            hover_data=["units_sold"]
        )

        fig3.update_layout(
            yaxis={"categoryorder": "total ascending"},
            coloraxis_showscale=False
        )

        st.plotly_chart(
            style_chart(fig3, height=500),
            use_container_width=True
        )


        # =================================================
        # CUSTOMER ANALYSIS
        # =================================================

        st.divider()
        st.header("👥 Customer Analysis")

        # ONE-TIME VS REPEAT CUSTOMERS

        customer_summary = (
            filtered_df.drop_duplicates("customer_unique_id")
            .groupby("customer_type")
            .size()
            .reset_index(name="customer_count")
        )

        st.subheader("One-time vs Repeat Customers")

        fig4 = px.pie(
            customer_summary,
            names="customer_type",
            values="customer_count",
            hole=0.55,
            color="customer_type",
            color_discrete_map={
                "One-time Customer": "#0F766E",
                "Repeat Customer": "#5EEAD4"
            }
        )

        fig4.update_traces(
            textposition="inside",
            textinfo="percent+label",
            marker=dict(
                line=dict(
                    color="#111D30",
                    width=3
                )
            )
        )

        st.plotly_chart(
            style_chart(fig4),
            use_container_width=True
        )

        # CUSTOMER SPENDING

        spending_df = (
            filtered_df.groupby("customer_unique_id")["item_revenue"]
            .sum()
            .reset_index(name="total_spending")
        )

        st.subheader("Customer Spending Distribution")

        fig5 = px.histogram(
            spending_df,
            x="total_spending",
            nbins=50,
            title="Distribution of Customer Spending",
            color_discrete_sequence=["#5EEAD4"]
        )

        fig5.update_traces(marker_line_width=0)

        fig5.update_xaxes(title="Total Spending (R$)")
        fig5.update_yaxes(title="Number of Customers")

        st.plotly_chart(
            style_chart(fig5),
            use_container_width=True
        )

        # TOP CUSTOMERS

        top_customer_df = (
            spending_df.sort_values(
                "total_spending",
                ascending=False
            ).head(10)
        )

        st.subheader("Top 10 Customers by Spending")

        st.dataframe(
            top_customer_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "customer_unique_id": "Customer ID",
                "total_spending": st.column_config.NumberColumn(
                    "Total Spending (R$)",
                    format="R$ %.2f"
                )
            }
        )


        # =================================================
        # SELLER & PRODUCT ANALYSIS
        # =================================================

        st.divider()
        st.header("🏪 Seller & Product Analysis")

        # TOP SELLERS BY REVENUE

        seller_revenue_df = (
            filtered_df.groupby("seller_id")
            .agg(
                total_orders=("order_id", "nunique"),
                units_sold=("product_id", "count"),
                total_revenue=("item_revenue", "sum")
            )
            .reset_index()
            .sort_values("total_revenue", ascending=False)
            .head(10)
        )

        st.subheader("Top 10 Sellers by Revenue")

        fig6 = px.bar(
            seller_revenue_df,
            x="total_revenue",
            y="seller_id",
            orientation="h",
            title="Seller Revenue Performance",
            color="total_revenue",
            color_continuous_scale=[
                "#164E63",
                "#0F766E",
                "#2DD4BF",
                "#99F6E4"
            ],
            hover_data=["total_orders", "units_sold"]
        )

        fig6.update_layout(
            yaxis={"categoryorder": "total ascending"},
            coloraxis_showscale=False
        )

        st.plotly_chart(
            style_chart(fig6, height=500),
            use_container_width=True
        )

        # TOP SELLERS BY UNITS SOLD

        seller_units_df = (
            filtered_df.groupby("seller_id")
            .agg(
                units_sold=("product_id", "count"),
                total_orders=("order_id", "nunique"),
                total_revenue=("item_revenue", "sum")
            )
            .reset_index()
            .sort_values("units_sold", ascending=False)
            .head(10)
        )

        st.subheader("Top 10 Sellers by Units Sold")

        fig7 = px.bar(
            seller_units_df,
            x="units_sold",
            y="seller_id",
            orientation="h",
            title="Seller Sales Volume",
            color="units_sold",
            color_continuous_scale=[
                "#164E63",
                "#0F766E",
                "#2DD4BF",
                "#99F6E4"
            ],
            hover_data=["total_orders", "total_revenue"]
        )

        fig7.update_layout(
            yaxis={"categoryorder": "total ascending"},
            coloraxis_showscale=False
        )

        st.plotly_chart(
            style_chart(fig7, height=500),
            use_container_width=True
        )

        # TOP PRODUCTS BY UNITS SOLD

        product_units_df = (
            filtered_df.groupby(["product_id", "category"])
            .agg(
                units_sold=("product_id", "count"),
                total_revenue=("item_revenue", "sum")
            )
            .reset_index()
            .sort_values("units_sold", ascending=False)
            .head(10)
        )

        st.subheader("Top 10 Products by Units Sold")

        fig8 = px.bar(
            product_units_df,
            x="units_sold",
            y="product_id",
            orientation="h",
            title="Best-Selling Products",
            color="units_sold",
            color_continuous_scale=[
                "#164E63",
                "#0F766E",
                "#2DD4BF",
                "#99F6E4"
            ],
            hover_data=["category", "total_revenue"]
        )

        fig8.update_layout(
            yaxis={"categoryorder": "total ascending"},
            coloraxis_showscale=False
        )

        st.plotly_chart(
            style_chart(fig8, height=500),
            use_container_width=True
        )

        # SELLER PERFORMANCE TABLE

        st.subheader("Seller Performance Details")

        st.dataframe(
            seller_revenue_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "seller_id": "Seller ID",
                "total_orders": "Total Orders",
                "units_sold": "Units Sold",
                "total_revenue": st.column_config.NumberColumn(
                    "Total Revenue (R$)",
                    format="R$ %.2f"
                )
            }
        )


       # =================================================
        # DELIVERY ANALYSIS
        # =================================================

        st.divider()
        st.header("🚚 Delivery Analysis")

        delivery_df = (
            order_summary.groupby("delivery_status")
            .size()
            .reset_index(name="order_count")
        )

        st.subheader("Orders by Delivery Status")

        fig9 = px.pie(
            delivery_df,
            names="delivery_status",
            values="order_count",
            hole=0.55,
            title="Delivery Status Distribution",
            color="delivery_status",
            color_discrete_map={
                "Early": "#2DD4BF",
                "Late": "#0F766E",
                "Unknown": "#164E63",
                "On Time": "#99F6E4"
            }
        )

        fig9.update_traces(
            textposition="inside",
            textinfo="percent",
            marker=dict(
                line=dict(
                    color="#111D30",
                    width=3
                )
            )
        )

        st.plotly_chart(
            style_chart(fig9),
            use_container_width=True
        )


        # =================================================
        # CUSTOMER EXPERIENCE
        # =================================================

        st.divider()
        st.header("⭐ Customer Experience")

        review_df = (
            order_summary.dropna(subset=["review_score"])
            .groupby("review_score")
            .size()
            .reset_index(name="review_count")
        )

        st.subheader("Review Score Distribution")

        fig10 = px.bar(
            review_df,
            x="review_score",
            y="review_count",
            title="Customer Review Scores",
            color="review_score",
            color_continuous_scale=[
                "#164E63",
                "#0F766E",
                "#2DD4BF",
                "#99F6E4"
            ]
        )

        fig10.update_layout(
            coloraxis_showscale=False
        )

        fig10.update_xaxes(
            title="Review Score",
            dtick=1
        )

        fig10.update_yaxes(
            title="Number of Orders"
        )

        st.plotly_chart(
            style_chart(fig10),
            use_container_width=True
        )


        # =================================================
        # DELIVERY VS REVIEW SCORE
        # =================================================

        delivery_review_df = (
            order_summary.dropna(subset=["review_score"])
            .groupby("delivery_status")["review_score"]
            .mean()
            .reset_index(name="average_review")
        )

        st.subheader("Average Review Score by Delivery Status")

        fig11 = px.bar(
            delivery_review_df,
            x="delivery_status",
            y="average_review",
            title="Delivery Status vs Customer Satisfaction",
            color="average_review",
            color_continuous_scale=[
                "#164E63",
                "#0F766E",
                "#2DD4BF",
                "#99F6E4"
            ]
        )

        fig11.update_layout(
            coloraxis_showscale=False
        )

        fig11.update_xaxes(
            title="Delivery Status"
        )

        fig11.update_yaxes(
            title="Average Review Score",
            range=[0, 5]
        )

        st.plotly_chart(
            style_chart(fig11),
            use_container_width=True
        )

        # =================================================
        # BUSINESS INSIGHTS & RECOMMENDATIONS
        # =================================================

        st.divider()
        st.header("💡 Business Insights & Recommendations")

        # TOP REVENUE CATEGORY

        category_insights = (
            filtered_df.groupby("category")["item_revenue"]
            .sum()
            .sort_values(ascending=False)
        )

        top_category = (
            category_insights.index[0]
            if not category_insights.empty else "N/A"
        )

        # LATE DELIVERY RATE

        total_delivery_orders = len(order_summary)

        late_orders = (
            order_summary["delivery_status"] == "Late"
        ).sum()

        late_delivery_rate = (
            (late_orders / total_delivery_orders) * 100
            if total_delivery_orders > 0 else 0
        )

        # REPEAT CUSTOMER RATE

        customer_insights = (
            filtered_df.drop_duplicates("customer_unique_id")
        )

        total_customers = customer_insights[
            "customer_unique_id"
        ].nunique()

        repeat_customers = (
            customer_insights["customer_type"]
            == "Repeat Customer"
        ).sum()

        repeat_customer_rate = (
            (repeat_customers / total_customers) * 100
            if total_customers > 0 else 0
        )

        # LOW REVIEW RATE

        valid_reviews = order_summary.dropna(
            subset=["review_score"]
        )

        low_reviews = (
            valid_reviews["review_score"] <= 2
        ).sum()

        total_reviews = len(valid_reviews)

        low_review_rate = (
            (low_reviews / total_reviews) * 100
            if total_reviews > 0 else 0
        )

        # DISPLAY INSIGHT METRICS

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "🏆 Top Revenue Category",
            top_category.replace("_", " ").title()
        )

        col2.metric(
            "🚚 Late Delivery Rate",
            f"{late_delivery_rate:.2f}%"
        )

        col3.metric(
            "🔁 Repeat Customer Rate",
            f"{repeat_customer_rate:.2f}%"
        )

        st.divider()

        st.subheader("📌 Key Business Recommendations")

        # RECOMMENDATION 1

        st.markdown(
            f"""
            **1. Customer Retention**

            Only {repeat_customer_rate:.2f}% of customers are repeat
            customers in the selected data. Introduce loyalty
            programmes, personalised offers and repeat-purchase
            campaigns.
            """
        )

        # RECOMMENDATION 2

        st.markdown(
            f"""
            **2. Delivery Improvement**

            {late_delivery_rate:.2f}% of orders are classified as
            late. Improve logistics coordination and monitor
            delivery partners to reduce delays.
            """
        )

        # RECOMMENDATION 3

        st.markdown(
            f"""
            **3. Customer Satisfaction**

            {low_review_rate:.2f}% of valid reviews have a score
            of 1 or 2. Investigate customer complaints and improve
            product and delivery experiences.
            """
        )

        # RECOMMENDATION 4

        st.markdown(
            f"""
            **4. Product Category Performance**

            **{top_category.replace("_", " ").title()}**
            is the highest-revenue category in the selected data.
            Analyse its successful products and explore opportunities
            to grow other categories.
            """
        )
        # =================================================
        # CLOSE DATABASE CONNECTION
        # =================================================

        connection.close()


        # =================================================
        # FOOTER
        # =================================================

        st.divider()

        st.caption(
            "Cart2Insights | E-Commerce Business Intelligence "
            "Dashboard | Built with Python, MySQL and Streamlit"
        )


# =====================================================
# DISCONNECTED SCREEN
# =====================================================

else:

    st.info(
        "Connect to MySQL using the left sidebar "
        "to view the Cart2Insights dashboard."
    )

    st.markdown("""
    ### Welcome to Cart2Insights

    Your e-commerce analytics dashboard brings together:

    - Business performance and KPIs
    - Sales and product insights
    - Customer behaviour and spending
    - Revenue trends and business intelligence
    """)