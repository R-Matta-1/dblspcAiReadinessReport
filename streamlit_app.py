import json
#import AgenticResponder
import streamlit as st
from scoringcriteria import ScoringCriteria
from DefiningClasses import Form
from datetime import date
class App:
    #initializes app
    def __init__(self):
        st.set_page_config(
        page_title = "DBLSPC AI Readiness Quick Check",
        page_icon = "PDFMaker/Assets/cropped-dblspc-man-white-1-32x32.webp",
        layout = "wide"
        )
        self.createHeader()
        self.createCompanyProfileSection()
        self.createAreasOfFocus()

    #Submit Function
    def submitFunction(self):
        if(self.companyname and self.PF1 and self.PF2 and self.PF3 and self.PF4 and self.PF5):
            #ProfileData = Form(date.today(), self.companyname, self.PF1, self.PF2, self.PF4, )
            st.session_state.profilequestionssubmitted = True

   # def

    #Header with logo and title
    def createHeader(self):
        HeaderImage, HeaderText = st.columns([1, 4], gap="small")
        with HeaderImage:
            st.image(
            "images/dblspclogo.png",
            width=250,
            )
        with HeaderText:
            st.title("- AI Readiness Quick Check")

        # subheader with description
        st.markdown("""
        ##### Evaluate your organization's AI readiness through a guided assessment covering key areas of AI adoption. Based on your responses, receive tailored recommendations to help your business identify opportunities, address gaps, and take the next steps toward successfully integrating AI.
        """)


    #Profile Questions 
    def createCompanyProfileSection(self):
        if "profilequestionssubmitted" not in st.session_state:
            st.session_state.profilequestionssubmitted = False

        if not st.session_state.profilequestionssubmitted:
            PFHeader, PFProgress = st.columns([1,4], gap="small")
            with PFHeader:
                st.subheader("Profile Questions")
            with PFProgress:
                progressBar = st.empty()
            progress = st.empty()
            PFCol1, PFCol2 = st.columns([1, 1], gap = "xsmall")
            with PFCol1:
                self.PF1 = st.selectbox(
                "What industry is your business in?",
                options = [
                    "B2B Services",
                    "Consumer Services",
                    "Trades",
                    "Home Services",
                    "Other"
                ],
                key = "PF1",
                placeholder="Select answer...",
                index = None
                )
            with PFCol2:
                self.PF2 = st.selectbox(
                "What is your business size?",
                options = [
                    "1-9 employees",
                    "10-19 employees",
                    "20-50 employees",
                    "51-100 employees",
                    "100+ employees",
                ],
                placeholder="Select answer...",
                index = None,
                key = "PF2"
                )

            PFCol3, PFCol4 = st.columns([1, 1], gap = "xsmall")

            with PFCol3:
                self.PF3 = st.selectbox(
                    "What is your role?",
                    options = [
                        "Owner or CEO",
                        "Operations",
                        "Sales or Marketing",
                        "Other"
                    ],
                    placeholder="Select answer...",
                    index = None,
                    key = "PF3"
                )
            with PFCol4:
                self.PF4 = st.selectbox(
                    "What is your biggest goal for AI?",
                    options = [
                        "Save time",
                        "Grow sales",
                        "Improve client service",
                        "Reduce costs",
                        "Not sure yet"
                    ],
                    placeholder="Select answer...",
                    index = None,
                    key = "PF4"
                    
                )
            PFCol5, PFColCompanyName = st.columns([1, 1], gap = "xsmall")
            with PFCol5:
                self.PF5 = st.selectbox(
                "When do you want to act?",
                options = [
                    "Within 3 months",
                    "3 to 6 months",
                    "6+ months"
                ],
                index = None,
                placeholder = "Select answer...",
                width = "stretch",
                key = "PF5"
            )
            with PFColCompanyName:
                self.companyname = st.text_input("Enter company name", placeholder="Type Answer...")
            st.space(11)
            if st.button("Submit Profile Questions", type = "primary", on_click=self.submitFunction):
                pass
                    
            

            PFQuestions = [self.PF1, self.PF2, self.PF3, self.PF4, self.PF5]
            progress = sum(1 for answer in PFQuestions if answer is not None) / len(PFQuestions)

            progressBar.progress(progress, text = "Profile Questions are " + str(int(progress*100)) + "% complete")
    
    def createAreasOfFocus(self):
        if "areasoffocussubmitted" not in st.session_state:
            st.session_state.areasoffocus = False
        if not st.session_state.areasoffocus and st.session_state.profilequestionssubmitted:
            st.subheader("Select Areas of Focus")
            with st.container(border = True, width=600):
                self.SBDCheckbox = st.checkbox("Sales and Business Development", value=False, key = "SBDCheckbox")
                self.PWCheckbox = st.checkbox("Production and Workflow", value=False, key = "PWCheckbox")
                self.CECheckbox = st.checkbox("Client Experience", value=False, key = "CECheckbox")
                self.BOCheckbox = st.checkbox("Back Office", value=False, key = "BOCheckbox")
                self.DGCheckbox = st.checkbox("Data and Governance", value=False, key = "DGCheckbox")
            if st.button("Done", type = "primary", on_click=self.submitFunction):
                pass
                    


app = App()