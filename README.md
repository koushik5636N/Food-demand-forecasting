# Food Demand Forecasting App

## Abstract

This project delivers a food demand forecasting application that predicts daily meal demand for restaurants and food service providers. The solution combines time series modeling with machine learning to capture both long-term seasonal patterns and immediate demand drivers. Using historical demand data, the app supports two forecasting approaches: an ARIMA model for trend and seasonality and a Random Forest regressor for feature-based demand prediction. The interface is built with Streamlit so users can load models, enter demand parameters, and compare forecasts quickly. The goal is to help managers reduce waste, improve ordering accuracy, and optimize inventory planning. The app emphasizes interpretability, practical deployment, and a straightforward workflow that bridges model training and application.

## Problem Statement

Forecasting food demand accurately is critical for restaurants and food suppliers. Overestimating demand leads to excess inventory and waste, while underestimating demand causes shortages and lost sales. This project aims to build a forecasting system that predicts future food demand using historical data and machine learning models, enabling better operational planning and cost control.

## Dataset Source

The dataset source is not included in this repository, but the models were trained using historical food demand data in Google Colab. Typical sources for this type of dataset include public food demand forecasting datasets, restaurant sales records, and ordered meal quantities over time.

## Methodology / Workflow

1. Collect and preprocess historical food demand data.
2. Train an ARIMA model to capture trend and seasonality.
3. Train a Random Forest model to learn relationships between demand and input features.
4. Export both models as `arima_model.joblib` and `random_forest_model.joblib`.
5. Build a Streamlit frontend in `app.py` to load models and display predictions.
6. Run the app locally and use the user interface to generate demand forecasts.

## Tools Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- statsmodels (for ARIMA modeling)
- joblib

## Results / Findings

The application demonstrates how two different forecasting methods can be combined to improve demand planning. The ARIMA model captures seasonal demand patterns, while the Random Forest model provides flexible predictions from feature inputs. Together, they offer a useful comparison for operational decision-making, helping reduce food waste and improve order accuracy. The Streamlit app makes it easy to test and deploy the trained models for practical forecasting use.
