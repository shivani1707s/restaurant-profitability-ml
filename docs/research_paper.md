
# Cost Structure and Channel-Wise Profitability Analysis for Multi-Channel Restaurants

## Abstract

Restaurants increasingly operate across multiple sales channels, including in-store dining, third-party delivery platforms, and self-delivery. Although these channels can increase customer reach and revenue, they also have different operating costs and profit characteristics.

This project analyzes restaurant profitability across four channels: In-Store, Uber Eats, DoorDash, and Self-Delivery. It uses exploratory data analysis, feature engineering, machine learning, channel-wise profitability calculations, and scenario simulation to examine the relationship between revenue, cost structure, and net profit.

A machine learning regression pipeline was developed to estimate total net profit from selected restaurant characteristics and operating variables. A Streamlit dashboard was also developed to make the analysis accessible through interactive visualizations and scenario controls.

The results are intended to support better understanding of channel performance and cost-related profitability patterns. The analysis is based on the available dataset and should be interpreted as analytical support rather than audited financial advice or proof of causation.

## 1. Introduction

Multi-channel restaurant operations create opportunities to reach more customers, but each sales channel has a different cost structure.

In-store dining involves direct restaurant operations. Third-party delivery platforms can provide access to a wider customer base but may involve commission expenses. Self-delivery gives restaurants more control over the delivery experience but introduces delivery-related operating costs.

Comparing revenue alone may therefore give an incomplete picture of business performance. A channel generating higher revenue may not necessarily generate the highest net profit or profit margin.

This project examines channel-wise profitability and develops an interactive analytical solution to help identify important cost and operational factors.

## 2. Problem Statement

Restaurants need a structured way to compare the financial performance of different sales channels.

The main problem addressed is the difficulty of understanding how channel revenue, cost rates, order volume, and delivery expenses relate to overall restaurant profitability.

The project focuses on:

- Comparing revenue and net profit across sales channels.
- Examining channel-wise profit margins.
- Understanding the relationship between cost-related features and total net profit.
- Evaluating machine learning models for profit estimation.
- Exploring hypothetical changes in revenue and cost assumptions.
- Presenting findings through an interactive dashboard.

## 3. Project Objectives

1. Perform exploratory data analysis on restaurant operational and financial data.
2. Compare the profitability of In-Store, Uber Eats, DoorDash, and Self-Delivery.
3. Analyze the contribution of cost-related variables such as COGSRate, OPEXRate, and CommissionRate.
4. Develop a regression model to estimate total net profit.
5. Evaluate model performance using suitable regression metrics.
6. Build a Streamlit dashboard for interactive analysis.
7. Develop scenario-based tools to explore possible profitability changes.
8. Present practical recommendations based on the observed results.

## 4. Dataset Description

The project uses the **SkyCity Auckland Restaurants & Bars** dataset.

The dataset contains restaurant-level information, including:

- Restaurant identification and cuisine information.
- Restaurant segment and subregion.
- Average Order Value (AOV).
- Monthly order volume.
- Orders and revenue across different sales channels.
- Cost rates, including COGSRate and OPEXRate.
- CommissionRate.
- DeliveryRadiusKM and DeliveryCostPerOrder.
- Channel-wise net profit.
- Channel order-share variables.

The four channels analyzed are:

| Channel       | Revenue column      | Net profit column     |
| ------------- | ------------------- | --------------------- |
| In-Store      | InStoreRevenue      | InStoreNetProfit      |
| Uber Eats     | UberEatsRevenue     | UberEatsNetProfit     |
| DoorDash      | DoorDashRevenue     | DoorDashNetProfit     |
| Self-Delivery | SelfDeliveryRevenue | SelfDeliveryNetProfit |

Total revenue is calculated as the sum of the four channel revenue columns.

Total net profit is calculated as the sum of the four channel net profit columns.

## 5. Methodology

### 5.1 Data Understanding and Cleaning

The dataset was loaded using Python and Pandas. Its structure, column names, data types, missing values, duplicate records, and descriptive statistics were examined.

Data preparation was performed to make the dataset suitable for exploratory analysis and machine learning.

### 5.2 Exploratory Data Analysis

Exploratory data analysis was performed to understand the distribution and relationships of important variables.

The analysis included:

- Restaurant and cuisine-level comparisons.
- Revenue distribution across channels.
- Channel-wise net profit comparisons.
- Profit margin analysis.
- Examination of cost rates and order volumes.
- Visualizations to identify patterns and differences.

### 5.3 Feature Engineering

Additional analytical features were created, including:

- TotalNetProfit: combined net profit from all four channels.
- TotalRevenue: combined revenue from all four channels.
- ProfitMargin: total net profit divided by total revenue, expressed as a percentage.
- Operational and channel-related features for model training.

Direct profit and revenue components used to construct the target were excluded from the model inputs to reduce direct target leakage.

### 5.4 Machine Learning

The project was treated as a regression problem.

The target variable was TotalNetProfit. Selected restaurant characteristics and operational variables were used as input features.

The preprocessing pipeline included:

- Median imputation for numerical features.
- Standard scaling for numerical features.
- Most-frequent imputation for categorical features.
- One-hot encoding for categorical features.

The models evaluated included:

- Dummy Regressor.
- Linear Regression.
- Random Forest Regressor.
- Gradient Boosting Regressor.

The dataset was divided into training and testing subsets using an 80:20 split with a fixed random seed of 42.

### 5.5 Model Evaluation

Model performance was evaluated using:

- Mean Absolute Error (MAE).
- Root Mean Squared Error (RMSE).
- R-squared (R²).
- Five-fold cross-validation.
- Actual-versus-predicted comparison.
- Residual analysis.
- Permutation feature importance.

The final model and its preprocessing pipeline were saved for use in the Streamlit application.

**Final model name:** Random Forest

**Test MAE:** 867.68845

**Test RMSE:** 1171.6977

**Test R²:** 0.9573

### 5.6 Explainable Machine Learning

Permutation feature importance was used to examine how much model performance changed when individual features were shuffled.

The recorded feature importance results included:

| Feature            | Permutation importance |
| ------------------ | ---------------------: |
| OPEXRate           |                2981.99 |
| COGSRate           |                 888.93 |
| SelfDeliveryOrders |                 753.00 |
| MonthlyOrders      |                 535.35 |
| Segment            |                 324.96 |
| InStoreOrders      |                 302.59 |
| AOV                |                 265.81 |
| UberEatsOrders     |                 134.78 |
| DoorDashOrders     |                  79.20 |
| CommissionRate     |                  55.60 |

OPEXRate had the highest recorded permutation importance, followed by COGSRate and SelfDeliveryOrders.

These values indicate predictive usefulness within the evaluated model and dataset. They do not establish that changing a feature will cause a corresponding change in profit.

### 5.7 Channel-Wise Profitability Analysis

The project calculates revenue, net profit, order volume, and profit margin for each sales channel.

Profit margin is calculated as:

**Profit Margin (%) = (Net Profit / Revenue) × 100**

The dashboard compares channel performance and provides descriptive insights based on the selected dataset records.

### 5.8 What-If Scenario Analysis

A scenario simulator was developed to explore hypothetical changes in:

- Revenue.
- Cost of Goods Sold rate.
- Operating Expense rate.
- Self-delivery costs.

The simulator estimates the change in profit under user-selected assumptions.

These outputs are illustrative scenario estimates. Their reliability depends on the accuracy of the underlying cost definitions and assumptions.

## 6. Results and Discussion

The exploratory analysis and dashboard provide a structured comparison of the four sales channels.

The permutation feature importance analysis identified OPEXRate and COGSRate as the two highest-ranked features in the recorded results. SelfDeliveryOrders and MonthlyOrders were also among the more influential features.

This suggests that cost-related variables and order activity contain useful information for estimating total net profit in this dataset.

The dashboard allows users to examine differences in channel revenue, net profit, and profit margin. It also provides restaurant-level comparisons and hypothetical scenario analysis.

**Insert your actual dashboard screenshots and final model comparison table in this section before submission.**

## 7. Business Recommendations

Based on the analytical framework, the following recommendations can be considered:

1. **Monitor cost structure:** Regularly review food costs and operating expenses because the evaluated model identified these as important predictive features.
2. **Compare profit margins, not just revenue:** Evaluate each sales channel using both net profit and profit margin.
3. **Review third-party commission costs:** Examine commission arrangements and their effect on delivery-channel profitability.
4. **Evaluate self-delivery operations:** Consider order volume, delivery radius, and delivery cost when assessing self-delivery performance.
5. **Use scenario analysis carefully:** Test hypothetical changes before making operational decisions, and validate the cost assumptions.
6. **Review performance regularly:** Update the analysis when more recent and reliable restaurant data becomes available.

These recommendations should be evaluated alongside customer demand, service quality, operational capacity, and actual financial records.

## 8. Limitations

The project has several limitations:

- Results depend on the completeness and accuracy of the supplied dataset.
- The analysis reflects the available records and does not automatically represent future performance.
- The target variable is calculated from the existing channel net profit columns.
- Model feature importance represents predictive association, not causation.
- The scenario simulator uses estimated cost bases and assumptions that require validation.
- The available analysis does not establish the impact of changing a commission rate or operating cost in a real restaurant.
- The model's performance on unseen restaurants and future periods requires separate validation.

## 9. Conclusion

This project demonstrates an end-to-end approach to restaurant profitability analysis using data analytics, machine learning, and interactive visualization.

It compares four restaurant sales channels, examines cost-related variables, evaluates regression models, and provides scenario-based analysis through a Streamlit dashboard.

The findings highlight the importance of evaluating restaurant performance through net profit, profit margin, order activity, and cost structure rather than relying on revenue alone.

The project provides a foundation for more detailed restaurant financial analysis as additional validated operational and financial data becomes available.

## 10. Tools and Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Plotly
- Scikit-learn
- Joblib
- Jupyter Notebook
- Streamlit
- Git and GitHub

## 11. Project Deliverables

- Exploratory data analysis notebooks.
- Feature engineering and machine learning notebooks.
- Model evaluation and feature importance analysis.
- Channel-wise profitability and scenario analysis.
- Interactive Streamlit dashboard.
- Research paper and executive summary.

## 12. References

- SkyCity Auckland Restaurants & Bars dataset supplied for this project.
- Python documentation.
- Pandas documentation.
- Scikit-learn documentation.
- Streamlit documentation.

**Database Source URL :     [drive.google.com/file/d/16TvFVa81zH3uRI2fRqYGLohIZAPKNTW3/view](https://drive.google.com/file/d/16TvFVa81zH3uRI2fRqYGLohIZAPKNTW3/view)**
