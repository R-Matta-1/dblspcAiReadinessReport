from enum import Enum
from pydantic import BaseModel

class AreaType(Enum):
    BDAndSales = "Business Development & Sales"
    ProductionWorkflow = "Production and Workflow"
    ClientExperience = "Client Experience"
    BackOffice = "Back Office"
    DataAndGovernance = "Data And Governance"



class Area(BaseModel):
    name: str
    score: int = 0
    AIstatement: str = "" # 2-3 sentences
#   AIquickWin: str = "" # 1-2 sentences
    questions: dict | None = None # {Question: Awnser }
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
    AIquickWin: str = "" # 
    Industry: str
    NumEmployees: str
    QuickWins: list[str] = []
    BiggestGoal: str
    TimeFrame: str
    finalVerdict: str
    areas: list[Area]




# Test data for testing, you can import this to test agents or reports


test_form = Form(
    report_date="December 29, 2026",
    client_name="Something Manufacturing LLC",
    website_url="https://www.example.com",
    ClientInfoFromWebsite="Sample client info from website",
    Industry="Manufacturing",
    NumEmployees="42",
    QuickWins=["Improve operational efficiency and reduce administrative overhead.", "some other thing"],
    BiggestGoal = "Profits",
    TimeFrame="6 months",
    finalVerdict=(
        "Northstar Manufacturing has a strong foundation for AI adoption, "
        "particularly in production workflows and back-office operations. "
        "Several opportunities exist to reduce repetitive tasks, improve "
        "data accessibility, and streamline communication. We recommend "
        "starting with low-risk automation projects before expanding into "
        "more advanced AI integrations."
    ),
    areas=[
        Area(
            name=AreaType.BDAndSales.value,
            score=65,
            AIstatement=(
                "The business relies heavily on manual customer outreach "
                "and traditional sales processes. There is an opportunity "
                "to use AI to improve lead qualification and customer follow-ups."
            ),
            questions={
                "How are new leads currently generated?": "Manual outreach and referrals",
                "Is customer information centralized?": "Partially",
                "Are follow-ups automated?": "No"
            }
        ),

        Area(
            name=AreaType.ProductionWorkflow.value,
            score=80,
            AIstatement=(
                "Production processes are relatively well documented, "
                "but scheduling and reporting still involve considerable "
                "manual work."
            ),
            
            questions={
                "Are production workflows documented?": "Yes",
                "Is scheduling automated?": "Partially",
                "Are production metrics tracked digitally?": "Yes"
            }
        ),

        Area(
            name=AreaType.ClientExperience.value,
            score=45,
            AIstatement=(
                "Customer support is primarily handled by employees "
                "through email and telephone. Response times could "
                "be improved through AI-assisted support."
            ),
            
            questions={
                "Do customers have access to self-service support?": "No",
                "Are customer inquiries tracked?": "Yes",
                "Is customer feedback analyzed?": "Rarely"
            }
        ),

        Area(
            name=AreaType.BackOffice.value,
            score=90,
            AIstatement=(
                "Administrative operations contain several repetitive "
                "tasks that are strong candidates for automation. "
                "Existing digital systems provide a good starting point."
            ),

            questions={
                "Are invoices processed digitally?": "Yes",
                "Are documents stored centrally?": "Yes",
                "Are repetitive administrative tasks automated?": "Partially"
            }
        ),

        Area(
            name=AreaType.DataAndGovernance.value,
            score=35,
            AIstatement=(
                "Data management practices need improvement before "
                "larger AI implementations can be introduced. "
                "Access controls and data governance policies are limited."
            ),
            questions={
                "Is there a centralized data repository?": "Partially",
                "Are data access permissions documented?": "No",
                "Are data retention policies established?": "No"
            }
        )
    ]
)