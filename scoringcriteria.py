import scoreChart as sc

class ScoringCriteria:
    
      # Sales and Business Development
    SBDQ1 = "How does your team track and follow up on new leads?"
    SBDQ2 = "How are proposals and quotes created?"
    SBDQ3 = "How do you research a prospect before a first call?"
    SBDQ4 = "How do you decide which leads to focus on?"

    SalesandBusinessDevelopmentQuestions = [
        SBDQ1, SBDQ2, SBDQ3, SBDQ4
    ]

    # Production and Workflow
    PWQ1 = "How are repetitive tasks like reports, data entry, and first drafts handled?"
    PWQ2 = "How are your core processes documented?"
    PWQ3 = "How does your team use AI tools like ChatGPT, Claude, or Copilot today?"
    PWQ4 = "How do you know where your team's time goes?"

    ProductionAndWorkflowQuestions = [
        PWQ1, PWQ2, PWQ3, PWQ4
    ]
        # Client Experience
    CEQ1 = "How do clients get answers between meetings?"
    CEQ2 = "How do you collect client feedback?"
    CEQ3 = "How are client updates and reports created?"
    CEQ4 = "How fast do you respond to client requests?"

    ClientExperienceQuestions = [
        CEQ1, CEQ2, CEQ3, CEQ4
    ]


    # Back Office
    BOQ1 = "How do you handle invoicing, scheduling, and admin?"
    BOQ2 = "How is your financial data managed?"
    BOQ3 = "How are new hires onboarded?"
    BOQ4 = "How well do your everyday software tools work together?"

    BackOfficeQuestions = [
        BOQ1, BOQ2, BOQ3, BOQ4
    ]


    # Data and Governance
    DGQ1 = "Do you have rules for how staff use AI tools?"
    DGQ2 = "Where does your business data live?"
    DGQ3 = "How do you protect sensitive client or customer data?"
    DGQ4 = "Who owns technology decisions?"

    DataAndGovernanceQuestions = [
        DGQ1, DGQ2, DGQ3, DGQ4
    ]
    SalesandBusinessDevelopmentCriteria = {
    SBDQ1: {
        "Memory, email, or word of mouth": 0,
        "A spreadsheet": 1,
        "A CRM the team uses consistently": 2,
        "A CRM with automated follow-ups or lead scoring": 3
    },
    SBDQ2: {
        "From scratch each time": 0,
        "Copy and edit the last one": 1,
        "A shared template library": 2,
        "Templates with automated or AI-assisted drafting": 3
    },
    SBDQ3: {
        "We usually don't": 0,
        "A quick look at their website": 1,
        "A standard checklist (website, LinkedIn, news)": 2,
        "Tools or AI pull the research for us": 3
    },
    SBDQ4: {
        "First come, first served": 0,
        "The owner decides case by case": 1,
        "Written criteria the team follows": 2,
        "Scoring based on data in our CRM": 3
    }
}

    ProductionAndWorkflowCriteria = {
        PWQ1: {
            "Fully manual": 0,
            "Templates and checklists": 1,
            "Some automation (Zapier, macros)": 2,
            "AI tools are part of daily work": 3
        },
        PWQ2: {
            "In people's heads": 0,
            "Some scattered notes": 1,
            "Written procedures for most processes": 2,
            "Procedures kept current in a shared system": 3
        },
        PWQ3: {
            "Not at all": 0,
            "A few people on their own": 1,
            "Some teams use them regularly": 2,
            "Company-provided tools used across teams": 3
        },
        PWQ4: {
            "We don't track it": 0,
            "Rough estimates": 1,
            "Time tracking for some work": 2,
            "Consistent time tracking we review regularly": 3
        }
    }

    ClientExperienceCriteria = {
        CEQ1: {
            "They call or email one specific person": 0,
            "A shared inbox or phone line": 1,
            "A portal or help docs": 2,
            "Self-service with automated updates or AI chat": 3
        },
        CEQ2: {
            "We don't": 0,
            "Informally, in conversation": 1,
            "Occasional surveys": 2,
            "Regular feedback that we review and act on": 3
        },
        CEQ3: {
            "Built by hand each time": 0,
            "From templates": 1,
            "Dashboards or automated reports": 2,
            "Automated reports with AI-written summaries": 3
        },
        CEQ4: {
            "No standard": 0,
            "Within a few days": 1,
            "Same or next business day": 2,
            "Tracked response targets with automatic routing": 3
        }
    }

    BackOfficeCriteria = {
        BOQ1: {
            "Mostly paper or manual": 0,
            "Separate tools that don't connect": 1,
            "Connected software": 2,
            "Connected and largely automated": 3
        },
        BOQ2: {
            "Paper or spreadsheets": 0,
            "Accounting software, entered by hand": 1,
            "Accounting software connected to bank and payments": 2,
            "Connected, with automated reporting": 3
        },
        BOQ3: {
            "Ad hoc, whoever is around": 0,
            "A basic checklist": 1,
            "A documented onboarding program": 2,
            "Documented program with self-service training": 3
        },
        BOQ4: {
            "Not sure what we use": 0,
            "Many tools, none connected": 1,
            "Core tools connected": 2,
            "Integrated tools with one source of truth": 3
        }
    }

    DataAndGovernanceCriteria = {
        DGQ1: {
            "No, and we don't know who uses what": 0,
            "Informal guidance": 1,
            "A written policy": 2,
            "A policy, approved tools, and training": 3
        },
        DGQ2: {
            "Scattered across personal drives and inboxes": 0,
            "A shared drive loosely organized": 1,
            "Organized shared systems": 2,
            "Central systems with clear owners": 3
        },
        DGQ3: {
            "No specific process": 0,
            "People are careful, nothing written": 1,
            "Documented access controls": 2,
            "Documented controls plus training and regular checks": 3
        },
        DGQ4: {
            "No one in particular": 0,
            "The owner, when something comes up": 1,
            "A designated person or IT provider": 2,
            "A technology plan with a set budget": 3
        }
    }


      


    
    #question holds the value of the answer
    @staticmethod
    def calculateSBDScore(answerList):
            SBDScore = 0
            for i, (question, possibleAnswers) in enumerate(ScoringCriteria.SalesandBusinessDevelopmentCriteria.items()):
                  answer = answerList[i]
                  SBDScore += possibleAnswers[answer]
            return SBDScore

    @staticmethod
    def calculatePWScore(answerList):
            PWScore = 0
            for i, (question, possibleAnswers) in enumerate(ScoringCriteria.ProductionAndWorkflowCriteria.items()):
                  answer = answerList[i]
                  PWScore += possibleAnswers[answer]
            return PWScore

    @staticmethod
    def calculateCEScore(answerList):
            CEScore = 0
            for i, (question, possibleAnswers) in enumerate(ScoringCriteria.ClientExperienceCriteria.items()):
                  answer = answerList[i]
                  CEScore += possibleAnswers[answer]
            return CEScore

    @staticmethod
    def calculateBOScore(answerList):
            BOScore = 0
            for i, (question, possibleAnswers) in enumerate(ScoringCriteria.BackOfficeCriteria.items()):
                  answer = answerList[i]
                  BOScore += possibleAnswers[answer]
            return BOScore
    @staticmethod
    def calculateDGScore(answerList):
            DGScore = 0
            for i, (question, possibleAnswers) in enumerate(ScoringCriteria.DataAndGovernanceCriteria.items()):
                  answer = answerList[i]
                  DGScore += possibleAnswers[answer]
            return DGScore

    @staticmethod
    def calculateTotalScore(SBDScore, PWScore, CEScore, BOScore, DGScore):
           totalScore = (SBDScore / 12)*.25 + (PWScore / 12)*.25 + (CEScore / 12)*.20 + (BOScore / 12)*.1 + (DGScore / 12)*.2
           return totalScore



# show chart for scores -------
    def showChart(bdScore, pwScore, dgScore, boScore):
        sc.scoreChart(bdScore, pwScore, dgScore, boScore)
# show chart for scores -------
    