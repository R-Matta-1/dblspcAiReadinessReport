from enum import Enum

class AreaType(Enum):
    BDAndSales = "Buisness Development & Sales"
    ProductionWorkflow = "Production and Workflow"
    ClientExperience = "Client Experience"
    BackOffice = "Back Office"
    DataAndGovernance = "Data And Governance"
    Profile = "Profile"

class Area:
    def __init__(
        self,
        name: str,
        score: int = 0,
        AIstatement: str = "",
        questions: list | None = None
    ):
        self.name = name
        self.score = score
        self.AIstatement = AIstatement
        self.questions = questions or []



