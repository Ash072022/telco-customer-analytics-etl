# Telco Customer Analytics – ETL Pipeline

**Project status:** In Progress

## Overview

This project focuses on building an ETL (Extract, Transform, Load) pipeline using the IBM Telco Customer Churn dataset. The pipeline processes customer data using Python and Pandas, performs data cleaning and validation, and loads the data into a MySQL database for further analysis.

The project is intended to demonstrate practical data engineering skills, including data extraction, transformation, database integration and exploratory data analysis.

## Technologies Used

- **Python** – ETL development and data processing
- **Pandas and NumPy** – Data exploration and transformation
- **MySQL** – Relational database and data storage
- **SQLAlchemy and PyMySQL** – Python-to-MySQL connectivity
- **Jupyter Notebook** – Data exploration and analysis
- **DBeaver** – Database management and SQL queries
- **Matplotlib and Seaborn** – Data visualisation

## Dataset

The project uses the IBM Telco Customer Churn sample dataset, containing 7,043 customer records and 21 columns.

The dataset includes customer demographics, subscribed services, contract details, monthly charges, total charges and churn status.

## Work Completed

### 1. Data Extraction and Exploration
- Loaded the customer dataset into Pandas.
- Examined the dataset structure, column names, data types and statistical summaries.
- Explored numerical and categorical variables.

### 2. Data Quality Assessment and Cleaning
- Checked for missing values, blank values and duplicate records.
- Identified 11 whitespace-only values in the `TotalCharges` column.
- Investigated the affected records and found that they had zero customer tenure.
- Converted `TotalCharges` to a numeric data type and replaced the identified missing values with zero.
- Reviewed numerical ranges and categorical values for potential inconsistencies.

### 3. ETL Pipeline and MySQL Integration
- Established a connection between Python and MySQL using SQLAlchemy and PyMySQL.
- Created separate raw staging and cleaned customer tables.
- Loaded the original dataset into the staging table.
- Applied data transformations and validation before loading the cleaned data into the final customer table.
- Verified the loaded records in MySQL using DBeaver.

### 4. Initial Exploratory Data Analysis
- Examined the distribution of customers by churn status.
- Created a bar chart to compare customers who remained with the company against those who left.

## Planned Enhancements

- Extend exploratory data analysis using categorical and numerical visualisations.
- Encode categorical variables for further statistical analysis.
- Explore relationships between customer attributes and churn.
- Develop SQL queries to generate customer analytics insights.
- Document key findings and business recommendations.

## Project Structure

```text
Telco-Customer-Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── 01_telco_customer_analysis.ipynb
│
├── src/
│   ├── database.py
│   └── etl_pipeline.py
│
├── sql/
│
├── requirements.txt
├── README.md
├── .gitignore
└── notes.txt
```

## Current Status

The initial data exploration, data quality assessment, cleaning process and MySQL ETL integration have been completed. Exploratory analysis is underway, with additional analysis and visualisations planned.
