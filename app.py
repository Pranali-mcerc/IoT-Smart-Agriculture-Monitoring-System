import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Smart Agriculture Monitoring System",
    page_icon="🌱",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>
.main-title {
    font-size: 35px;
    font-weight: bold;
    color: #4CAF50;
}
.subtitle {
    color: #999999;
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown(
    '<div class="main-title">🌱 Smart Agriculture Monitoring System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Intelligent Environmental Monitoring & Automated Irrigation</div>',
    unsafe_allow_html=True
)

st.divider()

# SIDEBAR
st.sidebar.title("⚙️ Farm Control Center")

threshold = st.sidebar.slider(
    "Soil Moisture Threshold (%)",
    0, 100, 30
)

auto_mode = st.sidebar.toggle(
    "Automatic Irrigation",
    value=True
)

# SENSOR SIMULATION
soil = int(np.random.randint(15, 85))
temperature = round(np.random.uniform(20, 40), 1)
humidity = round(np.random.uniform(35, 90), 1)
light = int(np.random.randint(200, 1000))

# PUMP CONTROL
if "pump" not in st.session_state:
    st.session_state.pump = False

if auto_mode:
    st.session_state.pump = soil < threshold

else:
    st.sidebar.subheader("Manual Pump Control")

    if st.sidebar.button("🚿 Turn Pump ON"):
        st.session_state.pump = True

    if st.sidebar.button("⛔ Turn Pump OFF"):
        st.session_state.pump = False

pump = st.session_state.pump

# SENSOR METRICS
st.subheader("📊 Real-Time Environmental Monitoring")

c1, c2, c3, c4 = st.columns(4)

c1.metric("🌱 Soil Moisture", f"{soil}%")
c2.metric("🌡️ Temperature", f"{temperature} °C")
c3.metric("💧 Humidity", f"{humidity}%")
c4.metric("☀️ Light Intensity", f"{light} lux")

st.divider()

# IRRIGATION STATUS
st.subheader("🚿 Irrigation Management")

col1, col2 = st.columns(2)

with col1:
    if pump:
        st.success("🟢 WATER PUMP: ON")
    else:
        st.error("🔴 WATER PUMP: OFF")

with col2:
    st.info(
        "Control Mode: " +
        ("Automatic" if auto_mode else "Manual")
    )

# SENSOR HISTORY
if "history" not in st.session_state:
    st.session_state.history = []

st.session_state.history.append({
    "Timestamp": datetime.now(),
    "Soil Moisture (%)": soil,
    "Temperature (C)": temperature,
    "Humidity (%)": humidity,
    "Light (lux)": light,
    "Pump Status": "ON" if pump else "OFF"
})

st.session_state.history = st.session_state.history[-100:]

df = pd.DataFrame(st.session_state.history)

st.divider()

# ANALYTICS
st.subheader("📈 Historical Sensor Analytics")

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=df["Timestamp"],
    y=df["Soil Moisture (%)"],
    mode="lines+markers",
    name="Soil Moisture"
))

fig.update_layout(
    title="Soil Moisture Trend",
    xaxis_title="Time",
    yaxis_title="Moisture (%)",
    template="plotly_dark",
    height=350
)

st.plotly_chart(fig, width="stretch")

# TEMPERATURE & HUMIDITY GRAPH
fig2 = go.Figure()

fig2.add_trace(go.Scatter(
    x=df["Timestamp"],
    y=df["Temperature (C)"],
    name="Temperature",
    mode="lines+markers"
))

fig2.add_trace(go.Scatter(
    x=df["Timestamp"],
    y=df["Humidity (%)"],
    name="Humidity",
    mode="lines+markers"
))

fig2.update_layout(
    title="Temperature & Humidity Analysis",
    xaxis_title="Time",
    template="plotly_dark",
    height=350
)

st.plotly_chart(fig2, width="stretch")

# RECOMMENDATIONS
st.divider()

st.subheader("💡 Smart Farming Recommendations")

if soil < threshold:
    st.warning(
        "Low soil moisture detected. Irrigation is recommended."
    )
else:
    st.success(
        "Soil moisture level is sufficient."
    )

if temperature > 35:
    st.warning(
        "High temperature detected. Monitor crop conditions."
    )

if humidity < 40:
    st.warning(
        "Low humidity detected. Monitor environmental conditions."
    )

if light < 300:
    st.info(
        "Low light intensity detected."
    )

# DATA EXPORT
st.divider()

st.subheader("📥 Sensor Data Export")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Sensor Data (CSV)",
    data=csv,
    file_name="smart_agriculture_sensor_data.csv",
    mime="text/csv"
)

st.dataframe(df, width="stretch")

# FOOTER
st.divider()

st.caption(
    "Developed using Python | Streamlit | Pandas | NumPy | Plotly"
)

st.caption(
    "Note: This is a software-based IoT simulation. "
    "Sensor readings are simulated, not collected from physical hardware."
)