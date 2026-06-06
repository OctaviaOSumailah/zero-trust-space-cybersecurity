
import streamlit as st
import random
import pandas as pd
from zta import authenticate
from ai_detection import detect_anomaly
from risk_engine import calculate_risk

st.set_page_config(page_title="Unified Space Cybersecurity System", layout="wide")

st.title("🚀 Unified Zero-Trust Space Cybersecurity System")

# entity selection (simulates authentication input)
entity = st.selectbox("Select Entity", ["ground_station", "satellite", "unknown"])

# simulate telemetry
if "data" not in st.session_state:
    st.session_state.data = [random.randint(10,60) for _ in range(10)]

if st.button("Generate New Telemetry"):
    st.session_state.data = [random.randint(10,60) for _ in range(10)]

data = st.session_state.data

# zero trust authentication
is_auth = authenticate(entity)

st.subheader("🔐 Zero-Trust Authentication")
if is_auth:
    st.success(f"{entity} authenticated")
else:
    st.error(f"{entity} NOT authenticated")

# process only if authenticated
results = []
if is_auth:
    for value in data:
        anomaly = detect_anomaly(value)
        risk = calculate_risk(anomaly)
        results.append((value, anomaly, risk))

    df = pd.DataFrame(results, columns=["Telemetry", "Anomaly", "Risk"])

    st.subheader("📊 Telemetry Data")
    st.dataframe(df)

    st.subheader("📈 Telemetry Chart")
    st.line_chart(df["Telemetry"])

    st.subheader("🚨 Risk Summary")
    high = df["Risk"].value_counts().get("HIGH", 0)
    low = df["Risk"].value_counts().get("LOW", 0)

    col1, col2 = st.columns(2)
    col1.metric("High Risk Events", high)
    col2.metric("Low Risk Events", low)
else:
    st.warning("System locked due to failed authentication")

