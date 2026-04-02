import streamlit as st
import streamlit.components.v1 as components

# Set the page to wide mode to accommodate the large Power BI width (1140px)
st.set_page_config(page_title="DNSTB Report", layout="wide")

st.title("📊 DNSTB Report v0.9")

# Your specific Power BI Embed Code
power_bi_html = """
<iframe 
    title="DNSTB Report v0.9" 
    width="1140" 
    height="541.25" 
    src="https://app.powerbi.com/reportEmbed?reportId=a5b29fa6-5367-4652-ae21-174fa6b2da34&autoAuth=true" 
    frameborder="0" 
    allowFullScreen="true">
</iframe>
"""

# Display the frame
# We set the height slightly larger than the iframe (600) to avoid double scrollbars
components.html(power_bi_html, height=600)

st.caption("Internal Report - Power BI Integration")
