🛒 Cart2Insights

E-Commerce Business Intelligence & Analytics Dashboard

Turning E-Commerce Data into Business Decisions

📌 Project Overview

Cart2Insights is an end-to-end E-Commerce Data Analytics and Business Intelligence project built using the Brazilian Olist E-Commerce dataset.

The project explores customer behaviour, sales performance, product trends, seller performance, delivery efficiency and customer satisfaction.

It combines Python, Pandas, SQL, statistical analysis and Streamlit to transform raw e-commerce data into meaningful business insights through an interactive dashboard.

🎯 Project Objectives

- Analyze overall e-commerce sales and revenue.
- Understand customer purchasing behaviour.
- Identify top-performing products, categories and sellers.
- Evaluate delivery performance.
- Analyze customer reviews and satisfaction.
- Identify business trends and opportunities.
- Present insights through an interactive dashboard.

🛠️ Technologies Used

Technology| Purpose
Python| Data analysis and processing
Pandas| Data cleaning and manipulation
MySQL| Database management and SQL analysis
SQL| Business data analysis
Streamlit| Interactive dashboard
Plotly| Interactive visualizations
Jupyter Notebook| Exploratory and statistical analysis
VS Code| Development environment

📊 Project Workflow

1. Data Understanding
2. Data Quality Analysis
3. Data Cleaning and Preprocessing
4. SQL Business Analysis
5. Feature Engineering
6. Exploratory Data Analysis (EDA)
7. Statistical Analysis
8. Interactive Dashboard Development

📈 Key Business Insights

The analysis identified several important findings:

- Total Revenue: R$15,843,553.24
- Total Orders: 98,666
- Unique Customers: 96,096
- Total Sellers: 3,095
- Average Order Value: R$160.58
- Average Review Score: 4.09 / 5

Customer Behaviour

- Approximately 96.88% of customers made only one purchase.
- Approximately 3.12% were repeat customers.

Delivery Performance

- 6,535 late deliveries were identified.
- Average late delivery duration was approximately 33.91 days.
- Late deliveries received considerably lower average review scores than early deliveries.

These findings highlight opportunities for customer retention and delivery improvements.

📉 Statistical Analysis

Statistical methods were used to investigate relationships between business variables.

- Welch's t-test
- Mann–Whitney U test
- Welch's ANOVA

The analysis focused on delivery performance, customer review scores and differences in order values across product categories.

🖥️ Interactive Dashboard Features

The Streamlit dashboard includes:

- Business Overview and KPI cards
- Sales Analysis
- Customer Analysis
- Seller & Product Analysis
- Delivery Analysis
- Customer Experience
- Business Insights & Recommendations

Interactive Filters

Users can filter dashboard results by:

- Month
- Product Category
- Customer Type
- Delivery Status
- Review Score

The dashboard automatically updates its KPIs, charts and business insights based on the selected filters.

It also includes a MySQL password-based connection interface.

📂 Project Structure

Cart2Insights/
│
├── Streamlit/
│   └── app.py
│
├── NoteBooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_quality_analysis.ipynb
│   ├── 03_data_cleaning.ipynb
│   ├── 04_sql_analysis.ipynb
│   ├── 05_feature_engineering.ipynb
│   ├── 06_EDA.ipynb
│   └── 07_statistical_analysis.ipynb
│
├── images/
│   └── Carts2Insights_ER_Diagram.png
│
├── Old codes/
├── Data/              (excluded from GitHub)
├── venv/              (excluded from GitHub)
├── requirements.txt
├── .gitignore
└── README.md

## 📸 Dashboard Screenshots

### 1. Business Overview
![Dashboard Overview](images/01_dashboard_overview.png)

### 2. Sales Analysis
![Sales Analysis](images/02_sales_analysis.png)

### 3. Customer Analysis
![Customer Analysis](images/03_customer_analysis.png)

### 4. Seller & Product Analysis
![Seller and Product Analysis](images/04_seller_product_analysis.png)

### 5. Delivery Analysis
![Delivery Analysis](images/05_delivery_analysis.png)

### 6. Business Insights
![Business Insights](images/06_business_insights.png)


⚙️ Installation & Setup

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL
cd Cart2Insights

2. Create and activate a virtual environment

python3 -m venv .venv
source .venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

4. Configure MySQL

- Install and start MySQL.
- Create the database named "cart2insights".
- Import the required cleaned and processed datasets into the database.
- Configure your local MySQL connection.

5. Run the dashboard

streamlit run streamlit/app.py

The dashboard will open in your browser.

📁 Dataset

This project uses the Brazilian E-Commerce Public Dataset by Olist.

The dataset contains information about orders, customers, sellers, products, payments, reviews and geolocation.

🚀 Future Improvements

- Advanced dashboard animations.
- Additional business intelligence metrics.
- Enhanced customer segmentation.
- Improved predictive analytics.
- Dashboard deployment.

👨‍💻 Author

Ronaldo Lazaro

Data Analytics | Python | SQL | Business Intelligence

---

Cart2Insights — Turning Data into Business Decisions.