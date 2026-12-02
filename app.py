import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Water Network AI Monitor",
    page_icon="💧",
    layout="wide"
)

st.title("Water Network Leak Detection & Pressure Management")
st.caption("Research prototype | Simulation and demonstration results")

st.info(
    "This prototype is for research demonstration. "
    "Demo alerts are not validated real-world leak predictions."
)

# Sidebar
st.sidebar.header("Navigation")
page = st.sidebar.radio(
    "Choose a section",
    [
        "Dashboard Overview",
        "Sensor Data",
        "Leak Detection",
        "Pipe Localization",
        "Pressure Management",
        "Performance Evaluation"
    ]
)

# Recorded results from your Colab research
detection = pd.DataFrame({
    "Model": ["XGBoost", "Random Forest"],
    "Accuracy (%)": [99.13, 99.82],
    "Precision (%)": [72.19, 98.02],
    "Recall (%)": [99.33, 94.02],
    "F1-score (%)": [83.61, 95.98],
    "False Positives": [967, 48],
    "False Negatives": [17, 151]
})

localization = pd.DataFrame({
    "Metric": [
        "Successful scenarios",
        "Top-1 accuracy (%)",
        "Top-3 accuracy (%)",
        "Mean distance (illustrative metres)"
    ],
    "Value": [90, 69.57, 86.96, 45.5]
})

control = pd.DataFrame({
    "Controller": ["Fixed-speed baseline", "PPO agent"],
    "Leakage (litres)": [12357.970, 10746.381],
    "Energy (kWh)": [120.184, 47.035],
    "Mean pressure": [40.130, 30.324],
    "Minimum pressure": [37.550, 30.025]
})

if page == "Dashboard Overview":
    st.subheader("Research Overview")
    a, b, c = st.columns(3)
    a.metric("Best recorded accuracy", "99.82%", "Random Forest")
    b.metric("Localization Top-1", "69.57%", "Synthetic WNTR")
    c.metric("Simulated energy reduction", "60.86%")

    st.markdown("### Research components")
    st.write(
        "- Leak detection and false-alarm analysis\n"
        "- Synthetic leak localization\n"
        "- Simulated PPO pressure management\n"
        "- Performance evaluation"
    )
    st.warning(
        "These results come from separate experiments. "
        "An integrated controlled evaluation is still required."
    )

elif page == "Sensor Data":
    st.subheader("Pressure and Flow Time Series")
    uploaded = st.file_uploader("Upload sensor data CSV", type=["csv"])

    if uploaded is not None:
        try:
            sensor_df = pd.read_csv(uploaded)
            st.success(f"Loaded {len(sensor_df)} rows.")
            st.dataframe(sensor_df.head(100), use_container_width=True)

            numeric_cols = sensor_df.select_dtypes(
                include=np.number
            ).columns.tolist()

            if numeric_cols:
                selected = st.multiselect(
                    "Select numeric columns to plot",
                    numeric_cols,
                    default=numeric_cols[:2]
                )
                if selected:
                    st.line_chart(sensor_df[selected])
            else:
                st.warning("No numeric columns were found.")
        except Exception as e:
            st.error(f"Could not read the CSV: {e}")
    else:
        st.write(
            "Upload a CSV containing sensor readings. "
            "No file is uploaded automatically."
        )

elif page == "Leak Detection":
    st.subheader("Recorded Leak Detection Performance")
    st.dataframe(detection, use_container_width=True)

    metric = st.selectbox(
        "Compare metric",
        ["Accuracy (%)", "Precision (%)", "Recall (%)", "F1-score (%)"]
    )
    st.bar_chart(detection.set_index("Model")[[metric]])

    st.caption(
        "Recorded test metrics from your earlier experiment; "
        "this page does not run the trained models on new data."
    )

elif page == "Pipe Localization":
    st.subheader("Synthetic WNTR Localization Results")
    st.dataframe(localization, use_container_width=True)

    st.warning(
        "No actual network topology or per-pipe prediction model "
        "is connected to this dashboard yet."
    )

elif page == "Pressure Management":
    st.subheader("Recorded Pressure-Control Simulation")
    st.dataframe(control, use_container_width=True)

    st.bar_chart(
        control.set_index("Controller")[
            ["Leakage (litres)", "Energy (kWh)"]
        ]
    )

    st.warning(
        "PPO results use a simplified simulation. "
        "Verify pressure safety before treating recommendations as safe."
    )

elif page == "Performance Evaluation":
    st.subheader("Overall Model Comparison")
    st.markdown("#### Leak detection")
    st.dataframe(detection, use_container_width=True)

    st.markdown("#### Localization")
    st.dataframe(localization, use_container_width=True)

    st.markdown("#### Pressure and energy")
    st.dataframe(control, use_container_width=True)

    st.download_button(
        "Download detection results CSV",
        detection.to_csv(index=False),
        file_name="leak_detection_results.csv",
        mime="text/csv"
    )
    st.download_button(
        "Download localization results CSV",
        localization.to_csv(index=False),
        file_name="leak_localization_results.csv",
        mime="text/csv"
    )
    st.download_button(
        "Download pressure-control results CSV",
        control.to_csv(index=False),
        file_name="pressure_control_results.csv",
        mime="text/csv"
    )

st.divider()
st.caption("Academic prototype — not for operational water-network control.")
