import numpy as np
import joblib
import streamlit as st

st.set_page_config(page_title="Food Demand Forecasting", page_icon="🍽️", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(circle at top left, rgba(0, 180, 140, 0.18), transparent 28%),
        radial-gradient(circle at top right, rgba(59, 130, 246, 0.16), transparent 24%),
        linear-gradient(180deg, #0b1020 0%, #111827 100%);
}

[data-testid="stHeader"] {
    background: rgba(0,0,0,0);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827 0%, #0f172a 100%);
    border-right: 1px solid rgba(255,255,255,0.08);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

.hero-card {
    padding: 28px 30px;
    border-radius: 24px;
    background: linear-gradient(135deg, rgba(15,23,42,0.82), rgba(17,24,39,0.75));
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0 20px 60px rgba(0,0,0,0.28);
    backdrop-filter: blur(12px);
    margin-bottom: 18px;
}

.hero-badge {
    display: inline-block;
    padding: 6px 12px;
    border-radius: 999px;
    background: rgba(16,185,129,0.14);
    color: #86efac;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 0.3px;
    margin-bottom: 14px;
}

.hero-title {
    font-size: 3rem;
    font-weight: 800;
    line-height: 1.05;
    color: #f9fafb;
    margin: 0 0 12px 0;
}

.hero-subtitle {
    font-size: 1.05rem;
    color: #cbd5e1;
    margin: 0;
}

.mini-card {
    padding: 18px 20px;
    border-radius: 20px;
    background: rgba(15,23,42,0.72);
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    min-height: 120px;
}

.card-label {
    color: #93c5fd;
    font-size: 0.9rem;
    font-weight: 600;
    margin-bottom: 10px;
}

.card-value {
    color: white;
    font-size: 1.9rem;
    font-weight: 800;
    margin-bottom: 8px;
}

.card-note {
    color: #cbd5e1;
    font-size: 0.92rem;
}

.section-title {
    color: #f8fafc;
    font-size: 1.7rem;
    font-weight: 800;
    margin-top: 12px;
    margin-bottom: 6px;
}

.section-text {
    color: #cbd5e1;
    margin-bottom: 14px;
}

.glass-box {
    padding: 22px;
    border-radius: 22px;
    background: rgba(15,23,42,0.68);
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0 16px 40px rgba(0,0,0,0.22);
}

[data-testid="stForm"] {
    background: rgba(15,23,42,0.55);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 22px;
    padding: 18px 18px 10px 18px;
}

div[data-testid="stMetric"] {
    background: rgba(15,23,42,0.72);
    border: 1px solid rgba(255,255,255,0.08);
    padding: 16px;
    border-radius: 18px;
}

.stButton > button, div[data-testid="stFormSubmitButton"] > button {
    width: 100%;
    border-radius: 14px;
    border: none;
    background: linear-gradient(90deg, #10b981 0%, #06b6d4 100%);
    color: white;
    font-weight: 700;
    padding: 0.7rem 1rem;
    box-shadow: 0 10px 24px rgba(16,185,129,0.25);
}

.stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {
    filter: brightness(1.05);
}

[data-testid="stNumberInput"] input {
    border-radius: 14px !important;
}

.footer-note {
    color: #94a3b8;
    font-size: 0.9rem;
    text-align: center;
    margin-top: 24px;
}
</style>
""", unsafe_allow_html=True)

rf_model = joblib.load("random_forest_model.joblib")
arima_model = joblib.load("arima_model.joblib")

st.sidebar.markdown("## Control Panel")
model_choice = st.sidebar.selectbox("Choose Model", ["Random Forest", "ARIMA"])
st.sidebar.markdown("---")
st.sidebar.caption("Smart restaurant demand demo with styled forecasting interface.")

st.markdown("""
<div class="hero-card">
    <div class="hero-badge">Supply Chain Analytics | SDG 12</div>
    <div class="hero-title">Food Demand Forecasting</div>
    <p class="hero-subtitle">An interactive forecasting dashboard for predicting restaurant food demand using trained Random Forest and ARIMA models.</p>
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("""
    <div class="mini-card">
        <div class="card-label">Project Focus</div>
        <div class="card-value">Demand</div>
        <div class="card-note">Predict next-week order volume from historical weekly demand patterns.</div>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown("""
    <div class="mini-card">
        <div class="card-label">Business Goal</div>
        <div class="card-value">Less Waste</div>
        <div class="card-note">Support smarter planning, reduced overproduction, and better inventory decisions.</div>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown("""
    <div class="mini-card">
        <div class="card-label">Models Used</div>
        <div class="card-value">RF + ARIMA</div>
        <div class="card-note">Machine learning and time-series forecasting together for comparison and insight.</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="section-title">Forecast Workspace</div>', unsafe_allow_html=True)
st.markdown('<div class="section-text">Use the panel below to generate predictions and observe how historical food demand influences future weekly demand.</div>', unsafe_allow_html=True)

if model_choice == "Random Forest":
    left, right = st.columns([1.2, 0.8])

    with left:
        st.markdown('<div class="glass-box">', unsafe_allow_html=True)
        st.markdown("### Random Forest Prediction")
        st.info(
            "Scaled view enabled: you can enter any 3-digit value from 101 to 999 here. Internally, the model converts them back to the original training scale before prediction."
        )

        with st.form("rf_form"):
            lag_1 = st.number_input("Week t-1 demand (most recent)", min_value=0.0, value=500.0, step=1.0)
            lag_2 = st.number_input("Week t-2 demand", min_value=0.0, value=450.0, step=1.0)
            lag_3 = st.number_input("Week t-3 demand", min_value=0.0, value=400.0, step=1.0)
            lag_4 = st.number_input("Week t-4 demand", min_value=0.0, value=350.0, step=1.0)
            submitted = st.form_submit_button("Predict Next Week Demand")

        if submitted:
            X_input = np.array([[lag_1, lag_2, lag_3, lag_4]], dtype=float) * 1000
            prediction = rf_model.predict(X_input)[0]
            display_prediction = prediction / 1000
            st.success(f"Predicted next week demand: {display_prediction:.2f} units")
        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        avg_input = (500 + 450 + 400 + 350) / 4
        st.metric("Current Mode", "Random Forest")
        st.metric("Scaled Input Range", "101-999")
        st.metric("Demo Average Input", f"{avg_input:.1f}")

        st.markdown("""
        <div class="mini-card" style="margin-top:12px;">
            <div class="card-label">How it Works</div>
            <div class="card-note">This model reads the previous four weeks of demand, maps them to learned historical patterns, and estimates the next week's likely demand.</div>
        </div>
        """, unsafe_allow_html=True)

elif model_choice == "ARIMA":
    left, right = st.columns([1.2, 0.8])

    with left:
        st.markdown('<div class="glass-box">', unsafe_allow_html=True)
        st.markdown("### ARIMA Forecast")
        st.info("ARIMA uses time-series patterns from the original training scale to forecast future weeks.")

        with st.form("arima_form"):
            steps = st.slider("Select number of future weeks", min_value=1, max_value=12, value=4)
            forecast_btn = st.form_submit_button("Run ARIMA Forecast")

        if forecast_btn:
            forecast = arima_model.forecast(steps=steps)
            st.markdown("#### Forecasted Demand")
            for i, val in enumerate(forecast, start=1):
                st.write(f"Week +{i}: {val:.0f} orders")
        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.metric("Current Mode", "ARIMA")
        st.metric("Forecast Window", "1-12 weeks")
        st.metric("Output Scale", "Original")
        st.markdown("""
        <div class="mini-card" style="margin-top:12px;">
            <div class="card-label">How it Works</div>
            <div class="card-note">ARIMA captures trend and temporal structure in the weekly demand series and projects those patterns into future time periods.</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown('<div class="footer-note">Built for a Data Science mini project on restaurant demand forecasting and wastage reduction.</div>', unsafe_allow_html=True)