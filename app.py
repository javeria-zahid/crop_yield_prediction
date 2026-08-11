import streamlit as st
import requests

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Crop Yield Predictor",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&family=Inter:wght@400;500;600&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    .stApp { background: #F7F9FC; }
    header[data-testid="stHeader"] { background: #F7F9FC; }

    .hero {
        background: linear-gradient(135deg, #1B4332 0%, #2D6A4F 55%, #40916C 100%);
        padding: 2.6rem 2rem;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(27, 67, 50, 0.25);
    }
    .hero h1 { font-family: 'Poppins', sans-serif; font-size: 2.5rem; font-weight: 800; margin-bottom: 0.4rem; }
    .hero p { font-size: 1.05rem; opacity: 0.9; }

    .section-title {
        font-family: 'Poppins', sans-serif;
        font-size: 1.15rem;
        font-weight: 600;
        color: #1B4332;
        margin-bottom: 0.8rem;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: #FFFFFF !important;
        border-radius: 16px !important;
        border: 1px solid #E2E8F0 !important;
        box-shadow: 0 4px 16px rgba(15, 23, 42, 0.06);
        padding: 0.6rem;
    }

    .stTextInput input, .stNumberInput input, .stSelectbox div[data-baseweb="select"] {
        border-radius: 10px !important;
    }

    .stButton>button {
        background: linear-gradient(135deg, #2D6A4F, #40916C);
        color: white;
        font-weight: 700;
        font-size: 1.05rem;
        padding: 0.75rem 2rem;
        border-radius: 12px;
        border: none;
        width: 100%;
        transition: all 0.2s ease;
        box-shadow: 0 4px 14px rgba(45, 106, 79, 0.35);
    }
    .stButton>button:hover { transform: translateY(-2px); box-shadow: 0 8px 22px rgba(45, 106, 79, 0.45); }

    .result-card {
        background: linear-gradient(135deg, #1B4332, #2D6A4F);
        padding: 2.2rem;
        border-radius: 20px;
        text-align: center;
        border: 1px solid #40916C;
        margin-top: 1.5rem;
        box-shadow: 0 10px 28px rgba(27, 67, 50, 0.3);
    }
    .result-value { font-family: 'Poppins', sans-serif; font-size: 2.7rem; font-weight: 800; color: #95D5B2; }
    .result-label { font-size: 0.9rem; color: #B7E4C7; font-weight: 600; text-transform: uppercase; letter-spacing: 1.5px; }

    .badge {
        display: inline-block;
        background: rgba(149, 213, 178, 0.12);
        color: #2D6A4F;
        border: 1px solid rgba(64, 145, 108, 0.3);
        padding: 0.35rem 0.9rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        margin: 0.25rem;
    }

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #16352A, #1B4332);
    }
    section[data-testid="stSidebar"] * { color: #F1F5F9 !important; }
    section[data-testid="stSidebar"] hr { border-color: rgba(241,245,249,0.15); }

    div[data-testid="stMetric"] {
        background: rgba(149, 213, 178, 0.08);
        border-radius: 10px;
        padding: 0.6rem 0.4rem;
        border: 1px solid rgba(149, 213, 178, 0.15);
    }
    div[data-testid="stMetricValue"] { color: #95D5B2 !important; font-size: 1.4rem !important; overflow: visible !important; }
    div[data-testid="stMetricLabel"] { font-size: 0.75rem !important; }
</style>
""", unsafe_allow_html=True)
# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("### 🌾 About This App")
    st.write("This tool predicts **crop yield** (hg/ha) using a Random Forest model trained on real FAO/World Bank agricultural data.")
    st.markdown("---")
    st.markdown("### 📊 Model Performance")
    col_a, col_b = st.columns(2)
    col_a.metric("R² Score", "0.9865")
    col_b.metric("MAE", "4,340")
    st.markdown("---")
    st.markdown("### 🔑 Key Insight")
    st.write("Crop type is the strongest driver of yield — far more than weather alone.")
    st.markdown("---")
    st.caption("Built with FastAPI + Streamlit + scikit-learn")

# ---------- HERO ----------
st.markdown("""
<div class="hero">
    <h1>🌾 Crop Yield Prediction System</h1>
    <p>Estimate agricultural yield using crop type, region, and environmental conditions</p>
</div>
""", unsafe_allow_html=True)

# ---------- INPUT FORM ----------
col1, col2 = st.columns(2, gap="large")

with col1:
    with st.container(border=True):
        st.markdown('<div class="section-title">📍 Location & Crop</div>', unsafe_allow_html=True)
        area = st.text_input("Country / Area", "Pakistan")
        item = st.selectbox("Crop Type", [
            "Maize", "Potatoes", "Rice, paddy", "Wheat", "Soybeans", "Sorghum",
            "Cassava", "Sweet potatoes", "Plantains and others", "Yams"
        ])
        year = st.slider("Year", min_value=1990, max_value=2030, value=2024)

with col2:
    with st.container(border=True):
        st.markdown('<div class="section-title">🌦️ Environmental Factors</div>', unsafe_allow_html=True)
        rainfall = st.number_input("Avg Rainfall (mm/year)", min_value=0.0, value=1000.0, step=50.0)
        pesticides = st.number_input("Pesticides Used (tonnes)", min_value=0.0, value=100.0, step=10.0)
        temp = st.slider("Avg Temperature (°C)", min_value=-10.0, max_value=45.0, value=20.0)

st.write("")  # spacing
predict_clicked = st.button("🔍 Predict Crop Yield")

# ---------- RESULT ----------
if predict_clicked:
    payload = {
        "Area": area, "Item": item, "Year": int(year),
        "average_rain_fall_mm_per_year": rainfall,
        "pesticides_tonnes": pesticides, "avg_temp": temp
    }
    try:
        with st.spinner("Analyzing conditions and predicting yield..."):
            response = requests.post("http://127.0.0.1:8000/predict", json=payload)

        if response.status_code == 200:
            result = response.json()
            yield_value = result['predicted_yield_hg_per_ha']
            tonnes_per_ha = yield_value / 10000

            st.markdown(f"""
            <div class="result-card">
                <div class="result-label">Predicted Yield</div>
                <div class="result-value">{yield_value:,.0f} hg/ha</div>
                <div style="margin-top:0.5rem;">
                    <span class="badge">≈ {tonnes_per_ha:.2f} tonnes/ha</span>
                    <span class="badge">{item}</span>
                    <span class="badge">{area}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.error(f"Prediction failed: {response.text}")
    except requests.exceptions.ConnectionError:
        st.error("⚠️ Cannot connect to API. Make sure the FastAPI server is running (`uvicorn main:app --reload --port 8000`).")

# ---------- FOOTER ----------
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:#888; font-size:0.85rem;'>Crop Yield Prediction System · AlgoHub ML Internship Week 7 · Built by Javeria Zahid</p>",
    unsafe_allow_html=True
)