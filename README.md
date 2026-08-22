# 📊 Unemployment Analysis with Python

A Python-based data analysis project that explores **unemployment rate data** through data cleaning, statistical analysis, visualization, trend analysis, seasonal patterns, and COVID-19 impact analysis.

## 🎯 Project Objective

The objective of this project is to analyze unemployment rate data and identify important patterns and trends that can provide useful insights into economic and social conditions.

This project focuses on:

* Unemployment rate analysis
* Data cleaning
* Exploratory data analysis
* Data visualization
* COVID-19 impact analysis
* Seasonal/monthly trends
* Regional analysis when available
* Key findings and insights

## 🛠️ Technologies Used

* **Python**
* **Pandas**
* **NumPy**
* **Matplotlib**
* **Streamlit**

## 📋 Features

### 🧹 Data Cleaning

The application performs:

* Column-name standardization
* Missing-value handling
* Duplicate removal
* Numeric conversion of unemployment rates
* Date conversion
* Data sorting

### 📈 Statistical Analysis

The application calculates:

* Average unemployment rate
* Minimum unemployment rate
* Maximum unemployment rate
* Median unemployment rate
* Standard deviation
* Statistical summary

### 📉 Trend Analysis

The project visualizes unemployment rates over time to identify increases, decreases, and major changes in unemployment.

### 🦠 COVID-19 Impact

The project analyzes unemployment during the COVID-19 period and compares:

* Pre-COVID period
* COVID-19 period
* Post-COVID period

### 🌦️ Seasonal Analysis

Monthly unemployment averages are analyzed to identify possible seasonal patterns.

### 🗺️ Regional Analysis

If the dataset contains a state, region, or area column, the application calculates and visualizes average unemployment by region.

### 💡 Key Insights

The application automatically identifies important findings such as:

* Average unemployment
* Highest unemployment
* Lowest unemployment
* Dates associated with highest and lowest values
* COVID-19 unemployment levels
* Seasonal patterns

## 📂 Project Structure

```text
unemployment-analysis-python/
│
├── unemployment_analysis.py
├── requirements.txt
└── README.md
```

## 📊 Dataset

The application is designed to work with a CSV dataset containing unemployment information.

A typical dataset should contain columns similar to:

```text
date
unemployment_rate
region
```

The application automatically detects common variations of these column names.

> **Note:** The `iris_predictions.csv` file from the previous Iris classification project is not an unemployment dataset and should not be used for this project.

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/unemployment-analysis-python.git
```

Open the project folder:

```bash
cd unemployment-analysis-python
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Streamlit Application

Run:

```bash
streamlit run unemployment_analysis.py
```

The application will open in your browser.

## 📤 Upload Dataset

After opening the application:

1. Open the Streamlit application.
2. Go to the sidebar.
3. Click **Upload Unemployment CSV**.
4. Select the unemployment dataset.
5. The application will automatically clean and analyze the data.
6. Explore the statistics, charts, COVID-19 analysis, and insights.

## 📦 Requirements

Create a `requirements.txt` file containing:

```text
streamlit
pandas
numpy
matplotlib
```

## 📊 Analysis Workflow

```text
CSV Dataset
     ↓
Data Loading
     ↓
Data Cleaning
     ↓
Missing Value Analysis
     ↓
Duplicate Removal
     ↓
Statistical Analysis
     ↓
Trend Analysis
     ↓
COVID-19 Analysis
     ↓
Seasonal Analysis
     ↓
Regional Analysis
     ↓
Visualization
     ↓
Key Insights
```

## 🎓 Task Requirements Covered

* ✅ Analyze unemployment rate data
* ✅ Use Python for data cleaning
* ✅ Explore unemployment trends
* ✅ Visualize unemployment data
* ✅ Investigate COVID-19 impact
* ✅ Identify seasonal patterns
* ✅ Identify key trends
* ✅ Present useful economic and social insights

## 🚀 Project Output

The Streamlit dashboard provides an interactive interface for exploring unemployment data and downloading the cleaned dataset.

## 👨‍💻 Project

**Unemployment Analysis with Python**

Built using Python, Pandas, NumPy, Matplotlib, and Streamlit.

## 📥 Dataset

<a href="./Unemployment%20in%20India.csv" download>
  <img src="https://img.shields.io/badge/Download-Unemployment%20Dataset-blue?style=for-the-badge&logo=github" alt="Download Dataset">
</a>

## 🚀 Live Demo

[![Open Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://unemployment-analysis-python-ae53mjssqwswr7zap9rpbq.streamlit.app/)
