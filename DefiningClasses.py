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
        questions: dict | None = None
    ):
        self.name = name
        self.score = score
        self.AIstatement = AIstatement
        self.questions = questions or []



class Form:
    def __init__(
        self,
        report_date: str,
        client_name: str,
        Industry: str,
        NumEmployees: int,
        BiggestGoal:str,
        TimeFrame: str,
        finalVerdict: str,
        areas: list[Area],
        
    ):
        self.report_date = report_date
        self.client_name = client_name
        self.Industry = Industry
        self.NumEmployees = NumEmployees
        self.BiggestGoal = BiggestGoal
        self.TimeFrame = TimeFrame
        self.areas = areas
        self.finalVerdict = finalVerdict


