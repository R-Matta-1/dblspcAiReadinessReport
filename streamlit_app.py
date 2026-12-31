import json
#import AgenticResponder
import streamlit as st
from scoringcriteria import ScoringCriteria
from DefiningClasses import Form, Area, AreaType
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
        self.createSurveyQuestions()

    #Submit Function
    def submitFunction(self):
        if (st.session_state.companyname and st.session_state.PF1 and st.session_state.PF2 and st.session_state.PF3 and st.session_state.PF4 and st.session_state.PF5):
            st.session_state.companyProfileData = {
            "companyname": st.session_state.companyname,
            "PF1": st.session_state.PF1,
            "PF2": st.session_state.PF2,
            "PF3": st.session_state.PF3,
            "PF4": st.session_state.PF4,
            "PF5": st.session_state.PF5,
            "websiteurl": st.session_state.websiteurl
            }
            st.session_state.profilequestionssubmitted = True

    def createAreas(self):
        checkboxes = [st.session_state.SBDCheckbox, st.session_state.PWCheckbox, st.session_state.CECheckbox,
                      st.session_state.BOCheckbox, st.session_state.DGCheckbox]
        focusAreas = [AreaType.BDAndSales, AreaType.ProductionWorkflow, AreaType.ClientExperience, AreaType.BackOffice, AreaType.DataAndGovernance]
        st.session_state.chosenAreas = []
        for i in range(len(focusAreas)):
            if checkboxes[i]:
                 st.session_state.chosenAreas.append(focusAreas[i])
        
        st.session_state.chosenAreaObjects = []
        for area in st.session_state.chosenAreas:
            if area == AreaType.BDAndSales:
                questions = ScoringCriteria.SalesandBusinessDevelopmentQuestions
            elif area == AreaType.ProductionWorkflow:
                questions = ScoringCriteria.ProductionAndWorkflowQuestions
            elif area == AreaType.ClientExperience:
                questions = ScoringCriteria.ClientExperienceQuestions
            elif area == AreaType.BackOffice:
                questions = ScoringCriteria.BackOfficeQuestions
            else:
                questions = ScoringCriteria.DataAndGovernanceQuestions
            questionsDict = dict.fromkeys(questions, None)
            st.session_state.chosenAreaObjects.append(
            Area(name=area.value, questions=questionsDict)
            )

    def submitFocus(self):
        checkboxes = [st.session_state.SBDCheckbox, st.session_state.PWCheckbox, st.session_state.CECheckbox,
                      st.session_state.BOCheckbox, st.session_state.DGCheckbox]

        focuscompletion = (sum(1 for checkbox in checkboxes if checkbox)) 
        if focuscompletion >= 3:
            self.createAreas()
            if st.session_state.companyProfileData["websiteurl"]:
                st.session_state.companyProfileForm = Form(
                report_date = str(date.today()),
                client_name = st.session_state.companyProfileData["companyname"],
                Industry = st.session_state.companyProfileData["PF1"],
                NumEmployees=st.session_state.companyProfileData["PF2"],
                BiggestGoal=st.session_state.companyProfileData["PF4"],
                TimeFrame=st.session_state.companyProfileData["PF4"],
                ClientInfoFromWebsite="",
                finalVerdict="",
                areas=st.session_state.chosenAreaObjects,
                website_url = st.session_state.companyProfileData["websiteurl"]
                )
            else:
                st.session_state.companyProfileForm = Form(
                report_date = str(date.today()),
                client_name = st.session_state.companyProfileData["companyname"],
                Industry = st.session_state.companyProfileData["PF1"],
                NumEmployees=st.session_state.companyProfileData["PF2"],
                BiggestGoal=st.session_state.companyProfileData["PF4"],
                ClientInfoFromWebsite="",
                TimeFrame=st.session_state.companyProfileData["PF5"],
                finalVerdict="",
                areas=st.session_state.chosenAreaObjects,
                website_url = ""
            )
            st.session_state.areasoffocussubmitted = True
    
    



        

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
                self.companyname = st.text_input("Enter company name", placeholder="Type Answer...", key = "companyname")

            colWebsiteUrl, colSubmit = st.columns([1,1], gap = "xsmall")
            with colWebsiteUrl:
                self.websiteurl = st.text_input("Enter your website URL (Optional)", placeholder="Type Answer...", key = "websiteurl")
            with colSubmit:
                st.space(11)
                if st.button("Submit Profile Questions", type = "primary", on_click=self.submitFunction):
                    pass
                    
            

            PFQuestions = [self.PF1, self.PF2, self.PF3, self.PF4, self.PF5]
            progress = sum(1 for answer in PFQuestions if answer is not None)
            if(self.companyname is not ""):
                progress += 1
            progress = progress / (len(PFQuestions)+1)


            progressBar.progress(progress, text = "Profile Questions are " + str(int(progress*100)) + "% complete")
    
    #Areas of Focus
    def createAreasOfFocus(self):
        if "areasoffocussubmitted" not in st.session_state:
            st.session_state.areasoffocussubmitted = False
        if not st.session_state.areasoffocussubmitted and st.session_state.profilequestionssubmitted:
            FocusHeaderCol, FocusProgressCol = st.columns([1,3], gap = 'xsmall')
            with FocusHeaderCol:
                st.subheader("Select Areas of Focus")
            with FocusProgressCol:
                focusprogress = st.empty()
            with st.container(border = True, width=600):
                self.SBDCheckbox = st.checkbox("Sales and Business Development", value=False, key = "SBDCheckbox")
                self.PWCheckbox = st.checkbox("Production and Workflow", value=False, key = "PWCheckbox")
                self.CECheckbox = st.checkbox("Client Experience", value=False, key = "CECheckbox")
                self.BOCheckbox = st.checkbox("Back Office", value=False, key = "BOCheckbox")
                self.DGCheckbox = st.checkbox("Data and Governance", value=False, key = "DGCheckbox")
            if st.button("Submit", type = "primary", width = 300, on_click=self.submitFocus):
                pass
            checkboxes = [self.SBDCheckbox, self.PWCheckbox, self.CECheckbox, self.BOCheckbox, self.DGCheckbox]
            focuscompletion = (sum(1 for checkbox in checkboxes if checkbox)) 
            progress = min(focuscompletion / 3, 1.0)
            focusprogress.progress(
                progress,
                text=f"Minimum areas of interest {min(focuscompletion, 3)}/3"
)
                
    
    #Survey Questions
    def createSurveyQuestions(self):
        if "surveyquestionscomplete" not in st.session_state:
            st.session_state.surveyquestionscomplete = False
        if not st.session_state.surveyquestionscomplete and st.session_state.profilequestionssubmitted and st.session_state.areasoffocussubmitted:
            #st.write(vars(st.session_state.companyProfileForm))
            if "currentquestion" not in st.session_state:
                st.session_state.currentquestion = 0
            if "currentsection" not in st.session_state:
                st.session_state.currentsection = 0
            if "SBDAnswerList" not in st.session_state:
                st.session_state.SBDAnswerList = []
            if "PWAnswerList" not in st.session_state:
                st.session_state.PWAnswerList = []
            if "CEAnswerList" not in st.session_state:
                st.session_state.CEAnswerList = []
            if "BOAnswerList" not in st.session_state:
                st.session_state.BOAnswerList = []
            if "DGAnswerList" not in st.session_state:
                st.session_state.DGAnswerList = []
            questions = st.session_state.chosenAreaObjects[st.session_state.currentsection].questions
            questionKeys = list(questions.keys())
            question = questionKeys[st.session_state.currentquestion]
            area = st.session_state.chosenAreaObjects[st.session_state.currentsection].name
            SBDQuestionProgress = len(st.session_state.SBDAnswerList) / len(ScoringCriteria.SalesandBusinessDevelopmentQuestions)
            PWQuestionProgress = len(st.session_state.PWAnswerList) / len(ScoringCriteria.ProductionAndWorkflowQuestions)
            CEAnswerProgress = len(st.session_state.CEAnswerList) / len(ScoringCriteria.ClientExperienceQuestions)
            BOAnswerProgress = len(st.session_state.BOAnswerList) / len(ScoringCriteria.BackOfficeQuestions)
            DGAnswerProgress = len(st.session_state.DGAnswerList) / len(ScoringCriteria.DataAndGovernanceQuestions)
           
            progressbarDict = {}
            progressCols = st.columns(
                len(st.session_state.chosenAreaObjects),
                gap="xsmall"
            )
            for i, areaObject in enumerate(st.session_state.chosenAreaObjects):
                with progressCols[i]:
                    progressbarDict[areaObject.name] = st.empty()
            

                progressValues = {
                AreaType.BDAndSales.value: SBDQuestionProgress,
                AreaType.ProductionWorkflow.value: PWQuestionProgress,
                AreaType.ClientExperience.value: CEAnswerProgress,
                AreaType.BackOffice.value: BOAnswerProgress,
                AreaType.DataAndGovernance.value: DGAnswerProgress
            }

            for areaObject in st.session_state.chosenAreaObjects:
                areaName = areaObject.name

                progressbarDict[areaName].progress(
                    progressValues[areaName],
                    text=f"{areaName}: {int(progressValues[areaName] * 100)}%"
                )
            if area == AreaType.BDAndSales.value:
                criteria = list(ScoringCriteria.SalesandBusinessDevelopmentCriteria.values())
                questionanswers = list(criteria[st.session_state.currentquestion].keys())
                
            elif area == AreaType.ProductionWorkflow.value:
                criteria = list(ScoringCriteria.ProductionAndWorkflowCriteria.values())
                questionanswers = list(criteria[st.session_state.currentquestion].keys())

            elif area == AreaType.ClientExperience.value:
                criteria = list(ScoringCriteria.ClientExperienceCriteria.values())
                questionanswers = list(criteria[st.session_state.currentquestion].keys())

            elif area == AreaType.BackOffice.value:
                criteria = list(ScoringCriteria.BackOfficeCriteria.values())
                questionanswers = list(criteria[st.session_state.currentquestion].keys())

            elif area == AreaType.DataAndGovernance.value:
                criteria = list(ScoringCriteria.DataAndGovernanceCriteria.values())
                questionanswers = list(criteria[st.session_state.currentquestion].keys())

            st.markdown("""
            <style>
            div[data-testid="stRadio"] label p {
                font-size: 19px !important;
            }
            </style>
            """, unsafe_allow_html=True)
            choice = st.radio(
                question,
                questionanswers,
                horizontal=True
            )
            if(st.session_state.currentquestion == len(list(questions.keys()))-1 and st.session_state.currentsection == len(st.session_state.chosenAreaObjects)-1):
                if st.button("Submit Survey", type = "primary", width=300, on_click=self.submitAnswer, args=(area, choice, questions)):
                    pass
            else:
                if st.button("Next Question", type = "primary", width=300, on_click=self.submitAnswer, args=(area, choice, questions)):
                    pass
            


    def submitAnswer(self, area, choice, questions):
        if area == AreaType.BDAndSales.value:
            st.session_state.SBDAnswerList.append(choice)       
        elif area == AreaType.ProductionWorkflow.value:
            st.session_state.PWAnswerList.append(choice)
        elif area == AreaType.ClientExperience.value:
            st.session_state.CEAnswerList.append(choice)
        elif area == AreaType.BackOffice.value:
            st.session_state.BOAnswerList.append(choice)
        elif area == AreaType.DataAndGovernance.value:
            st.session_state.DGAnswerList.append(choice)
        if(st.session_state.currentquestion < len(list(questions.keys()))-1):
            st.session_state.currentquestion += 1
        elif(st.session_state.currentquestion == len(list(questions.keys()))-1 and st.session_state.currentsection < len(st.session_state.chosenAreaObjects)-1):
            st.session_state.currentsection += 1
            st.session_state.currentquestion = 0
        else:
            st.session_state.surveyquestionscomplete = True

                        
        


            

                


    

app = App()