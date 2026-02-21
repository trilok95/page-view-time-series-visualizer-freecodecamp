# 📈 Page View Time Series Visualizer

A Python data visualization project that analyzes daily page view trends on the freeCodeCamp forum using time-series visualizations.

This project is part of the **freeCodeCamp Data Analysis with Python certification** and demonstrates data cleaning, transformation, and visualization using Pandas, Matplotlib, and Seaborn.

---

## 🚀 Features

- 📊 Line chart showing daily page views over time  
- 📊 Monthly average bar chart grouped by year  
- 📊 Box plots for:
  - Year-wise trends
  - Month-wise seasonality  
- 🧹 Data cleaning using quantile filtering  
- 📈 Time-series analysis and visualization

---

## 📂 Dataset

The dataset contains daily page view counts for the freeCodeCamp forum:

- 📅 Date range: **May 2016 – December 2019**  
- Columns:
  - `date` — Date of page views  
  - `value` — Number of page views  

---

## 🛠️ Tech Stack

- Python 🐍  
- Pandas  
- Matplotlib  
- Seaborn  

---

## 📊 Visualizations

### 1️⃣ Line Plot
Shows overall daily page view trends over time.

**Insights:**
- Identifies long-term growth patterns  
- Detects spikes and anomalies  

---

### 2️⃣ Bar Plot
Displays average monthly page views grouped by year.

**Insights:**
- Year-over-year growth  
- Seasonal patterns  

---

### 3️⃣ Box Plots
Two box plots are generated:

- **Year-wise Box Plot:** Distribution of page views per year  
- **Month-wise Box Plot:** Seasonal variation across months  

---

## 🧹 Data Cleaning

To remove outliers, the dataset is filtered by removing the top and bottom 2.5% of values using quantiles.

This ensures:
- Better visualization clarity  
- Reduced impact of extreme values  

---

### Project Structure
```
├── fcc-forum-pageviews.csv
├── time_series_visualizer.py
├── test_module.py
├── line_plot.png
├── bar_plot.png
└── box_plot.png
```
## ▶️ How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/trilok95/page-view-time-series-visualizer-freecodecamp.git
cd page-view-time-series-visualizer-freecodecamp
