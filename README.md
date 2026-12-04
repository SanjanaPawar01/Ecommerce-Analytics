# 🛒 E-Commerce Customer & Sales Analytics

## 📌 Project Overview

This project focuses on analyzing e-commerce sales transactions to identify sales trends, customer purchasing behavior, product performance, and revenue insights.

The project uses Python, SQL, and Power BI to perform data cleaning, exploratory data analysis, business analysis, and interactive dashboard development.

## 🎯 Project Objectives

- Analyze overall sales performance and revenue trends.
- Identify top-performing and low-performing products.
- Understand customer purchasing behavior.
- Analyze country-wise sales performance.
- Track monthly revenue trends.
- Identify repeat customers and cancellation patterns.
- Develop an interactive Power BI dashboard.

## 🛠️ Tools & Technologies

- **Python:** Pandas, NumPy, Matplotlib, Seaborn
- **SQL:** MySQL
- **Power BI:** Data visualization and interactive dashboards
- **Jupyter Notebook:** Exploratory Data Analysis
- **GitHub:** Project documentation and version control

## 📂 Project Structure

```text
Ecommerce-Analytics/
│
├── Dashboard/
│   ├── Ecommerce_Sales_Dashboard.pbix
│   └── dashboard.PNG
│
├── Dataset/
│   ├── Online_Retail.csv
│   ├── cleaned_sales.csv
│   └── cleaned_transactions.csv
│
├── Python/
│   ├── data_cleaning.py
│   └── eda_analysis.ipynb
│
├── SQL/
│   └── analysis_queries.sql
│
└── README.md
```

## 📊 Dataset Information

The project uses the Online Retail dataset containing 541,909 transaction records and 8 columns.

**Key Features:**
- InvoiceNo
- StockCode
- Description
- Quantity
- InvoiceDate
- UnitPrice
- CustomerID
- Country

The dataset contains information about customer transactions, products, prices, quantities, and geographical sales.

## 🧹 Data Cleaning & Preprocessing

Performed data cleaning using Python:

- Handled missing CustomerID values.
- Removed duplicate records.
- Converted InvoiceDate into datetime format.
- Identified cancelled transactions.
- Removed cancelled and invalid sales transactions from the sales dataset.
- Created a Revenue column using Quantity × UnitPrice.
- Created Year, Month, MonthName, Quarter, and YearMonth columns.
- Exported cleaned datasets for further analysis.

## 🐍 Exploratory Data Analysis (EDA)

Performed exploratory data analysis using Python to understand:

- Total revenue.
- Top 10 and lowest-performing products.
- Top customers by purchase value.
- Country-wise sales performance.
- Monthly revenue trends.
- Average Order Value (AOV).
- Repeat customer analysis.
- Order cancellation analysis.
- Products with declining sales.

## 🗄️ SQL Analysis

Used SQL queries to analyze:

- Total revenue.
- Top and lowest-performing products.
- Top customers.
- Country-wise revenue.
- Monthly sales trends.
- Average Order Value.
- Repeat customers.
- Product revenue contribution.
- Customer purchase frequency.

## 📈 Power BI Dashboard

Developed an interactive Power BI dashboard to visualize business performance and sales insights.

**Dashboard Preview**

![E-Commerce Sales Dashboard](Dashboard/dashboard.PNG)

## 💡 Key Skills Demonstrated

- Data Cleaning and Preprocessing
- Exploratory Data Analysis
- SQL Query Writing
- Data Visualization
- Business Intelligence
- Dashboard Development
- Customer and Sales Analytics

## 👩‍💻 Author

**Sanjana Pawar**

Aspiring Data Analyst | Python | SQL | Power BI | Excel

🔗 GitHub: https://github.com/SanjanaPawar01

---

⭐ If you find this project useful, feel free to explore the repository!
