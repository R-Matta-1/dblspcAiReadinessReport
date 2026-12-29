import scoreChart as sc

class ScoringCriteria:
    
    SalesandBusinessDevelopmentCriteria = {
        "How does your team track and follow up on new leads?": {
            "Memory, email, or word of mouth": 0,
            "A spreadsheet": 1,
            "A CRM the team uses consistently": 2,
            "A CRM with automated follow-ups or lead scoring": 3
        },
        "How are proposals and quotes created?": {
            "From scratch each time": 0,
            "Copy and edit the last one": 1,
            "A shared template library": 2,
            "Templates with automated or AI-assisted drafting": 3
        },
        "How do you research a prospect before a first call?": {
            "We usually don't": 0,
            "A quick look at their website": 1,
            "A standard checklist (website, LinkedIn, news)": 2,
            "Tools or AI pull the research for us": 3
        },
        "How do you decide which leads to focus on?": {
            "First come, first served": 0,
            "The owner decides case by case": 1,
            "Written criteria the team follows": 2,
            "Scoring based on data in our CRM": 3
        }
    }

 

    ProductionAndWorkflowCriteria = {
        "How are repetitive tasks like reports, data entry, and first drafts handled?": {
            "Fully manual": 0,
            "Templates and checklists": 1,
            "Some automation (Zapier, macros)": 2,
            "AI tools are part of daily work": 3
        },
        "How are your core processes documented?": {
            "In people's heads": 0,
            "Some scattered notes": 1,
            "Written procedures for most processes": 2,
            "Procedures kept current in a shared system": 3
        },
        "How does your team use AI tools like ChatGPT, Claude, or Copilot today?": {
            "Not at all": 0,
            "A few people on their own": 1,
            "Some teams use them regularly": 2,
            "Company-provided tools used across teams": 3
        },
        "How do you know where your team's time goes?": {
            "We don't track it": 0,
            "Rough estimates": 1,
            "Time tracking for some work": 2,
            "Consistent time tracking we review regularly": 3
        }
    }

    ClientExperienceCriteria = {
        "How do clients get answers between meetings?": {
            "They call or email one specific person": 0,
            "A shared inbox or phone line": 1,
            "A portal or help docs": 2,
            "Self-service with automated updates or AI chat": 3
        },
        "How do you collect client feedback?": {
            "We don't": 0,
            "Informally, in conversation": 1,
            "Occasional surveys": 2,
            "Regular feedback that we review and act on": 3
        },
        "How are client updates and reports created?": {
            "Built by hand each time": 0,
            "From templates": 1,
            "Dashboards or automated reports": 2,
            "Automated reports with AI-written summaries": 3
        },
        "How fast do you respond to client requests?": {
            "No standard": 0,
            "Within a few days": 1,
            "Same or next business day": 2,
            "Tracked response targets with automatic routing": 3
        }
    }

    BackOfficeCriteria = {
        "How do you handle invoicing, scheduling, and admin?": {
            "Mostly paper or manual": 0,
            "Separate tools that don't connect": 1,
            "Connected software": 2,
            "Connected and largely automated": 3
        },
        "How is your financial data managed?": {
            "Paper or spreadsheets": 0,
            "Accounting software, entered by hand": 1,
            "Accounting software connected to bank and payments": 2,
            "Connected, with automated reporting": 3
        },
        "How are new hires onboarded?": {
            "Ad hoc, whoever is around": 0,
            "A basic checklist": 1,
            "A documented onboarding program": 2,
            "Documented program with self-service training": 3
        },
        "How well do your everyday software tools work together?": {
            "Not sure what we use": 0,
            "Many tools, none connected": 1,
            "Core tools connected": 2,
            "Integrated tools with one source of truth": 3
        }
    }

    DataAndGovernanceCriteria = {
        "Do you have rules for how staff use AI tools?": {
            "No, and we don't know who uses what": 0,
            "Informal guidance": 1,
            "A written policy": 2,
            "A policy, approved tools, and training": 3
        },
        "Where does your business data live?": {
            "Scattered across personal drives and inboxes": 0,
            "A shared drive loosely organized": 1,
            "Organized shared systems": 2,
            "Central systems with clear owners": 3
        },
        "How do you protect sensitive client or customer data?": {
            "No specific process": 0,
            "People are careful, nothing written": 1,
            "Documented access controls": 2,
            "Documented controls plus training and regular checks": 3
        },
        "Who owns technology decisions?": {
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

    @staticmethod
    def showChart(bdScore, pwScore, dgScore, boScore):
        sc.scoreChart(bdScore, pwScore, dgScore, boScore)

# show chart for scores -------
    