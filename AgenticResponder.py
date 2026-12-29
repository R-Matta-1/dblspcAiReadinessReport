import Subagent


def GenerateTemplate(JsonFormResponse):
    AgentResponse = Subagent.BuisnessDevelopment("bla bla")
    PDF = f"This is a PDF I am generating + {AgentResponse}"
    return JsonFormResponse + PDF + "hellO! I am the ai agnet. ps: this should return a link to a pdf in the ffuture"