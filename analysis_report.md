# 📊 Sales Data Analysis Report

## 📌 Project Overview
This project analyzes sales data using Python and the pandas library.
The goal is to understand overall sales performance, identify the best-selling product,
and calculate key sales metrics.

---

## 🗂 Dataset Description
- File Name: sales_data.csv
- Total Rows: 100
- Total Columns: 7

### Columns:
- Date: Sales date
- Product: Product name
- Quantity: Units sold
- Price: Price per unit
- Customer_ID: Unique customer identifier
- Region: Sales region
- Total_Sales: Total revenue per transaction

---

## 🔍 Data Exploration
- Checked dataset shape, columns, and data types
- Verified there were no missing or incorrect column names
- Reviewed basic statistics using `describe()`

---

## 🧹 Data Cleaning
- Converted `Total_Sales` column to numeric format
- Handled missing values using mean imputation
- Removed duplicate records
- Converted `Date` column to datetime format

---

## 📈 Sales Analysis & Metrics

### Key Metrics:
- **Total Revenue:** ₹12,365,048.00
- **Best-Selling Product:** Laptop
- **Average Sale Value:** ₹123,650.48

---

## 💡 Key Insights
- Laptops generated the highest total revenue
- Average sales value indicates high-value transactions
- Clean and structured data enabled accurate analysis

---

## 🛠 Tools & Technologies
- Python
- Pandas
- CSV Dataset

---

## 🧪 Testing & Validation
The following validations were performed to ensure correctness:
- Verified dataset was loaded successfully
- Confirmed no missing values in `Total_Sales`
- Ensured duplicate records were removed
- Validated that total revenue is positive
- Confirmed best-selling product exists in dataset

All tests passed successfully, confirming reliable analysis.


## ✅ Conclusion
This analysis demonstrates how pandas can be used to clean, analyze,
and summarize sales data efficiently. The insights derived can help
businesses make better sales and inventory decisions.
