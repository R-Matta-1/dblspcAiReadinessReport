from enum import Enum


class AreaType(Enum):
    BDAndSales = "Buisness Development & Sales"
    ProductionWorkflow = "Production and Workflow"
    ClientExperience = "Client Experience"
    BackOffice = "Back Office"
    DataAndGovernance = "Data And Governance"

class Area:
    def __init__(
        self,
        name: str,
        score: int = 0,
        AIstatement: str = "",
        AIquickWin: str = "",
        questions: dict | None = None,
        strengths: list[str] | None = None,
        weaknesses: list[str] | None = None,
        reasoning: str = ""
    ):
        self.name = name
        self.score = score
        self.AIstatement = AIstatement
        self.questions = questions or {}
        self.strengths = strengths or []
        self.weaknesses = weaknesses or []
        self.reasoning = reasoning
        self.AIquickWin = AIquickWin



class Form:
    def __init__(
        self,
        report_date: str,
        client_name: str,
        website_url: "WebsiteURL",
        ClientInfoFromWebsite: str,
        Industry: str,
        NumEmployees: int,
        QuickWins:str,
        TimeFrame: str,
        finalVerdict: str,
        areas: list[Area],
        
    ):
        self.report_date = report_date
        self.client_name = client_name
        self.website_url = website_url
        self.Industry = Industry
        self.NumEmployees = NumEmployees
        self.QuickWins = QuickWins
        self.TimeFrame = TimeFrame
        self.areas = areas
        self.finalVerdict = finalVerdict
        self.ClientInfoFromWebsite = ClientInfoFromWebsite




# Test data for testing, you can import this to test agents or reports


test_form = Form(
    report_date="December 29, 2026",
    client_name="Something Manufacturing LLC",
    website_url="https://www.example.com",
    ClientInfoFromWebsite="Sample client info from website",
    Industry="Manufacturing",
    NumEmployees=42,
    QuickWins="Improve operational efficiency and reduce administrative overhead.",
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
            AIquickWin=(
                "Implement an AI-assisted email drafting system for sales "
                "representatives."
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
            AIquickWin=(
                "Use automated reporting to summarize daily production "
                "metrics and identify workflow bottlenecks."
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
            AIquickWin=(
                "Introduce an internal AI knowledge assistant to help "
                "employees answer common customer questions."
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
            AIquickWin=(
                "Automate invoice processing and document classification "
                "using an AI-assisted workflow."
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
            AIquickWin=(
                "Establish a centralized document repository with "
                "consistent naming conventions and access permissions."
            ),
            questions={
                "Is there a centralized data repository?": "Partially",
                "Are data access permissions documented?": "No",
                "Are data retention policies established?": "No"
            }
        )
    ]
)