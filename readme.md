# 🌾 Crop Yield Prediction System

> Predicting agricultural crop yield using historical weather, pesticide usage, and crop-type data.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-teal)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-red)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Key Insight](#key-insight)
- [Dataset](#dataset)
- [Project Workflow](#project-workflow)
- [Models & Results](#models--results)
- [Feature Importance (SHAP)](#feature-importance-shap)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [Running the App](#running-the-app)
- [API Reference](#api-reference)
- [Future Improvements](#future-improvements)
- [Author](#author)

---

## Overview

This project predicts **crop yield** (measured in hg/ha — hectograms per hectare) for a given country, crop type, and year, based on environmental and agricultural input factors such as rainfall, pesticide usage, and average temperature.

The system is built as a full end-to-end ML pipeline:

**Data cleaning → EDA → statistical validation → feature engineering → model comparison → explainability (SHAP) → deployment (FastAPI + Streamlit)**

---

## Key Insight

During exploratory analysis, a **one-way ANOVA test** was run to check whether categorical features meaningfully separate yield outcomes:

| Feature | F-statistic | p-value | Significant? |
|---|---|---|---|
| **Crop Type (`Item`)** | 4881.45 | ~0.0000 | ✅ Extremely significant |
| **Country (`Area`)** | 48.01 | ~0.0000 | ✅ Significant |

**Finding:** Crop type is by far the dominant driver of yield variance — nearly **100x** more influential than country/region. This suggests that weather and environmental factors affect yield in a *crop-specific* way rather than having a universal effect across all crops. This insight directly shaped the feature engineering and model interpretation in this project.

---

## Dataset

- **Source:** FAO (Food and Agriculture Organization) & World Bank crop yield data, aggregated via Kaggle (`yield_df.csv`)
- **Size:** 28,242 rows × 7 columns (post-cleaning, duplicates removed)
- **Coverage:** Multiple countries, multiple crop types, years 1990–2013

**Columns:**

| Column | Description |
|---|---|
| `Area` | Country/region |
| `Item` | Crop type (e.g., Maize, Rice, Potatoes, Wheat) |
| `Year` | Year of record |
| `hg/ha_yield` | **Target** — yield in hectograms per hectare |
| `average_rain_fall_mm_per_year` | Average annual rainfall (mm) |
| `pesticides_tonnes` | Pesticide usage (tonnes) |
| `avg_temp` | Average temperature (°C) |

---

## Project Workflow

1. **Data Cleaning** — removed junk index column, dropped duplicate rows
2. **Exploratory Data Analysis**
   - Yield distribution histogram
   - Correlation heatmap (numeric features)
   - Boxplots: Yield by Crop Type, Yield by Country
   - One-way ANOVA significance testing on categorical features
3. **Feature Engineering**
   - `rain_temp_ratio` — rainfall relative to temperature
   - `pesticide_per_rain` — pesticide intensity normalized by rainfall
   - `decade` — grouped year buckets to capture long-term farming/technology trends
4. **Preprocessing**
   - `StandardScaler` on numeric features
   - `OneHotEncoder` on categorical features (`Area`, `Item`)
   - Combined via `ColumnTransformer` inside a single `Pipeline`
5. **Model Training** — Random Forest, XGBoost, LightGBM
6. **Evaluation** — RMSE, MAE, R² comparison across all three models
7. **Explainability** — SHAP summary plot on the winning model
8. **Deployment** — FastAPI backend + Streamlit frontend, connected locally via REST API

---

## Models & Results

| Model | RMSE | MAE | R² Score |
|---|---|---|---|
| 🏆 **Random Forest** | **9,914.08** | **4,340.49** | **0.9865** |
| XGBoost | 11,294.23 | 6,306.82 | 0.9824 |
| LightGBM | 16,039.69 | 9,294.26 | 0.9645 |

**Random Forest was selected as the final production model**, achieving the lowest error and highest R² across all three metrics.

> An R² of 0.9865 means the model explains ~98.65% of the variance in crop yield across the test set — a strong result for real-world agricultural data, where published yield-prediction research typically reports R² in the 0.75–0.90 range.

---

## Feature Importance (SHAP)

A SHAP (SHapley Additive exPlanations) summary plot was generated on the Random Forest model to interpret *why* it makes the predictions it does.

**Key findings:**
- One-hot encoded **crop type features** (e.g., `Item_Potatoes`, `Item_Cassava`) dominate the top of the importance ranking — consistent with the ANOVA result
- **Country features** contribute meaningfully but with smaller individual impact
- Numeric features (`avg_temp`, `pesticides_tonnes`, `average_rain_fall_mm_per_year`) show real but secondary influence, and their effect appears to interact with crop type rather than act independently

This explainability step confirms the model isn't a "black box" — its predictions are grounded in patterns that make agronomic sense.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.10+ |
| Data Handling | pandas, NumPy |
| Modeling | scikit-learn (Random Forest), XGBoost, LightGBM |
| Explainability | SHAP |
| Backend API | FastAPI + Uvicorn |
| Frontend | Streamlit (custom CSS theming) |
| Model Serialization | joblib |
| Development Environment | Google Colab (training) + VS Code (deployment) |

---

## Project Structure

```
crop-yield-prediction/
│
├── .streamlit/
│   └── config.toml              # Streamlit theme configuration
│
├── model/
│   ├── crop_yield_model.pkl     # Trained Random Forest model
│   └── preprocessor.pkl         # Fitted ColumnTransformer (scaler + encoder)
│
├── notebook/
│   └── crop_yield_prediction.ipynb   # Full EDA, training, SHAP notebook
│
├── data/
│   └── yield_df.csv             # Source dataset (FAO/World Bank)
│
├── main.py                      # FastAPI backend
├── app.py                       # Streamlit frontend
├── requirements.txt             # Python dependencies
├── .gitignore
└── README.md
```

---

## Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/javeria-zahid/crop-yield-prediction.git
cd crop-yield-prediction
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

---

## Running the App

The app requires **two servers running simultaneously** — the FastAPI backend and the Streamlit frontend.

**Terminal 1 — Start the API:**
```bash
uvicorn main:app --reload --port 8000
```
API docs available at: `http://127.0.0.1:8000/docs`

**Terminal 2 — Start the frontend:**
```bash
streamlit run app.py
```
App opens automatically at: `http://localhost:8501`

---

## API Reference

### `POST /predict`

Predicts crop yield given input conditions.

**Request body:**
```json
{
  "Area": "Pakistan",
  "Item": "Wheat",
  "Year": 2024,
  "average_rain_fall_mm_per_year": 1000.0,
  "pesticides_tonnes": 100.0,
  "avg_temp": 20.0
}
```

**Response:**
```json
{
  "predicted_yield_hg_per_ha": 28453.67
}
```

### `GET /`
Health check endpoint — confirms the API is running.

---


## Future Improvements

- Expand dataset with more recent years (post-2013) for better real-world applicability
- Add confidence intervals around predictions rather than a single point estimate
- Incorporate soil-type and irrigation data if available, to further improve granularity
- Deploy publicly via Streamlit Community Cloud with a hosted FastAPI backend (e.g., Render/Railway)
- Add a batch-prediction mode (CSV upload) for agricultural analysts working with multiple regions at once

---

## Author

**Javeria (Jerry) Zahid**
Computer Software Engineering Graduate — UET Mardan (2022–2026)