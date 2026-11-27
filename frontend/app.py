
import os
import streamlit as st
import requests
import pandas as pd
from datetime import datetime

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000").rstrip("/")

st.set_page_config(
    page_title="Website Surveillance System",
    page_icon="🟢",
    layout="wide"
)

if "history" not in st.session_state:
    st.session_state.history = []

if "scan_mode" not in st.session_state:
    st.session_state.scan_mode = "Single Scan"

if "last_result" not in st.session_state:
    st.session_state.last_result = None

if "bulk_results" not in st.session_state:
    st.session_state.bulk_results = None


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800&family=Share+Tech+Mono&display=swap');

.stApp {
    background: #090d16;
    color: #d9fbe8;
    font-family: 'Share Tech Mono', monospace;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    max-width: 1400px;
}

h1, h2, h3 {
    font-family: 'Orbitron', sans-serif !important;
    color: #66ffb2 !important;
}

.hero {
    background: linear-gradient(120deg, #101c2b, #19112b);
    border: 1px solid #35f2a0;
    border-radius: 12px;
    padding: 28px;
    box-shadow: 0 0 18px #35f25522;
    margin-bottom: 25px;
}

.hero-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 35px;
    font-weight: 800;
    color: #66ffb2;
    letter-spacing: 3px;
}

.hero-subtitle {
    color: #9baec0;
    font-size: 14px;
    margin-top: 10px;
}

.panel {
    background: #101827;
    border: 1px solid #263d50;
    border-radius: 10px;
    padding: 20px;
    margin-bottom: 16px;
}

.metric {
    background: #101827;
    border: 1px solid #29465a;
    border-radius: 10px;
    padding: 18px;
    text-align: center;
}

.metric-label {
    color: #8ca5b6;
    font-size: 13px;
}

.metric-value {
    font-family: 'Orbitron', sans-serif;
    font-size: 27px;
    color: #66ffb2;
    margin-top: 8px;
}

.status-up {
    color: #66ffb2;
    font-weight: bold;
}

.status-down {
    color: #ff5577;
    font-weight: bold;
}

.status-degraded {
    color: #ffc857;
    font-weight: bold;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background: #35e99a;
    color: #07120d;
    border: none;
    border-radius: 6px;
    font-family: 'Orbitron', sans-serif;
    font-weight: bold;
    padding: 10px 20px;
    transition: 0.2s;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: #a0ffd1;
    box-shadow: 0 0 15px #35e99a;
    color: #07120d;
}

.stTextInput input, .stTextArea textarea {
    background: #0c1420;
    color: #d9fbe8;
    border: 1px solid #31536a;
    border-radius: 6px;
}

div[data-baseweb="tab-list"] {
    gap: 12px;
}

button[data-baseweb="tab"] {
    color: #9baec0;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #66ffb2;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #29465a;
    border-radius: 8px;
}

section[data-testid="stSidebar"] {
    background: #0c1420;
    border-right: 1px solid #263d50;
}

.sidebar-title {
    font-family: 'Orbitron', sans-serif;
    color: #66ffb2;
    font-size: 19px;
    font-weight: bold;
    letter-spacing: 2px;
}

.sidebar-subtitle {
    color: #8ca5b6;
    font-size: 12px;
    margin-bottom: 20px;
}

.footer {
    text-align: center;
    color: #526b7d;
    padding: 30px 0 10px;
    font-size: 12px;
}
</style>
""", unsafe_allow_html=True)


def monitor_single(url):
    response = requests.post(
        f"{API_URL}/monitor",
        json={"url": url},
        timeout=20
    )
    response.raise_for_status()
    return response.json()


def monitor_multiple(urls):
    response = requests.post(
        f"{API_URL}/monitor/bulk",
        json={"urls": urls},
        timeout=120
    )
    response.raise_for_status()
    return response.json()


def save_to_history(results):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for result in results:
        st.session_state.history.insert(0, {
            **result,
            "checked_at": timestamp
        })


# Backend health check
try:
    health = requests.get(f"{API_URL}/", timeout=3)
    api_online = health.status_code == 200
except requests.RequestException:
    api_online = False


# Sidebar navigation
with st.sidebar:
    st.markdown(
        '<div class="sidebar-title">SURVEILLANCE</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-subtitle">SYSTEM NAVIGATION</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("### NAVIGATION")

    if st.button("⌂  DASHBOARD", use_container_width=True):
        st.session_state.scan_mode = "Single Scan"
        st.rerun()

    if st.button("＋  NEW SINGLE SCAN", use_container_width=True):
        st.session_state.scan_mode = "Single Scan"
        st.rerun()

    if st.button("＋  NEW BULK SCAN", use_container_width=True):
        st.session_state.scan_mode = "Bulk Scan"
        st.rerun()

    if st.button("◷  SCAN HISTORY", use_container_width=True):
        st.session_state.scan_mode = "Scan History"
        st.rerun()

    st.markdown("---")

    st.markdown("### SYSTEM STATUS")

    if api_online:
        st.markdown(
            '<p class="status-up">● BACKEND ONLINE</p>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            '<p class="status-down">● BACKEND OFFLINE</p>',
            unsafe_allow_html=True
        )

    st.caption("WEBSITE MONITORING SYSTEM // V1.0")


# Main header
st.markdown("""
<div class="hero">
    <div class="hero-title">WEBSITE SURVEILLANCE SYSTEM</div>
    <div style="color:#ff66c4; font-family:Orbitron; letter-spacing:4px;">
        CONNECTIVITY MONITORING PLATFORM
    </div>
    <div class="hero-subtitle">
        SYSTEM ONLINE // REAL-TIME CONNECTIVITY DIAGNOSTICS
        // VERSION 1.0
    </div>
</div>
""", unsafe_allow_html=True)


# System overview
col1, col2 = st.columns([3, 1])

with col1:
    st.markdown("### SYSTEM OVERVIEW")

with col2:
    if api_online:
        st.markdown(
            '<p class="status-up">● BACKEND ONLINE</p>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            '<p class="status-down">● BACKEND OFFLINE</p>',
            unsafe_allow_html=True
        )


# Dashboard scan navigation
st.markdown("---")
st.markdown("### INITIATE SCAN")

scan_options = ["Single Scan", "Bulk Scan"]

if st.session_state.scan_mode in scan_options:
    selected_mode = st.radio(
        "SELECT SCAN TYPE",
        scan_options,
        horizontal=True,
        index=scan_options.index(st.session_state.scan_mode)
    )
    st.session_state.scan_mode = selected_mode


# Single scan
if st.session_state.scan_mode == "Single Scan":

    st.markdown("### TARGET ANALYSIS")
    st.write("Enter a website URL to start a connectivity scan.")

    with st.form("single_scan"):
        url = st.text_input(
            "TARGET URL",
            placeholder="https://example.com"
        )

        submitted = st.form_submit_button(
            "▶ INITIATE SCAN",
            use_container_width=True
        )

    if submitted:
        if not api_online:
            st.error("Backend is offline. Start the FastAPI server first.")

        elif not url.strip():
            st.warning("Enter a URL before starting the scan.")

        else:
            with st.spinner("Scanning target..."):
                try:
                    result = monitor_single(url.strip())

                    save_to_history([result])
                    st.session_state.last_result = result

                except requests.RequestException as e:
                    st.error(f"Monitoring request failed: {e}")

    result = st.session_state.last_result

    if result:
        st.markdown("---")
        st.markdown("### SCAN RESULT")

        status = result["status"]

        status_class = (
            "status-up" if status == "UP"
            else "status-degraded" if status == "DEGRADED"
            else "status-down"
        )

        st.markdown(
            f'<div class="panel">'
            f'<h3>{result["url"]}</h3>'
            f'<h2 class="{status_class}">● {status}</h2>'
            f'</div>',
            unsafe_allow_html=True
        )

        a, b, c = st.columns(3)

        with a:
            st.markdown(
                f'<div class="metric">'
                f'<div class="metric-label">HTTP STATUS</div>'
                f'<div class="metric-value">{result["status_code"] or "N/A"}</div>'
                f'</div>',
                unsafe_allow_html=True
            )

        with b:
            response_time = result["response_time_ms"]

            st.markdown(
                f'<div class="metric">'
                f'<div class="metric-label">RESPONSE TIME</div>'
                f'<div class="metric-value">'
                f'{response_time if response_time is not None else "N/A"}'
                f'{" ms" if response_time is not None else ""}'
                f'</div></div>',
                unsafe_allow_html=True
            )

        with c:
            st.markdown(
                f'<div class="metric">'
                f'<div class="metric-label">SCAN RESULT</div>'
                f'<div class="metric-value">{status}</div>'
                f'</div>',
                unsafe_allow_html=True
            )

        if result["error"]:
            st.error(result["error"])


# Bulk scan
elif st.session_state.scan_mode == "Bulk Scan":

    st.markdown("### MULTI-TARGET SURVEILLANCE")
    st.write("Monitor multiple websites in one operation.")

    with st.form("bulk_scan"):
        urls_input = st.text_area(
            "TARGET LIST",
            placeholder="https://google.com\nhttps://github.com\nhttps://python.org",
            height=150
        )

        bulk_submitted = st.form_submit_button(
            "▶ SCAN ALL TARGETS",
            use_container_width=True
        )

    if bulk_submitted:
        urls = [
            line.strip()
            for line in urls_input.splitlines()
            if line.strip()
        ]

        if not api_online:
            st.error("Backend is offline.")

        elif not urls:
            st.warning("Enter at least one URL.")

        elif len(urls) > 20:
            st.warning("Maximum 20 URLs per scan.")

        else:
            with st.spinner(f"Scanning {len(urls)} targets..."):
                try:
                    data = monitor_multiple(urls)
                    results = data["results"]

                    save_to_history(results)
                    st.session_state.bulk_results = results

                except requests.RequestException as e:
                    st.error(f"Bulk scan failed: {e}")

    results = st.session_state.bulk_results

    if results:
        up_count = sum(r["status"] == "UP" for r in results)
        down_count = sum(r["status"] == "DOWN" for r in results)
        degraded_count = sum(r["status"] == "DEGRADED" for r in results)

        st.markdown("---")
        st.markdown("### SURVEILLANCE REPORT")

        a, b, c, d = st.columns(4)

        metrics = [
            ("TOTAL TARGETS", len(results)),
            ("ONLINE", up_count),
            ("DOWN", down_count),
            ("DEGRADED", degraded_count)
        ]

        for column, (label, value) in zip([a, b, c, d], metrics):
            with column:
                st.markdown(
                    f'<div class="metric">'
                    f'<div class="metric-label">{label}</div>'
                    f'<div class="metric-value">{value}</div>'
                    f'</div>',
                    unsafe_allow_html=True
                )

        df = pd.DataFrame(results)

        st.markdown("### TARGET DETAILS")
        st.dataframe(df, use_container_width=True, hide_index=True)

        chart_data = pd.DataFrame({
            "Status": ["UP", "DOWN", "DEGRADED"],
            "Count": [up_count, down_count, degraded_count]
        })

        st.markdown("### STATUS DISTRIBUTION")
        st.bar_chart(chart_data.set_index("Status"))


# Scan history
elif st.session_state.scan_mode == "Scan History":

    st.markdown("### PREVIOUS SCANS")

    if st.session_state.history:
        history_df = pd.DataFrame(st.session_state.history)

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        csv = history_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇ EXPORT SCAN HISTORY",
            data=csv,
            file_name="website_monitor_history.csv",
            mime="text/csv"
        )

        if st.button("CLEAR HISTORY"):
            st.session_state.history = []
            st.rerun()

    else:
        st.info("No scans recorded yet. Start your first scan.")


# Footer
st.markdown("""
<div class="footer">
    WEBSITE SURVEILLANCE SYSTEM
    <br>
    BUILT FOR CONNECTIVITY VISIBILITY AND DIAGNOSTICS
</div>
""", unsafe_allow_html=True)

