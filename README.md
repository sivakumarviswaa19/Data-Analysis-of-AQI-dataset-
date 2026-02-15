# 🇮🇳 India City AQI Analysis (2015–2023)

## 📌 Project Overview

This project analyzes air pollution trends across major Indian cities using an AQI dataset from 2015–2023.

The goal of this analysis is to:

- Identify the pollutant most strongly associated with AQI
- Analyze pollution trends over time
- Compare pollution levels across cities
- Identify the most and least polluted cities

---

## 📊 Dataset

- Source: Kaggle
- Contains:
  - Date
  - City
  - AQI
  - PM2.5
  - PM10
  - NO2
  - SO2
  - CO
  - O3

---

## 🧹 Data Processing Steps

1. Loaded dataset using pandas
2. Computed correlation matrix for numeric columns
3. Identified pollutant with strongest correlation to AQI
4. Converted `date` column to datetime format
5. Extracted:
   - Year
   - Month
6. Grouped data by city to compute average AQI

---

## 🔍 Key Analysis Performed

### 1️⃣ Correlation Analysis

- Computed correlation matrix
- Identified pollutant most strongly correlated with AQI
- Visualized AQI vs highest-correlated pollutant using scatter plot

### 2️⃣ Time-Based Analysis

- Extracted Year and Month from date
- Analyzed AQI trends across years

### 3️⃣ City-Based Analysis

- Computed average AQI per city
- Identified:
  - Top 5 most polluted cities
  - Top 5 cleanest cities
- Visualized results using bar charts

---

## 📈 Sample Insights

- PM2.5 shows the strongest correlation with AQI.
- Certain cities consistently show higher average AQI.
- Pollution trends vary across years and cities.

---

## 🛠️ Technologies Used

- Python
- Pandas
- Matplotlib

---

## 🚀 How to Run

```bash
pip install pandas matplotlib numpy
python main.py

