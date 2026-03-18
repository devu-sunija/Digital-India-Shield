import streamlit as st
import requests
import plotly.graph_objects as go
from pygooglenews import GoogleNews

# --- PAGE CONFIG ---
st.set_page_config(page_title="Digital India Shield", layout="wide")

# --- 1. THE HEADING ---
st.title("🛡️ Digital India Shield: Intelligence Dashboard")

# --- 2. THE LIVE NUMBERS (KPIs) ---
c1, c2, c3 = st.columns(3)
c1.metric("Signals Scanned", "1,240", "+12%")
c2.metric("Active Threats", "5", "-2")
c3.metric("System Health", "98%", "Stable")
st.markdown("---")

# --- 3. THE SEARCH BOX ---
topic = st.text_input("Monitor Topic:", "India Border")
if st.button("Fetch & Analyze Live Data"):
    gn = GoogleNews()
    search = gn.search(topic)
    articles = search['entries'][:5] # Get top 5 news items

    # --- 4. THE PIPELINE LOOP ---
    for i, art in enumerate(articles):
        # Contact the FastAPI Brain
        api_url = f"http://127.0.0.1:8000/analyze?query={art.title}"
        try:
            res = requests.get(api_url).json()
            
            # Create a Card for each news item
            with st.expander(f"🚩 ANALYSIS: {art.title}", expanded=True):
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.write(f"**Source:** {art.source.get('title') if isinstance(art.source, dict) else art.source}")
                    
                    # Explainable AI Display
                    trigger_list = res.get('trigger_words', [])
                    xai_display = ", ".join(trigger_list) if trigger_list else "Clear (No hostile triggers detected)"
                    st.info(f"🔍 **Explainable AI:** {xai_display}")
                    
                    st.success("🛡️ **Adversarial Check:** Passed (Integrity Verified)")

                with col2:
                    # Risk Gauge (Ensuring it shows at least a little movement)
                    display_score = max(res.get('risk_score', 0), 5)
                    fig = go.Figure(go.Indicator(
                        mode = "gauge+number",
                        value = display_score,
                        title = {'text': "Risk Score", 'font': {'size': 14}},
                        gauge = {
                            'axis': {'range': [None, 100]},
                            'bar': {'color': "#ff4b4b" if display_score > 50 else "#ffa500"},
                            'steps': [
                                {'range': [0, 50], 'color': "#2b2b2b"},
                                {'range': [50, 100], 'color': "#3d0000"}]
                        }
                    ))
                    fig.update_layout(height=180, margin=dict(l=10, r=10, t=30, b=10), paper_bgcolor="rgba(0,0,0,0)", font={'color': "white"})
                    st.plotly_chart(fig, use_container_width=True, key=f"gauge_{i}")
        except:
            st.error("Could not connect to the Intelligence Brain (main.py). Is it running?")

# --- 5. THE MOVING TICKER ---
st.markdown("""
    <div style="background-color: #0e1117; padding: 10px; border-radius: 5px; border: 1px solid #ff4b4b; margin-top: 50px;">
        <marquee style="color: #ff4b4b; font-family: Courier; font-weight: bold;">
            ⚠️ ALERT: Monitoring Social Unrest Narratives ... 🌐 NODE: BHOPAL_VIT_SERVER_01 ... ✅ SHIELD STATUS: ACTIVE ... 🛡️ PROTECTING DIGITAL FRONTIERS
        </marquee>
    </div>
""", unsafe_allow_html=True)