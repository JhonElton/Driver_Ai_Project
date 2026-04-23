import streamlit as st
import pandas as pd
import cv2
import pytesseract
from PIL import Image
import numpy as np

# Set the Tesseract path
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# --- 1. Page Configuration ---
st.set_page_config(
    page_title="SafeDrive AI | Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- 2. Custom CSS for Styling ---
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #007bff;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. Sidebar Navigation ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2555/2555013.png", width=100)
    st.title("SafeDrive AI")
    st.markdown("---")
    choice = st.radio("Go to:", ["🏠 Project Overview", "📊 Driver Analytics", "🪪 License Verification"])
    st.markdown("---")
    st.info("OJT Project by: Elton")

# --- 4. Logic for Pages ---

if choice == "🏠 Project Overview":
    st.title("🚗 Smart Driver Monitoring & Verification")
    st.markdown("### Elevating Fleet Safety through Data Science")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Module 1-3", value="Telematics", delta="Completed")
    with col2:
        st.metric(label="Module 4", value="NLP Analysis", delta="Completed")
    with col3:
        st.metric(label="Module 6", value="OCR Vision", delta="Completed")

    st.markdown("""
    #### Technical Stack
    - **Backend:** Python (Pandas, NumPy)
    - **Machine Learning:** Scikit-Learn (RandomForest), SHAP
    - **Computer Vision:** OpenCV, Pytesseract
    - **UI:** Streamlit Framework
    """)

elif choice == "📊 Driver Analytics":
    st.title("📊 Driver Performance Dashboard")
    df = pd.read_csv("data/telemetry_samples.csv")

    # Top Row Metrics
    avg_speed = df['speed'].mean()
    total_violations = len(df[df['speed'] > 80])
    
    m1, m2, m3 = st.columns(3)
    m1.metric("Average Speed", f"{avg_speed:.2f} km/h")
    m2.metric("Total Logs", len(df))
    m3.metric("High Speed Alerts", total_violations, delta_color="inverse")

    st.markdown("---")
    
    c1, c2 = st.columns([1, 1])
    with c1:
        st.subheader("📋 Recent Telemetry Logs")
        st.dataframe(df.head(10), use_container_width=True)
    with c2:
        st.subheader("📈 Speed Distribution")
        st.area_chart(df['speed'].head(50))

elif choice == "🪪 License Verification":
    st.title("🔍 OCR Document Verification")
    st.write("Upload a driver's license to verify authenticity using computer vision.")
    
    left_col, right_col = st.columns([1, 1])
    
    with left_col:
        uploaded_file = st.file_uploader("Drop image here...", type=['jpg', 'png', 'jpeg'])
        if uploaded_file:
            img = Image.open(uploaded_file)
            st.image(img, caption="Captured Document", use_column_width=True)

    with right_col:
        st.subheader("Verification Output")
        if uploaded_file:
            if st.button("✨ Start AI Scan"):
                with st.spinner("Processing image..."):
                    opencv_img = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
                    text = pytesseract.image_to_string(opencv_img)
                    
                    st.code(text, language="text")
                    
                    if "L01" in text or "LO1" in text:
                        st.success("✅ **STATUS: VALID**")
                        st.balloons()
                    else:
                        st.error("❌ **STATUS: INVALID FORMAT**")
        else:
            st.warning("Please upload a license image to begin analysis.")