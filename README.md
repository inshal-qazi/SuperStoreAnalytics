# Superstore Sales and Profitability Analysis

## Project Overview

This project focuses on analyzing retail sales and profitability using the Sample Superstore dataset. The main objective is to understand business performance, identify trends and unusual changes in sales, investigate factors affecting profitability, and present findings through an interactive dashboard.

Rather than focusing only on visualizations, I approached this project from a business perspective. I explored questions such as why sales increase or decrease, which categories contribute most to revenue, where profitability is weak, and how discounts and high-value orders affect business performance.

The project includes data cleaning, exploratory data analysis (EDA), business performance analysis, an interactive Streamlit dashboard, and an AI-powered chatbot.

## Project Objectives

- Understand overall sales and profit performance.
- Identify monthly sales and profit trends.
- Investigate significant increases and decreases in revenue.
- Compare the performance of product categories and sub-categories.
- Identify products generating high revenue but low or negative profit.
- Examine the relationship between discounts and profitability.
- Analyze order-level revenue and unusually high-value transactions.
- Convert analytical findings into practical business recommendations.

## Data Cleaning and Preparation

Before starting the analysis, I worked on improving the quality and consistency of the dataset.

The main data preparation tasks included:

- Handling missing Sales and Profit values using median imputation based on Category and Sub-Category.
- Investigating missing Ship Mode values and recovering values where the same Order ID provided sufficient information.
- Handling missing Postal Code values using City and State information where possible.
- Standardizing category values and data formats.
- Converting date columns into appropriate datetime formats.
- Investigating duplicate records separately.
- Reviewing data types and checking the dataset for consistency.

The objective was to prepare reliable data for further analysis while keeping the limitations of imputation in mind.

## Exploratory Data Analysis and Business Analysis

### 1. Overall Business Performance

Calculated and examined key performance indicators:

- Total Revenue
- Total Profit
- Total Orders
- Average Order Value (AOV)
- Overall Profit Margin

These metrics provide an overview of the business and help evaluate revenue generation alongside profitability.

### 2. Monthly Sales and Profit Analysis

Analyzed monthly sales and profit trends to identify:

- Revenue growth and decline.
- Months with unusually high or low sales.
- Changes in profit alongside changes in revenue.
- Monthly order volume and average order value.
- Month-over-month performance changes.

I also investigated selected monthly fluctuations at a deeper level rather than relying only on trend charts.

### 3. Category and Sub-Category Analysis

Compared Furniture, Office Supplies, and Technology to understand:

- Revenue contribution by category.
- Profit contribution and profit margins.
- Category-level performance changes.
- Sub-categories generating strong revenue.
- Sub-categories with weak or negative profitability.

### 4. Product Profitability Analysis

Investigated product-level performance to identify:

- Top-performing products by sales.
- Products generating the highest profit.
- Products with negative profit.
- High-revenue products that do not generate sufficient profit.

This analysis helps distinguish products that generate revenue from products that actually contribute to business profitability.

### 5. Discount and Profitability Analysis

Examined discount levels in relation to:

- Sales
- Profit
- Quantity
- Profit Margin

The purpose was to investigate whether higher discounts were associated with weaker profitability and identify discount levels that may require further business attention.

### 6. Order-Level Analysis and Outlier Investigation

Used order-level aggregation and the Interquartile Range (IQR) method to identify unusually high-value transactions.

This helped investigate whether large orders were influencing monthly revenue patterns and average order values.

An important part of this analysis was distinguishing statistical outliers from actual data errors. Unusually high transactions were investigated rather than automatically removed.

## Example of Analytical Findings: 2014

During the investigation of August and September 2014, I identified a significant increase in Technology sales.

- August Technology Sales: $9,209.66
- September Technology Sales: $30,580.97
- Increase: $21,371.31
- Percentage Increase: 232.05%

Further order-level analysis identified seven potential high-value outlier orders in September. Together, these orders represented approximately 81.55% of September Technology revenue.

This indicated that a small number of unusually large transactions accounted for a substantial share of the monthly revenue.

The finding demonstrates why analyzing monthly totals alone is not always sufficient. Investigating individual orders can reveal patterns hidden behind overall business performance.

## Interactive Dashboard

Developed an interactive dashboard using Streamlit to present business performance and analytical findings.

The dashboard includes:

- Executive performance KPIs.
- Sales and profit visualizations.
- Category and product performance.
- Interactive filters.
- Key findings report in downloadable PDF format.

## AI-Powered Business Analysis Chatbot

Integrated a Gemini-powered chatbot into the Streamlit application to make the analysis easier to explore.

The chatbot follows three main paths:

- Data-related questions: Generates SQL queries and retrieves results from DuckDB.
- General business questions: Provides explanations of business and financial concepts.
- Out-of-scope questions: Redirects users toward relevant project topics.

The chatbot uses SQL validation before executing generated queries, helping restrict database access to the intended analytical view.

## Tools and Technologies

- Python
- Pandas and NumPy
- Matplotlib
- SQL
- DuckDB
- Streamlit
- Google Gemini API
- SQLGlot
- Jupyter Notebook
- Git and GitHub

## Project Structure

```text
SuperStoreAnalytics/
|
|-- app/
|   |-- StoreApp.py
|
|-- backend/
|   |-- database.py
|   |-- gemni.py
|   |-- sql_validator.py
|   |-- test.py
|
|-- data/
|   |-- Final_file.csv
|
|-- reports/
|   |-- 2014_Key_Findings.pdf
|
|-- NoteBooks/
|-- requirements.txt
|-- README.md
|-- .gitignore
```

## Running the Project Locally

Clone the repository:

```bash

https://github.com/inshal-qazi/SuperStoreAnalytics.git
```

Move into the project directory:

```bash
cd SuperStoreAnalytics
```

Create and activate a virtual environment, then install dependencies:

```bash
pip install -r requirements.txt
```

Add your Gemini API key to a local `.env` file:

```text
GEMINI_API_KEY=YOUR_API_KEY
```

Run the Streamlit application:

```bash
python -m streamlit run app/StoreApp.py
```

## Project Status

The interactive dashboard, AI chatbot, data preparation workflow, and 2014 findings report have been developed.

The broader analysis covers the 2014–2017 dataset, with further yearly investigations and comparative analysis planned as the project progresses.

## Final Note

This project represents my practical approach to data analytics: cleaning data, exploring business performance, investigating unusual patterns, validating findings, and communicating results in a way that can support better business decisions.