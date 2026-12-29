import pandas as pd
import streamlit as st
from scoringcriteria import ScoringCriteria as SC



def scoreChart(bdScore, pwScore, dgScore, boScore):
    sc = pd.DataFrame(
        {"Critera": [
            "Business Development",
            "Production and Workflow",
            "Data and Governance",
            "Back Office"
            ], 
         "events": [bdScore, pwScore, dgScore, boScore]
         }
        ).set_index("Critera")
    
    st.bar_chart(sc)

"""


bdScore = 100
pwScore = 80
dgScore = 90    
boScore = 70



sc = pd.DataFrame(
    {"day": [
        "Business Development",
        "Production and Workflow",
        "Data and Governance",
        "Back Office"
        ], 
     "events": [bdScore, pwScore, dgScore, boScore]
     }
        ).set_index("day")
st.bar_chart(sc)
"""
