# Food Demand Forecasting App

This is a simple Streamlit frontend for your **random_forest_model.joblib** and **arima_model.joblib** trained in Google Colab.

## Files
- `app.py` – Streamlit web app.
- `requirements.txt` – Python dependencies.
- `random_forest_model.joblib` – copy from your Colab output.
- `arima_model.joblib` – copy from your Colab output.

## How to run in VS Code
1. Copy `random_forest_model.joblib` and `arima_model.joblib` into this folder.
2. Create and activate a virtual environment (optional but recommended).
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   streamlit run app.py
   ```
5. Open the URL that Streamlit prints in the VS Code terminal (usually http://localhost:8501).
