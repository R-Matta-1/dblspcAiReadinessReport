import json
import AgenticResponder
import streamlit as st
from scoringcriteria import ScoringCriteria


#browser tab title, icon, layout
st.set_page_config(
    page_title = "DBLSPC AI Readiness Quick Check",
    page_icon = "🤖",
    layout = "wide"
)

#header with logo and title
col1, col2 = st.columns([1, 4], gap="small")
with col1:
  st.image(
  "images/dblspclogo.png",
  width=300,
  )
with col2:
  st.title("- DBLSPC AI Readiness Quick Check")

# subheader with description
st.subheader("""
Evaluate your organization's AI readiness through a guided assessment covering key areas of AI adoption. Based on your responses, receive tailored recommendations to help your business identify opportunities, address gaps, and take the next steps toward successfully integrating AI.
             """)

