
import pandas as pd

def calculate_channel_profitability(df):
    """
    Summarize revenue, costs and profit by sales channel.
    """

    channels = {
        "In-Store": {
            "revenue": "InStoreRevenue",
            "profit": "InStoreNetProfit"
        },
        "Uber Eats": {
            "revenue": "UberEatsRevenue",
            "profit": "UberEatsNetProfit"
        },
        "DoorDash": {
            "revenue": "DoorDashRevenue",
            "profit": "DoorDashNetProfit"
        },
        "Self Delivery": {
            "revenue": "SelfDeliveryRevenue",
            "profit": "SelfDeliveryNetProfit"
        }
    }

    results = []

    for channel, columns in channels.items():
        revenue_col = columns["revenue"]
        profit_col = columns["profit"]

        if revenue_col not in df.columns or profit_col not in df.columns:
            continue

        revenue = df[revenue_col].sum()
        profit = df[profit_col].sum()

        margin = (profit / revenue * 100) if revenue else 0

        results.append({
            "Channel": channel,
            "Revenue": revenue,
            "Net Profit": profit,
            "Profit Margin (%)": margin
        })

    return pd.DataFrame(results)

def simulate_commission_reduction(
    revenue,
    commission_rate,
    reduction_percentage
):
    """
    Estimate additional profit from reducing commission.
    """

    current_commission = revenue * commission_rate

    new_commission_rate = commission_rate * (
        1 - reduction_percentage / 100
    )

    new_commission = revenue * new_commission_rate

    additional_profit = current_commission - new_commission

    return {
        "Current Commission": current_commission,
        "New Commission": new_commission,
        "Additional Profit": additional_profit,
        "New Commission Rate (%)": new_commission_rate * 100
    }