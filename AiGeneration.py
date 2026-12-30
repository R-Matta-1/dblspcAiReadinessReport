import DefiningClasses
from AiTools import GetCompanyInfo

    



def AiInsightGeneration(form : DefiningClasses.Form = None, name: str = "", instructions: str = "", model: str = ""):
    """
    Process a Form by populating AI quick wins/statements and form-level insights,
    or define an AI consultant agent when called without a form.
    """
    if form is not None:
        for area in form.areas:
            area.AIquickWin = "You should bla bla bla"
            area.AIstatement = "Your AI statement goes here"

        form.QuickWins = "Your biggest AI opportunity goes here"
        form.finalVerdict = "Your final AI readiness verdict goes here"
        return form

    # Called as an agent definition (no form provided): returns the agent record
    return {
        "name": name,
        "instructions": instructions,
        "model": model
    }


# final agent used to generate the AI insights
# Define the agent name and instructions for what it should do with the form data
# My agent will take all the information from the previous agents and summarize them.

consultant_agent = AiInsightGeneration(
    name =  "Ai Consultant Agent",
    instructions = """
    You are an AI consultant agent that takes in info with different details about a clients company
    You are to summarize each of the areas provided by previous agents and break each section up into paragraphs.
    """,
    model = "gpt-4"
)
