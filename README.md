# Restaurant Channel Profitability Analysis

An end-to-end Data Science and Machine Learning project that analyzes restaurant cost structures, compares sales channel profitability, and supports data-driven business decisions through an interactive Streamlit dashboard.

## Project Overview

Modern restaurants operate through multiple sales channels, including in-store dining, third-party food delivery platforms, and self-delivery services.

Although these channels can increase revenue and customer reach, each channel has a different cost structure. Third-party platforms charge commissions, while self-delivery involves additional operational and logistics expenses.

This project analyzes the financial performance of four restaurant sales channels to understand how revenue, operating costs, commissions, and delivery expenses influence profitability.

## Project Objectives

- Analyze restaurant revenue and cost structures.
- Compare profitability across different sales channels.
- Identify important factors associated with total net profit.
- Build and evaluate machine learning regression models.
- Apply explainable AI using permutation feature importance.
- Simulate commission reductions and cost optimization scenarios.
- Develop an interactive dashboard using Streamlit.
- Generate actionable business insights and recommendations.

## Sales Channels Analyzed

| Sales Channel   | Description                                      |
| --------------- | ------------------------------------------------ |
| In-Store Dining | Revenue and profitability from restaurant dining |
| Uber Eats       | Third-party food delivery platform               |
| DoorDash        | Third-party food delivery platform               |
| Self-Delivery   | Restaurant-managed delivery operations           |

## Technologies Used

| Technology       | Purpose                                |
| ---------------- | -------------------------------------- |
| Python           | Core programming language              |
| Pandas           | Data manipulation and analysis         |
| NumPy            | Numerical computations                 |
| Matplotlib       | Data visualization                     |
| Seaborn          | Statistical visualization              |
| Plotly           | Interactive charts                     |
| Scikit-learn     | Machine learning and model evaluation  |
| Joblib           | Saving and loading trained models      |
| Streamlit        | Interactive web dashboard              |
| Jupyter Notebook | Data analysis and experimentation      |
| Git & GitHub     | Version control and project management |

## Machine Learning Approach

This project uses regression algorithms to estimate total restaurant net profit based on selected operational and cost-related features.

### Models Evaluated

1. Dummy Regressor
2. Linear Regression
3. Random Forest Regressor
4. Gradient Boosting Regressor

### Model Evaluation

The models are evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R-squared (R²)
- Cross-validation

The best-performing model is saved and integrated into the Streamlit application.

**Note:** The model estimates current total net profit from the available input features. It is not presented as a validated future-profit forecasting system.

## Explainable AI

Permutation feature importance is used to understand which features contribute most to the predictive performance of the trained model.

The analysis identified the following important predictive features:

- OPEXRate
- COGSRate
- SelfDeliveryOrders
- MonthlyOrders
- Segment

Feature importance indicates predictive usefulness and does not establish a causal relationship.

## Channel Optimization

A dedicated optimization module evaluates channel-wise profitability and commission-reduction scenarios.

Key capabilities include:

- Channel-wise revenue and net profit comparison.
- Profit margin analysis.
- Commission reduction simulation.
- Cost optimization scenarios.
- Estimated additional profit under different assumptions.

Scenario outputs are illustrative estimates and should be validated against actual financial records and accounting definitions.

## Streamlit Dashboard

The interactive dashboard provides:

- Restaurant performance KPIs.
- Revenue and profitability analysis.
- Channel-wise performance comparisons.
- Cuisine and restaurant analysis.
- Machine learning profit estimates.
- Permutation feature importance visualization.
- Commission reduction simulator.
- Advanced What-If scenario analysis.
- Individual restaurant analysis.

### Live Application

**Streamlit Dashboard:** [restaurant-profitability-ml-shydekylg4grr79hwvue8u.streamlit.app](https://restaurant-profitability-ml-shydekylg4grr79hwvue8u.streamlit.app/)

## Project Structure

```text
Restaurant-Profitability-Analysis/
│
├── data/
│   └── SkyCity Auckland Restaurants & Bars.csv
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_feature_engineering.ipynb
│   ├── 04_model_training.ipynb
│   ├── 05_model_evaluation.ipynb
│   └── 06_channel_optimization.ipynb
│
├── src/
│   ├── __init__.py
│   ├── feature_engineering.py
│   └── channel_optimization.py
│
├── models/
│   └── restaurant_profit_model.joblib
│
├── outputs/
│   └── reports/
│       ├── model_comparison.csv
│       └── feature_importance.csv
│
├── streamlit_app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shivani1707s/restaurant-profitability-ml
```

### 2. Navigate to the project folder

```bash
cd restaurant-profitability-ml
```

### 3. Create a virtual environment

```bash
python -m venv .pavenv
```

### 4. Activate the environment

**Windows:**

```bash
.pavenv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit dashboard

```bash
streamlit run streamlit_app.py
```

The application will open in your browser.

## Key Business Insights

The analysis focuses on understanding the relationship between restaurant costs, sales volume, and profitability.

The dataset's average cost rates are:

| Metric          | Average |
| --------------- | ------: |
| COGS Rate       |  28.01% |
| OPEX Rate       |  41.17% |
| Commission Rate |  30.03% |



These figures provide an overview of the dataset's cost structure.

The project also examines whether higher channel revenue translates into higher net profit and how commission and delivery costs may affect channel performance.

## Business Recommendations

- Monitor profit margins rather than revenue alone.
- Review third-party delivery commission agreements.
- Evaluate the operational costs of self-delivery.
- Track ingredient and operating expenses.
- Compare profitability across restaurant segments.
- Use scenario analysis before making cost-reduction decisions.

## Project Deliverables

- Exploratory Data Analysis (EDA).
- Feature engineering and data preprocessing.
- Machine learning model development.
- Model evaluation and explainable AI.
- Channel-wise profitability analysis.
- Commission and cost optimization simulator.
- Interactive Streamlit dashboard.
- Research paper and executive summary.

## Limitations

- Results depend on the quality and coverage of the available dataset.
- Model predictions are estimates, not audited financial figures.
- Feature importance does not prove causation.
- What-If simulations depend on assumptions about the underlying cost structure.
- The model is not validated as a future forecasting system.

## Future Enhancements

- Integrate real-time restaurant sales data.
- Add time-series forecasting when suitable historical data is available.
- Develop advanced channel allocation optimization.
- Add restaurant-level benchmarking.
- Integrate automated financial reporting.
- Improve model validation using independent datasets.

## Author

**Shivani S. Sonwane**

Aspiring Data Scientist | Machine Learning | Artificial Intelligence | Python

GitHub: [github.com/shivani1707s](https://github.com/shivani1707s)

Linkedin: [www.linkedin.com/in/shivani-sonwane-1018a038b](https://www.linkedin.com/in/shivani-sonwane-1018a038b)

## Acknowledgement

This project was developed as an end-to-end Data Science and Machine Learning project to explore restaurant profitability, operational costs, and business analytics.

---

⭐ If you find this project interesting, consider giving the repository a star!
