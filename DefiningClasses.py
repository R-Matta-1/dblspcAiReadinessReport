from enum import Enum
from pydantic import BaseModel

class AreaType(Enum):
    BDAndSales = "Business Development & Sales"
    ProductionWorkflow = "Production and Workflow"
    ClientExperience = "Client Experience"
    BackOffice = "Back Office"
    DataAndGovernance = "Data And Governance"
    CustomArea = "Company-Specific Assessment"



class Area(BaseModel):
    name: str
    score: int = 0
    AIstatement: str = "" # 2-3 sentences
    questions: dict | None = None # {Question: {awnser: Score} }
    questionAwnser: dict | None = None # {Question: Awnser }
    strengths: list[str] | None = None
    weaknesses: list[str] | None = None
    reasoning: str = ""

    def __init__(self, **data):
        super().__init__(**data)
        self.questions = self.questions or {}
        self.strengths = self.strengths or []
        self.weaknesses = self.weaknesses or []



class Form(BaseModel):
    report_date: str
    client_name: str
    website_url: str
    ClientInfoFromWebsite: str
    Industry: str
    NumEmployees: int
    QuickWins: list[str] = []
    BiggestGoal: str
    TimeFrame: str
    finalVerdict: str
    areas: list[Area]




# Test data for testing, you can import this to test agents or reports
test_form = Form(
    report_date="Short, date format YYYY-MM-DD",
    client_name="Short, company name",
    website_url="Short, valid website URL",

    ClientInfoFromWebsite="Medium size, 6 lines defining company",

    Industry="Short, industry name",
    NumEmployees=45,

    QuickWins=[
        "Short, 1 sentence describing quick win #1",
        "Short, 1 sentence describing quick win #2",
    ],

    BiggestGoal="Short, 1 sentence defining company goal",
    TimeFrame="Short, estimated implementation timeframe",

    finalVerdict="Medium size, 2-4 sentences summarizing AI readiness",

    areas=[
        Area(
            name=AreaType.BDAndSales,
            score=7,
            AIstatement="Short, 2-3 sentences summarizing this area's AI readiness",
            questions={
                "Question 1": {
                    "Bad answer": 0,
                    "Good answer": 1,
                },
                "Question 2": {
                    "Bad answer": 0,
                    "Good answer": 1,
                },
            },
            questionAwnser={
                "Question 1": "Good answer",
                "Question 2": "Bad answer",
            },
            strengths=[
                "Short, 1 sentence describing strength",
                "Short, 1 sentence describing strength",
            ],
            weaknesses=[
                "Short, 1 sentence describing weakness",
                "Short, 1 sentence describing weakness",
            ],
            reasoning="Short, 2-3 sentences explaining the score",
        ),

        Area(
            name=AreaType.ProductionWorkflow,
            score=8,
            AIstatement="Short, 2-3 sentences summarizing this area's AI readiness",
            questions={
                "Question 1": {
                    "Bad answer": 0,
                    "Good answer": 1,
                },
                "Question 2": {
                    "Bad answer": 0,
                    "Good answer": 1,
                },
            },
            questionAwnser={
                "Question 1": "Good answer",
                "Question 2": "Good answer",
            },
            strengths=[
                "Short, 1 sentence describing strength",
                "Short, 1 sentence describing strength",
            ],
            weaknesses=[
                "Short, 1 sentence describing weakness",
                "Short, 1 sentence describing weakness",
            ],
            reasoning="Short, 2-3 sentences explaining the score",
        ),

        Area(
            name=AreaType.ClientExperience,
            score=6,
            AIstatement="Short, 2-3 sentences summarizing this area's AI readiness",
            questions={
                "Question 1": {
                    "Bad answer": 0,
                    "Good answer": 1,
                },
                "Question 2": {
                    "Bad answer": 0,
                    "Good answer": 1,
                },
            },
            questionAwnser={
                "Question 1": "Bad answer",
                "Question 2": "Good answer",
            },
            strengths=[
                "Short, 1 sentence describing strength",
                "Short, 1 sentence describing strength",
            ],
            weaknesses=[
                "Short, 1 sentence describing weakness",
                "Short, 1 sentence describing weakness",
            ],
            reasoning="Short, 2-3 sentences explaining the score",
        ),

        Area(
            name=AreaType.BackOffice,
            score=9,
            AIstatement="Short, 2-3 sentences summarizing this area's AI readiness",
            questions={
                "Question 1": {
                    "Bad answer": 0,
                    "Good answer": 1,
                },
                "Question 2": {
                    "Bad answer": 0,
                    "Good answer": 1,
                },
            },
            questionAwnser={
                "Question 1": "Good answer",
                "Question 2": "Good answer",
            },
            strengths=[
                "Short, 1 sentence describing strength",
                "Short, 1 sentence describing strength",
            ],
            weaknesses=[
                "Short, 1 sentence describing weakness",
                "Short, 1 sentence describing weakness",
            ],
            reasoning="Short, 2-3 sentences explaining the score",
        ),

        Area(
            name=AreaType.DataAndGovernance,
            score=5,
            AIstatement="Short, 2-3 sentences summarizing this area's AI readiness",
            questions={
                "Question 1": {
                    "Bad answer": 0,
                    "Good answer": 1,
                },
                "Question 2": {
                    "Bad answer": 0,
                    "Good answer": 1,
                },
            },
            questionAwnser={
                "Question 1": "Bad answer",
                "Question 2": "Good answer",
            },
            strengths=[
                "Short, 1 sentence describing strength",
                "Short, 1 sentence describing strength",
            ],
            weaknesses=[
                "Short, 1 sentence describing weakness",
                "Short, 1 sentence describing weakness",
            ],
            reasoning="Short, 2-3 sentences explaining the score",
        ),

        Area(
            name=AreaType.CustomArea,
            score=7,
            AIstatement="Short, 2-3 sentences summarizing this company's custom assessment",
            questions={
                "Question 1": {
                    "Bad answer": 0,
                    "Good answer": 1,
                },
                "Question 2": {
                    "Bad answer": 0,
                    "Good answer": 1,
                },
            },
            questionAwnser={
                "Question 1": "Good answer",
                "Question 2": "Bad answer",
            },
            strengths=[
                "Short, 1 sentence describing strength",
                "Short, 1 sentence describing strength",
            ],
            weaknesses=[
                "Short, 1 sentence describing weakness",
                "Short, 1 sentence describing weakness",
            ],
            reasoning="Short, 2-3 sentences explaining the score",
        ),
    ],
)