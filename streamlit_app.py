from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from src.channel_optimization import calculate_channel_profitability

# --------------------------------------------------
# 1. APP CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Restaurant Profitability Analytics",
    page_icon="🍽️",
    layout="wide"
)

PROJECT_ROOT = Path(__file__).resolve().parent

DATA_PATH = PROJECT_ROOT / "data" / "SkyCity Auckland Restaurants & Bars.csv"
MODEL_PATH = PROJECT_ROOT / "models" / "restaurant_profit_model.joblib"


# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)

    aliases = {
        "InStoreOrdersCount": "InStoreOrders",
        "UberEatsOrdersCount": "UberEatsOrders",
        "DoorDashOrdersCount": "DoorDashOrders",
        "SelfDeliveryOrdersCount": "SelfDeliveryOrders",
        "DeliveryCostOrder": "DeliveryCostPerOrder"
    }

    for old, new in aliases.items():
        if old in data.columns and new not in data.columns:
            data.rename(columns={old: new}, inplace=True)

    return data


@st.cache_resource
def load_model():
    if not MODEL_PATH.exists():
        return None, None, None

    saved = joblib.load(MODEL_PATH)

    if isinstance(saved, dict) and "model" in saved:
        return (
            saved["model"],
            saved.get("model_name", "Trained model"),
            saved.get("features")
        )

    return saved, "Trained model", None


if not DATA_PATH.exists():
    st.error(f"Dataset not found: {DATA_PATH}")
    st.stop()

df = load_data()

model, model_name, saved_features = load_model()


# --------------------------------------------------
# 3. COLUMN DEFINITIONS
# --------------------------------------------------

channel_columns = {
    "In-Store": {
        "revenue": "InStoreRevenue",
        "profit": "InStoreNetProfit",
        "orders": "InStoreOrders"
    },
    "Uber Eats": {
        "revenue": "UberEatsRevenue",
        "profit": "UberEatsNetProfit",
        "orders": "UberEatsOrders"
    },
    "DoorDash": {
        "revenue": "DoorDashRevenue",
        "profit": "DoorDashNetProfit",
        "orders": "DoorDashOrders"
    },
    "Self-Delivery": {
        "revenue": "SelfDeliveryRevenue",
        "profit": "SelfDeliveryNetProfit",
        "orders": "SelfDeliveryOrders"
    }
}

profit_columns = [
    "InStoreNetProfit",
    "UberEatsNetProfit",
    "DoorDashNetProfit",
    "SelfDeliveryNetProfit"
]

revenue_columns = [
    "InStoreRevenue",
    "UberEatsRevenue",
    "DoorDashRevenue",
    "SelfDeliveryRevenue"
]

required = profit_columns + revenue_columns

missing = [col for col in required if col not in df.columns]

if missing:
    st.error(f"Required dataset columns are missing: {missing}")
    st.stop()


# --------------------------------------------------
# 4. DERIVED METRICS
# --------------------------------------------------

df["TotalRevenue"] = df[revenue_columns].sum(axis=1)
df["TotalNetProfit"] = df[profit_columns].sum(axis=1)

df["ProfitMargin"] = np.where(
    df["TotalRevenue"] != 0,
    df["TotalNetProfit"] / df["TotalRevenue"] * 100,
    0
)


# --------------------------------------------------
# 5. SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("Dashboard Filters")

filtered_df = df.copy()

for column in ["CuisineType", "Segment", "Subregion"]:
    if column in filtered_df.columns:
        options = sorted(
            filtered_df[column].dropna().astype(str).unique()
        )

        selected = st.sidebar.multiselect(
            f"Select {column}",
            options=options,
            default=options
        )

        filtered_df = filtered_df[
            filtered_df[column].astype(str).isin(selected)
        ]

if "RestaurantName" in filtered_df.columns:
    restaurant_options = sorted(
        filtered_df["RestaurantName"].dropna().astype(str).unique()
    )

    selected_restaurants = st.sidebar.multiselect(
        "Select Restaurants",
        options=restaurant_options,
        default=restaurant_options
    )

    filtered_df = filtered_df[
        filtered_df["RestaurantName"].astype(str).isin(
            selected_restaurants
        )
    ]

if filtered_df.empty:
    st.warning("No restaurants match your selected filters.")
    st.stop()


# --------------------------------------------------
# 6. DASHBOARD HEADER
# --------------------------------------------------

st.title("🍽️ Restaurant Profitability Analytics")

st.markdown(
    "### Cost Structure and Channel-Wise Profitability Analysis"
)

st.caption(
    "Analyze restaurant revenue, costs, profit and channel performance."
)


# --------------------------------------------------
# 7. KPI CARDS
# --------------------------------------------------

total_restaurants = (
    filtered_df["RestaurantID"].nunique()
    if "RestaurantID" in filtered_df.columns
    else len(filtered_df)
)

total_revenue = filtered_df["TotalRevenue"].sum()
total_profit = filtered_df["TotalNetProfit"].sum()

overall_margin = (
    total_profit / total_revenue * 100
    if total_revenue != 0 else 0
)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Restaurants", f"{total_restaurants:,}")
c2.metric("Total Revenue", f"${total_revenue:,.2f}")
c3.metric("Total Net Profit", f"${total_profit:,.2f}")
c4.metric("Profit Margin", f"{overall_margin:.2f}%")


st.divider()


# --------------------------------------------------
# 8. CHANNEL-WISE ANALYSIS
# --------------------------------------------------

st.subheader("Channel-Wise Profitability")

channel_data = []

for channel, columns in channel_columns.items():

    revenue = filtered_df[columns["revenue"]].sum()
    profit = filtered_df[columns["profit"]].sum()

    orders = (
        filtered_df[columns["orders"]].sum()
        if columns["orders"] in filtered_df.columns
        else 0
    )

    margin = profit / revenue * 100 if revenue else 0

    channel_data.append({
        "Channel": channel,
        "Revenue": revenue,
        "Net Profit": profit,
        "Orders": orders,
        "Profit Margin (%)": margin
    })

channel_df = pd.DataFrame(channel_data)

left, right = st.columns(2)

with left:
    fig = px.bar(
        channel_df,
        x="Channel",
        y="Revenue",
        title="Revenue by Sales Channel",
        text_auto=".2s"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:
    fig = px.bar(
        channel_df,
        x="Channel",
        y="Net Profit",
        title="Net Profit by Sales Channel",
        text_auto=".2s"
    )

    st.plotly_chart(fig, use_container_width=True)

st.dataframe(
    channel_df.style.format({
        "Revenue": "${:,.2f}",
        "Net Profit": "${:,.2f}",
        "Orders": "{:,.0f}",
        "Profit Margin (%)": "{:.2f}%"
    }),
    use_container_width=True
)


# --------------------------------------------------
# 9. REVENUE DISTRIBUTION
# --------------------------------------------------

st.subheader("Revenue Distribution by Channel")

fig = px.pie(
    channel_df,
    names="Channel",
    values="Revenue",
    hole=0.45
)

st.plotly_chart(fig, use_container_width=True)


# --------------------------------------------------
# 10. CUISINE ANALYSIS
# --------------------------------------------------

if "CuisineType" in filtered_df.columns:

    st.subheader("Cuisine-Wise Profitability")

    cuisine_df = (
        filtered_df.groupby("CuisineType", as_index=False)
        .agg(
            Revenue=("TotalRevenue", "sum"),
            NetProfit=("TotalNetProfit", "sum")
        )
    )

    cuisine_df["ProfitMargin"] = np.where(
        cuisine_df["Revenue"] != 0,
        cuisine_df["NetProfit"] / cuisine_df["Revenue"] * 100,
        0
    )

    fig = px.bar(
        cuisine_df,
        x="CuisineType",
        y="NetProfit",
        color="ProfitMargin",
        title="Net Profit by Cuisine",
        labels={"ProfitMargin": "Profit Margin (%)"}
    )

    st.plotly_chart(fig, use_container_width=True)


# --------------------------------------------------
# 11. TOP RESTAURANTS
# --------------------------------------------------

st.subheader("Top Performing Restaurants")

if "RestaurantName" in filtered_df.columns:

    top_restaurants = (
        filtered_df.groupby("RestaurantName", as_index=False)
        .agg(
            Revenue=("TotalRevenue", "sum"),
            NetProfit=("TotalNetProfit", "sum")
        )
        .sort_values("NetProfit", ascending=False)
        .head(10)
    )

    fig = px.bar(
        top_restaurants,
        x="NetProfit",
        y="RestaurantName",
        orientation="h",
        title="Top 10 Restaurants by Net Profit"
    )

    st.plotly_chart(fig, use_container_width=True)


# --------------------------------------------------
# 12. CHANNEL RECOMMENDATION
# --------------------------------------------------

st.subheader("Channel Performance Insights")

best_channel = channel_df.loc[
    channel_df["Profit Margin (%)"].idxmax()
]

worst_channel = channel_df.loc[
    channel_df["Profit Margin (%)"].idxmin()
]

st.write(
    f"**Highest profit-margin channel:** {best_channel['Channel']} "
    f"({best_channel['Profit Margin (%)']:.2f}%)"
)

st.write(
    f"**Lowest profit-margin channel:** {worst_channel['Channel']} "
    f"({worst_channel['Profit Margin (%)']:.2f}%)"
)

st.caption(
    "These are descriptive comparisons of the selected data, not "
    "automatic proof that a channel should be expanded or discontinued. "
    "Consider order volume, capacity and operational constraints too."
)


# --------------------------------------------------
# 13. ML PROFIT PREDICTION
# --------------------------------------------------

st.divider()

st.subheader("🤖 Machine Learning Profit Prediction")

if model is None:

    st.warning(
        "Trained model not found. Run the model training and evaluation "
        "notebooks first."
    )

else:

    st.write(f"Loaded model: **{model_name}**")

    categorical_features = [
        "CuisineType",
        "Segment",
        "Subregion"
    ]

    numeric_features = [
        "GrowthFactor",
        "AOV",
        "MonthlyOrders",
        "InStoreOrders",
        "UberEatsOrders",
        "DoorDashOrders",
        "SelfDeliveryOrders",
        "COGSRate",
        "OPEXRate",
        "CommissionRate",
        "DeliveryRadiusKM",
        "DeliveryCostPerOrder"
    ]

    expected_features = (
        list(saved_features)
        if saved_features
        else categorical_features + numeric_features
    )

    available_features = [
        col for col in expected_features if col in df.columns
    ]

    missing_features = [
        col for col in expected_features if col not in df.columns
    ]

    if missing_features:

        st.error(
            f"Model input columns are missing from the dataset: "
            f"{missing_features}"
        )

    else:

        st.write(
            "Choose restaurant characteristics to estimate total net "
            "profit using the trained model."
        )

        with st.form("prediction_form"):

            input_values = {}

            for feature in expected_features:

                if feature in categorical_features:

                    choices = sorted(
                        df[feature].dropna().astype(str).unique()
                    )

                    input_values[feature] = st.selectbox(
                        feature,
                        choices
                    )

                else:

                    default_value = float(
                        pd.to_numeric(
                            df[feature], errors="coerce"
                        ).median()
                    )

                    input_values[feature] = st.number_input(
                        feature,
                        value=default_value
                    )

            submitted = st.form_submit_button(
                "Predict Total Net Profit"
            )

        if submitted:

            sample = pd.DataFrame(
                [input_values],
                columns=expected_features
            )

            prediction = float(model.predict(sample)[0])

            st.success(
                f"Estimated Total Net Profit: ${prediction:,.2f}"
            )

            st.caption(
                "This is a model-based estimate using the supplied "
                "dataset's patterns, not a guaranteed future profit."
            )


# --------------------------------------------------
# 14. DOWNLOAD FILTERED DATA
# --------------------------------------------------

st.divider()

st.subheader("Download Analysis")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Restaurant Data",
    data=csv_data,
    file_name="restaurant_profitability_analysis.csv",
    mime="text/csv"
)


# ==========================================
# CHANNEL OPTIMIZATION & WHAT-IF ANALYSIS
# ==========================================

st.divider()

st.header("Channel Optimization & What-If Analysis")

channel_results = calculate_channel_profitability(filtered_df)

if not channel_results.empty:

    st.subheader("Channel-wise Profitability")

    st.dataframe(
        channel_results.style.format({
            "Revenue": "{:,.2f}",
            "Net Profit": "{:,.2f}",
            "Profit Margin (%)": "{:.2f}%"
        }),
        use_container_width=True
    )

    
    st.subheader("Commission Reduction Simulator")

    selected_channel = st.selectbox(
        "Select delivery channel",
        ["Uber Eats", "DoorDash"]
    )

    reduction_percentage = st.slider(
        "Reduce commission by (%)",
        min_value=0,
        max_value=50,
        value=10,
        step=5
    )

    revenue_columns = {
        "Uber Eats": "UberEatsRevenue",
        "DoorDash": "DoorDashRevenue"
    }

    revenue_col = revenue_columns[selected_channel]
    commission_col = "CommissionRate"

    if revenue_col in df.columns and commission_col in df.columns:

        # Calculate commission using each restaurant's revenue and rate.
        current_revenue = df[revenue_col].fillna(0).sum()

        current_commission = (
            df[revenue_col].fillna(0) *
            df[commission_col].fillna(0)
        ).sum()

        new_commission = current_commission * (
            1 - reduction_percentage / 100
        )

        additional_profit = current_commission - new_commission

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Current Commission",
            f"${current_commission:,.2f}"
        )

        col2.metric(
            "New Commission",
            f"${new_commission:,.2f}"
        )

        col3.metric(
            "Estimated Additional Profit",
            f"${additional_profit:,.2f}"
        )

        st.info(
            f"Reducing {selected_channel} commission by "
            f"{reduction_percentage}% could save "
            f"${additional_profit:,.2f} in commission costs."
        )

    else:
        st.error(
            "Required revenue or CommissionRate column is missing."
        )
        
else:
    st.warning("No channel profitability data available.")



# ==========================================
# CHANNEL PERFORMANCE VISUALIZATION
# ==========================================

st.divider()
st.header("Channel Performance Analysis")

channel_df = calculate_channel_profitability(filtered_df)

if not channel_df.empty:

    # Revenue comparison
    st.subheader("1. Revenue by Sales Channel")

    revenue_chart = px.bar(
        channel_df,
        x="Channel",
        y="Revenue",
        color="Channel",
        title="Total Revenue by Channel",
        text_auto=".2s"
    )

    st.plotly_chart(revenue_chart, use_container_width=True)

    # Net profit comparison
    st.subheader("2. Net Profit by Sales Channel")

    profit_chart = px.bar(
        channel_df,
        x="Channel",
        y="Net Profit",
        color="Channel",
        title="Total Net Profit by Channel",
        text_auto=".2s"
    )

    st.plotly_chart(profit_chart, use_container_width=True)

    # Profit margin comparison
    st.subheader("3. Profit Margin Comparison")

    margin_chart = px.bar(
        channel_df,
        x="Channel",
        y="Profit Margin (%)",
        color="Channel",
        title="Profit Margin by Channel",
        text_auto=".2f"
    )

    st.plotly_chart(margin_chart, use_container_width=True)

    # Business recommendations
    st.subheader("4. Automated Business Recommendations")

    highest_profit = channel_df.loc[
        channel_df["Net Profit"].idxmax()
    ]

    highest_margin = channel_df.loc[
        channel_df["Profit Margin (%)"].idxmax()
    ]

    lowest_profit = channel_df.loc[
        channel_df["Net Profit"].idxmin()
    ]

    st.success(
        f"Highest total profit: {highest_profit['Channel']} "
        f"(${highest_profit['Net Profit']:,.2f})"
    )

    st.info(
        f"Highest profit margin: {highest_margin['Channel']} "
        f"({highest_margin['Profit Margin (%)']:.2f}%)"
    )

    if lowest_profit["Net Profit"] < 0:
        st.warning(
            f"{lowest_profit['Channel']} is generating a loss of "
            f"${abs(lowest_profit['Net Profit']):,.2f}. "
            "Review its operating and variable costs."
        )
    else:
        st.info(
            f"{lowest_profit['Channel']} has the lowest total profit. "
            "Investigate its revenue, costs and order volume."
        )

    st.caption(
        "Recommendations are based on historical aggregated results. "
        "Consider order volume, capacity, customer demand and operating "
        "constraints before changing channel strategy."
    )

else:
    st.warning("Channel data is not available for visualization.")
    


# ==========================================
# ADVANCED WHAT-IF PROFIT SIMULATOR
# ==========================================

scenario_required_columns = [
    "COGSRate",
    "OPEXRate",
    "SD_DeliveryTotalCost"
]

missing_scenario_columns = [
    col for col in scenario_required_columns
    if col not in df.columns
]

if missing_scenario_columns:
    st.warning(
        f"What-If Simulator unavailable. Missing columns: "
        f"{missing_scenario_columns}"
    )
else:
    st.header("Advanced What-If Profit Simulator")

    st.write(   
        "Explore how changes in revenue, food costs, operating "
        "expenses and delivery costs affect estimated restaurant profit."
    )

    col1, col2 = st.columns(2)

    with col1:
        revenue_change = st.slider(
            "Revenue Change (%)", -30, 50, 0, 5
        )

        cogs_change = st.slider(
            "COGS Rate Change (%)", -30, 50, 0, 5
        )

    with col2:
        opex_change = st.slider(
            "OPEX Rate Change (%)", -30, 50, 0, 5
        )

        delivery_change = st.slider(
            "Self-Delivery Cost Change (%)", -30, 50, 0, 5
        )


# ==========================================
# IMPROVED PROFIT SCENARIO CALCULATION
# ==========================================

revenue_columns = [
    "InStoreRevenue",
    "UberEatsRevenue",
    "DoorDashRevenue",
    "SelfDeliveryRevenue"
]

profit_columns = [
    "InStoreNetProfit",
    "UberEatsNetProfit",
    "DoorDashNetProfit",
    "SelfDeliveryNetProfit"
]

current_revenue = df[revenue_columns].sum().sum()
current_profit = df[profit_columns].sum().sum()

# Estimated cost bases
current_cogs = (
    df[revenue_columns].sum(axis=1) *
    df["COGSRate"].fillna(0)
).sum()

current_opex = (
    df[revenue_columns].sum(axis=1) *
    df["OPEXRate"].fillna(0)
).sum()

current_delivery = df["SD_DeliveryTotalCost"].sum()

# Scenario calculations
new_revenue = current_revenue * (1 + revenue_change / 100)
new_cogs = current_cogs * (1 + cogs_change / 100)
new_opex = current_opex * (1 + opex_change / 100)
new_delivery = current_delivery * (1 + delivery_change / 100)

# Change in profit relative to reported baseline
revenue_impact = new_revenue - current_revenue
cogs_impact = current_cogs - new_cogs
opex_impact = current_opex - new_opex
delivery_impact = current_delivery - new_delivery

profit_impact = (
    revenue_impact
    + cogs_impact
    + opex_impact
    + delivery_impact
)

simulated_profit = current_profit + profit_impact

st.subheader("Scenario Results")

c1, c2, c3 = st.columns(3)

c1.metric("Current Profit", f"${current_profit:,.2f}")
c2.metric("Simulated Profit", f"${simulated_profit:,.2f}")
c3.metric(
    "Profit Impact",
    f"${profit_impact:,.2f}"
)

st.caption(
    "Scenario estimates assume independent changes in revenue "
    "and costs. Cost bases are estimated using the dataset rates; "
    "validate cost definitions before using these results for decisions."
)



# ==========================================
# INDIVIDUAL RESTAURANT PROFIT EXPLANATION
# ==========================================

st.divider()
st.header("Individual Restaurant Profit Analysis")

# Load the trained model bundle
model_path = PROJECT_ROOT / "models" / "restaurant_profit_model.joblib"

if model_path.exists():

    model_bundle = joblib.load(model_path)
    trained_model = model_bundle["model"]
    feature_columns = model_bundle["features"]

    # Select a restaurant
    restaurant_options = df["RestaurantID"].astype(str).tolist()

    selected_restaurant = st.selectbox(
        "Select Restaurant",
        restaurant_options
    )

    restaurant = df[
        df["RestaurantID"].astype(str) == selected_restaurant
    ].iloc[[0]]

    # Prepare model input
    X_restaurant = restaurant[feature_columns]

    # Predict profit
    predicted_profit = trained_model.predict(X_restaurant)[0]

    actual_profit = restaurant[
        [
            "InStoreNetProfit",
            "UberEatsNetProfit",
            "DoorDashNetProfit",
            "SelfDeliveryNetProfit"
        ]
    ].sum(axis=1).iloc[0]

    difference = predicted_profit - actual_profit

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Predicted Profit",
        f"${predicted_profit:,.2f}"
    )

    col2.metric(
        "Actual Profit",
        f"${actual_profit:,.2f}"
    )

    col3.metric(
        "Prediction Difference",
        f"${difference:,.2f}"
    )

    st.subheader("Restaurant Details")

    st.write("Restaurant:", restaurant["RestaurantName"].iloc[0])
    st.write("Cuisine:", restaurant["CuisineType"].iloc[0])
    st.write("Segment:", restaurant["Segment"].iloc[0])
    st.write("Monthly Orders:", int(restaurant["MonthlyOrders"].iloc[0]))
    st.write("Average Order Value:", f"${restaurant['AOV'].iloc[0]:,.2f}")

else:
    st.warning("Trained model file not found.")


st.divider()
st.caption("Restaurant Profitability ML Project | Analytics Dashboard")
            
