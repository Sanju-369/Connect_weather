import streamlit as st
import httpx

# --- Streamlit Page Configuration ---
st.set_page_config(
    page_title="Resilient HTTP Client Tracker",
    page_icon="🌐",
    layout="centered"
)

st.title("🌐 Resilient HTTP & API Tracker")
st.markdown("""
This application demonstrates real-time production-grade network requests using **HTTPX**.
Adjust configurations below to see how headers, timeouts, and error handling react live!
""")

st.sidebar.header("🛠️ Request Configurations")

# 1. Setting Headers Concept via UI
user_agent = st.sidebar.text_input("User-Agent Header", value="StreamlitResilientApp/1.0")
accept_header = st.sidebar.text_input("Accept Header", value="application/json")

HEADERS = {
    "User-Agent": user_agent,
    "Accept": accept_header
}

# 2. Timeout Setting Concept via UI Slider
st.sidebar.markdown("---")
st.sidebar.subheader("⏱️ Timeout Thresholds")
connect_timeout = st.sidebar.slider("Connection Timeout (seconds)", 0.1, 5.0, 2.0, step=0.1)
total_timeout = st.sidebar.slider("Total Request Timeout (seconds)", 1.0, 15.0, 5.0, step=0.5)

TIMEOUT_SETTINGS = httpx.Timeout(total_timeout, connect=connect_timeout)

# --- Main App Tabs ---
tab1, tab2 = st.tabs(["📡 GET Request (IP Geolocation)", "🚀 POST Request (Payload Echo)"])

# ==========================================
# TAB 1: GET Request & Advanced Error Handling
# ==========================================
with tab1:
    st.subheader("Fetch Live Location via IP")
    st.info("Concept Focus: `.get()`, `raise_for_status()`, `TimeoutException`, and `raise ... from` exception chaining.")
    
    url_get = st.text_input("GET API Endpoint", value="https://ipapi.co/json/")
    
    if st.button("Execute GET Request", key="get_btn"):
        with st.spinner("Fetching data..."):
            try:
                # Advanced HTTPX Client context manager
                with httpx.Client(headers=HEADERS, timeout=TIMEOUT_SETTINGS) as client:
                    response = client.get(url_get)
                    response.raise_for_status()
                    
                    data = response.json()
                    
                    st.success("🎉 Success! Data retrieved successfully.")
                    
                    # Layout parsed items cleanly
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric(label="City", value=data.get("city", "Unknown"))
                        st.metric(label="IP Address", value=data.get("ip", "Unknown"))
                    with col2:
                        st.metric(label="Country", value=data.get("country_name", "Unknown"))
                        st.metric(label="ISP/Org", value=data.get("org", "Unknown"))
                        
                    with st.expander("View Raw JSON Response"):
                        st.json(data)
                        
            except httpx.TimeoutException as time_err:
                st.error(f"⏱️ **Timeout Error:** The server took too long to respond. Threshold hit! Details: `{time_err}`")
            except httpx.HTTPStatusError as status_err:
                st.error(f"❌ **HTTP Error ({status_err.response.status_code}):** The server returned an error status.")
            except httpx.RequestError as req_err:
                # Chaining Exceptions Concept mapped to a user-facing wrapper block
                custom_error = RuntimeError("Failed to connect to the IP API due to a network routing issue.")
                
                st.error(f"🚨 **[Application Error]:** {custom_error}")
                with st.expander("See Root Cause Timeline (Exception Chaining Trace)"):
                    st.exception(req_err)

# ==========================================
# TAB 2: POST Request
# ==========================================
with tab2:
    st.subheader("Send Structured Telemetry Log")
    st.info("Concept Focus: `.post()` request and `json=payload` automatic data serialization.")
    
    url_post = st.text_input("POST Echo Endpoint", value="https://httpbin.org/post")
    
    # Custom interactive body structure
    status_msg = st.text_input("Status Message", value="Learning Streamlit with HTTPX!")
    skills = st.multiselect(
        "Modules Mastered",
        ["requests", "httpx", "timeouts", "headers", "error_handling", "exception_chaining"],
        default=["requests", "httpx", "error_handling"]
    )
    
    payload = {
        "status": status_msg,
        "modules_mastered": skills,
        "environment": "streamlit_dashboard"
    }
    
    st.markdown("**Payload to send:**")
    st.json(payload)
    
    if st.button("Execute POST Request", key="post_btn"):
        with st.spinner("Submitting payload..."):
            try:
                with httpx.Client(headers=HEADERS, timeout=TIMEOUT_SETTINGS) as client:
                    response = client.post(url_post, json=payload)
                    response.raise_for_status()
                    
                    returned_data = response.json()
                    
                    st.success("🚀 Payload delivered successfully!")
                    st.markdown("### Server Echo Report")
                    st.write("The remote server confirmed receipt of the following structure:")
                    st.json(returned_data.get("json", {}))
                    
            except httpx.HTTPError as err:
                st.error(f"❌ An error occurred during the POST dispatch: `{err}`")
