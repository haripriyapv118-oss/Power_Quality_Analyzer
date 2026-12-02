import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

from calculations import (
    calculate_thd,
    assess_power_quality,
    calculate_harmonics,
    calculate_power_parameters
)

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Power Quality Analyzer",
    page_icon="∿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "page" not in st.session_state:
    st.session_state.page = "Overview"

if "power_result" not in st.session_state:
    st.session_state.power_result = None

if "harmonic_result" not in st.session_state:
    st.session_state.harmonic_result = None
    
if "thd_result" not in st.session_state:
    st.session_state.thd_result = None


# --------------------------------------------------
# PROFESSIONAL DARK THEME
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background: #0B0F19;
    color: #FFFFFF;
}

header[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263449;
}

[data-testid="stSidebar"] p {
    color: #CBD5E1;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

p, label {
    color: #CBD5E1;
}

.stCaption {
    color: #94A3B8;
}

/* Sidebar Title */

.sidebar-title {
    color: #FFFFFF;
    font-size: 21px;
    font-weight: 700;
    letter-spacing: 0.5px;
    padding: 12px 0 4px 0;
}

.sidebar-subtitle {
    color: #64748B;
    font-size: 11px;
    letter-spacing: 2px;
    margin-bottom: 30px;
}

/* Sidebar Navigation Buttons */

[data-testid="stSidebar"] .stButton > button {
    background: transparent;
    color: #D1DCEC;
    border: 1px solid transparent;
    border-left: 3px solid transparent;
    border-radius: 9px;
    padding: 13px 14px;
    text-align: left;
    font-size: 14px;
    font-weight: 500;
    min-height: 46px;
    transition: all 0.25s ease;
    box-shadow: none;
}

[data-testid="stSidebar"] .stButton > button:hover {
    background: #1C2D45;
    color: #FFFFFF;
    border: 1px solid transparent;
    border-left: 3px solid #58ACFF;
}

[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background: #19375A;
    color: #58ACFF;
    border: 1px solid transparent;
    border-left: 3px solid #2589FF;
    font-weight: 700;
    box-shadow: 0 0 12px rgba(37,137,255,0.15);
}

/* Cards */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #151D2B;
    border: 1px solid #263449 !important;
    border-radius: 14px !important;
}

/* Electrical Parameter Card */

.st-key-parameter_panel {
    max-width: 690px;
    margin: 15px auto 25px auto;
    background: linear-gradient(135deg, #151F32, #111827);
    border: 1px solid #2589FF !important;
    border-radius: 16px;
    padding: 20px 24px;
    box-shadow: 0 0 18px rgba(37,137,255,0.10);
}

.st-key-harmonic_panel {
    border: 1px solid #2589FF !important;
    box-shadow: 0 0 18px rgba(37,137,255,0.10) !important;
    border-radius: 16px !important;
}

/* Number Inputs */

[data-testid="stNumberInput"] input {
    background: #17243A !important;
    color: #FFFFFF !important;
    border: 1px solid #58ACFF !important;
    border-radius: 10px !important;
    min-height: 36px;
}

[data-testid="stNumberInput"] button {
    background: #17243A !important;
    color: #58ACFF !important;
    border: none !important;
}

/* Main Buttons */

.stMain .stButton > button {
    background: linear-gradient(90deg, #1976D2, #6555D9);
    color: white;
    border: none;
    border-radius: 8px;
    min-height: 42px;
    font-weight: 600;
    transition: 0.2s;
}

.stMain .stButton > button:hover {
    border: 1px solid #69B8FF;
    box-shadow: 0 0 14px rgba(37,137,255,0.35);
    color: white;
}

/* Metrics */

[data-testid="stMetric"] {
    background: #151D2B;
    border: 1px solid #263449;
    border-radius: 12px;
    padding: 16px;
}

[data-testid="stMetricLabel"] {
    color: #94A3B8;
}

[data-testid="stMetricValue"] {
    color: #58ACFF;
}

/* Dividers */

hr {
    border-color: #263449 !important;
}

/* Selectors */

[data-testid="stSelectbox"] div {
    color: white;
}

/* Status Boxes */

div[data-testid="stAlert"],
div[data-testid="stAlert"] > div {
    background: #151D2B !important;
    color: #FFFFFF !important;
    border: 1px solid #30435F !important;
    border-radius: 10px !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}

div[data-testid="stAlert"] svg {
    color: #58ACFF !important;
    fill: #58ACFF !important;
}

html {
    scroll-behavior: smooth;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

pages = {
    "Overview": "⊞",
    "Harmonic Analysis": "〰",
    "Power Parameters": "◈",
    "THD Analysis": "∿",
    "Quality Assessment": "◉",
    "About": "ⓘ"
}

with st.sidebar:

    st.markdown("""
    <div class="sidebar-title">
        ∿ POWER QUALITY
    </div>
    <div class="sidebar-subtitle">
        ANALYZER SYSTEM
    </div>
    """, unsafe_allow_html=True)

    for page, icon in pages.items():

        if st.button(
            f"{icon}    {page}",
            key=f"nav_{page}",
            use_container_width=True,
            type=(
                "primary"
                if st.session_state.page == page
                else "secondary"
            )
        ):
            st.session_state.page = page
            st.rerun()

    st.markdown("---")

    st.caption("POWER MONITORING SYSTEM")
    st.caption("Version 1.0")


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown("""
<h1 style="font-size:30px; font-weight:750; letter-spacing:1px;">
POWER QUALITY ANALYZER
</h1>

<p style="color:#94A3B8; font-size:14px;">
Electrical Parameter Monitoring
&nbsp; | &nbsp;
Power Quality Assessment
&nbsp; | &nbsp;
Harmonic Analysis
</p>
""", unsafe_allow_html=True)

st.divider()


# --------------------------------------------------
# OVERVIEW PAGE
# --------------------------------------------------

if st.session_state.page == "Overview":

    st.markdown("## Overview")

    st.markdown("""
    <p style="color:#8495AC; font-size:15px;">
    Monitor electrical parameters, analyze harmonic components
    and evaluate the overall power quality of an electrical system.
    </p>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### System Modules")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("#### ◈ Power Parameters")
            st.caption(
                "Monitor voltage, current, frequency and power factor."
            )

        with st.container(border=True):
            st.markdown("#### 〰 Harmonic Analysis")
            st.caption(
                "Analyze individual harmonic components."
            )

        with st.container(border=True):
            st.markdown("#### ∿ THD Analysis")
            st.caption(
                "Calculate and visualize Total Harmonic Distortion."
            )

    with col2:
        with st.container(border=True):
            st.markdown("#### ◉ Quality Assessment")
            st.caption(
                "Evaluate electrical parameters and overall quality."
            )

        with st.container(border=True):
            st.markdown("#### ⚡ Electrical Monitoring")
            st.caption(
                "Monitor electrical supply measurements."
            )

        with st.container(border=True):
            st.markdown("#### ⓘ About")
            st.caption(
                "Learn about the Power Quality Analyzer system."
            )

    st.divider()

    st.markdown("### Latest Analysis Summary")

    if st.session_state.power_result is not None:

        result = st.session_state.power_result

        c1, c2, c3 = st.columns(3)

        c1.metric("Voltage", f"{result['voltage']:.2f} V")
        c2.metric("Current", f"{result['current']:.2f} A")
        c3.metric("Power Factor", f"{result['power_factor']:.2f}")

        st.info("Power parameter analysis is available.")

    else:
        st.info(
            "No power parameter analysis performed yet. "
            "Open Power Parameters to begin."
        )

    if st.session_state.harmonic_result is not None:

        st.metric(
            "Latest THD",
            f"{st.session_state.harmonic_result['thd']:.2f}%"
        )

    else:
        st.caption("No harmonic analysis performed yet.")


# --------------------------------------------------
# POWER PARAMETERS PAGE
# --------------------------------------------------

elif st.session_state.page == "Power Parameters":

    st.markdown("## Power Parameters")

    st.caption(
        "Enter the electrical supply measurements below."
    )

    with st.container(border=True, key="parameter_panel"):

        st.markdown("""
        <h3 style="text-align:center; color:#FFFFFF;">
            Electrical Parameters
        </h3>
        <p style="text-align:center; color:#8495AC; font-size:13px;">
            Enter the electrical supply measurements below
        </p>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2, gap="medium")

        with col1:

            voltage = st.number_input(
                "Voltage (V)",
                min_value=0.0,
                value=230.0,
                step=1.0,
                key="voltage"
            )

            frequency = st.number_input(
                "Frequency (Hz)",
                min_value=0.0,
                value=50.0,
                step=0.1,
                key="frequency"
            )

        with col2:

            current = st.number_input(
                "Current (A)",
                min_value=0.0,
                value=5.0,
                step=0.1,
                key="current"
            )

            power_factor = st.number_input(
                "Power Factor",
                min_value=0.0,
                max_value=1.0,
                value=0.8,
                step=0.01,
                key="power_factor"
            )

        analyze = st.button(
            "ANALYZE POWER QUALITY",
            use_container_width=True
        )

    if analyze:

        apparent_power, real_power, reactive_power = (
            calculate_power_parameters(
                voltage,
                current,
                power_factor
            )
        )

        third, fifth, seventh = calculate_harmonics(voltage)

        thd = calculate_thd([
            voltage,
            third,
            fifth,
            seventh
        ])

        status = assess_power_quality(
            voltage,
            frequency,
            power_factor,
            thd
        )

        st.session_state.power_result = {
            "voltage": voltage,
            "current": current,
            "frequency": frequency,
            "power_factor": power_factor,
            "apparent_power": apparent_power,
            "real_power": real_power,
            "reactive_power": reactive_power,
            "thd": thd,
            "status": status
        }

    if st.session_state.power_result is not None:

        result = st.session_state.power_result

        st.divider()
        st.markdown("### Calculated Power Parameters")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Apparent Power",
            f"{result['apparent_power']:.2f} VA"
        )

        c2.metric(
            "Real Power",
            f"{result['real_power']:.2f} W"
        )

        c3.metric(
            "Reactive Power",
            f"{result['reactive_power']:.2f} VAR"
        )

        c4.metric(
            "Power Factor",
            f"{result['power_factor']:.2f}"
        )

        st.divider()

        st.markdown("### Voltage Waveform")

        freq = result["frequency"]

        time = (
            np.linspace(0, 2 / freq, 1000)
            if freq > 0
            else np.linspace(0, 0.04, 1000)
        )

        waveform = (
            result["voltage"] * np.sqrt(2)
            * np.sin(2 * np.pi * freq * time)
        )

        fig, ax = plt.subplots(figsize=(10, 3))

        fig.patch.set_facecolor("#151D2B")
        ax.set_facecolor("#151D2B")

        ax.plot(
            time,
            waveform,
            color="#32B5FF",
            linewidth=2.5
        )

        peak_index = np.argmax(waveform)

        ax.scatter(
            time[peak_index],
            waveform[peak_index],
            color="#A78BFA",
            s=45
        )

        ax.annotate(
            f"Peak: {waveform[peak_index]:.2f} V",
            (time[peak_index], waveform[peak_index]),
            xytext=(10, 12),
            textcoords="offset points",
            color="#FFFFFF",
            fontsize=9
        )

        ax.set_xlabel("Time (seconds)", color="#AAB8CC")
        ax.set_ylabel("Voltage (V)", color="#AAB8CC")
        ax.tick_params(colors="#AAB8CC")
        ax.grid(True, color="#334155", linestyle="--", alpha=0.5)

        for spine in ax.spines.values():
            spine.set_color("#334155")

        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)


# --------------------------------------------------
# HARMONIC ANALYSIS PAGE
# --------------------------------------------------

elif st.session_state.page == "Harmonic Analysis":

    st.markdown("## Harmonic Analysis")

    st.caption(
        "Analyze individual harmonic components of the electrical supply."
    )

    with st.container(border=True, key="harmonic_panel"):

        st.markdown("""
        <h3 style="text-align:center; color:#FFFFFF;">
            Harmonic Components
        </h3>
        <p style="text-align:center; color:#8495AC; font-size:13px;">
            Enter the individual harmonic component values below
        </p>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:

            fundamental = st.number_input(
                "Fundamental Component (V)",
                min_value=0.0,
                value=230.0,
                step=1.0,
                key="fundamental"
            )

            h3 = st.number_input(
                "3rd Harmonic (V)",
                min_value=0.0,
                value=5.0,
                step=0.1,
                key="h3"
            )

        with col2:

            h5 = st.number_input(
                "5th Harmonic (V)",
                min_value=0.0,
                value=3.0,
                step=0.1,
                key="h5"
            )

            h7 = st.number_input(
                "7th Harmonic (V)",
                min_value=0.0,
                value=2.0,
                step=0.1,
                key="h7"
            )

        calculate = st.button(
            "ANALYZE HARMONICS",
            use_container_width=True
        )

    if calculate:

        harmonics = [
            fundamental,
            h3,
            h5,
            h7
        ]

        thd = calculate_thd(harmonics)

        st.session_state.harmonic_result = {
            "harmonics": harmonics,
            "thd": thd
        }

    if st.session_state.harmonic_result is not None:

        result = st.session_state.harmonic_result

        st.divider()

        st.markdown("### Harmonic Spectrum Analysis")

        names = [
            "Fundamental",
            "3rd",
            "5th",
            "7th"
        ]

        fig, ax = plt.subplots(figsize=(10, 3.5))

        fig.patch.set_facecolor("#151D2B")
        ax.set_facecolor("#151D2B")

        bars = ax.bar(
            names,
            result["harmonics"],
            color=[
                "#2589FF",
                "#925CFF",
                "#32B5FF",
                "#A78BFA"
            ],
            width=0.5,
            edgecolor="none"
        )

        ax.set_ylabel("Magnitude (V)", color="#AAB8CC")
        ax.tick_params(colors="#CBD5E1")
        ax.grid(
            axis="y",
            color="#334155",
            linestyle="--",
            alpha=0.4
        )

        ax.set_axisbelow(True)

        for spine in ax.spines.values():
            spine.set_color("#334155")

        for bar in bars:

            height = bar.get_height()

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height,
                f"{height:.2f}",
                ha="center",
                va="bottom",
                color="#FFFFFF",
                fontsize=9
            )

        fig.tight_layout()

        st.pyplot(fig)
        plt.close(fig)


# --------------------------------------------------
# THD ANALYSIS PAGE
# --------------------------------------------------

elif st.session_state.page == "THD Analysis":

    st.markdown("## THD Analysis")

    st.caption(
        "Enter harmonic component values to calculate Total Harmonic Distortion."
    )

    with st.container(border=True, key="harmonic_panel"):

        st.markdown("""
        <h3 style="text-align:center; color:#FFFFFF;">
            Harmonic Components
        </h3>
        <p style="text-align:center; color:#8495AC; font-size:13px;">
            Enter the individual harmonic component values below
        </p>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:

            fundamental = st.number_input(
                "Fundamental Component (V)",
                min_value=0.0,
                value=230.0,
                step=1.0,
                key="thd_fundamental"
            )

            h3 = st.number_input(
                "3rd Harmonic (V)",
                min_value=0.0,
                value=5.0,
                step=0.1,
                key="thd_h3"
            )

        with col2:

            h5 = st.number_input(
                "5th Harmonic (V)",
                min_value=0.0,
                value=3.0,
                step=0.1,
                key="thd_h5"
            )

            h7 = st.number_input(
                "7th Harmonic (V)",
                min_value=0.0,
                value=2.0,
                step=0.1,
                key="thd_h7"
            )

        calculate_thd_btn = st.button(
            "CALCULATE THD",
            use_container_width=True
        )

    if calculate_thd_btn:

        if fundamental <= 0:
            st.error("Fundamental component must be greater than zero.")

        else:

            harmonics = [
                fundamental,
                h3,
                h5,
                h7
            ]

            thd = calculate_thd(harmonics)

            st.session_state.thd_result = {
                "harmonics": harmonics,
                "thd": thd
            }

    if st.session_state.get("thd_result") is not None:

        result = st.session_state.thd_result

        st.divider()

        st.markdown("### THD Result")

        st.metric(
            "Total Harmonic Distortion",
            f"{result['thd']:.2f}%"
        )

        if result["thd"] <= 5:
            st.success("THD is within the selected reference limit.")
        else:
            st.warning("THD is above the selected 5% reference limit.")

        st.markdown("### Entered Harmonic Values")

        names = [
            "Fundamental",
            "3rd Harmonic",
            "5th Harmonic",
            "7th Harmonic"
        ]

        for name, value in zip(names, result["harmonics"]):
            st.write(f"**{name}:** {value:.2f} V")

# --------------------------------------------------
# QUALITY ASSESSMENT PAGE
# --------------------------------------------------

elif st.session_state.page == "Quality Assessment":

    st.markdown("## Quality Assessment")

    st.caption(
        "Evaluate electrical parameters and overall power quality."
    )

    if st.session_state.power_result is not None:

        result = st.session_state.power_result

        st.markdown("### Individual Parameter Assessment")

        col1, col2, col3 = st.columns(3)

        with col1:

            if 207 <= result["voltage"] <= 253:
                st.success("VOLTAGE : NORMAL")
            else:
                st.error("VOLTAGE : ABNORMAL")

        with col2:

            if 49 <= result["frequency"] <= 51:
                st.success("FREQUENCY : NORMAL")
            else:
                st.error("FREQUENCY : ABNORMAL")

        with col3:

            if result["power_factor"] >= 0.9:
                st.success("POWER FACTOR : GOOD")
            else:
                st.warning("POWER FACTOR : LOW")

        st.divider()

        st.markdown("### Overall Power Quality")

        status = result["status"]

        if status == "Good Power Quality":
            st.success(status)

        elif status == "Moderate Power Quality":
            st.warning(status)

        else:
            st.error(status)

    else:

        st.info(
            "No assessment available. "
            "Go to Power Parameters and analyze the electrical supply first."
        )
# --------------------------------------------------
# ABOUT PAGE
# --------------------------------------------------

elif st.session_state.page == "About":

    st.markdown("## About")

    st.markdown("""
    ### POWER QUALITY ANALYZER

    An electrical monitoring and analysis system designed
    to evaluate electrical supply parameters and harmonic
    distortion.

    **Main Modules**

    - Electrical Parameter Monitoring
    - Harmonic Component Analysis
    - Total Harmonic Distortion Calculation
    - Power Quality Assessment
    - Voltage Waveform Visualization

    **Technologies Used**

    - Python
    - Streamlit
    - NumPy
    - Matplotlib

    **Project Version:** 1.0

    **Project Category:** Electrical Engineering
    """)