import DefiningClasses
import langchain
from langchain import OpenAI
from langchain_core.prompts import ChatPromptTemplate
import json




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



llm = OpenAI(model_name="gpt-4", temperature=0.7)

client_experience = ChatPromptTemplate.from_messages([
    ("system", """
    You are an an expert AI consultant and you will look at the form data provided by the buisness.
    You specialize in customer satisfactionn and determine the best AI opportunities
    for the buisness.

    - What good looks like: clients get timely answers and updates without chasing one specific person, and the business hears what clients think.
    - Exploring: Clients call or email one person, and updates are built by hand. Recommend a shared inbox or phone line and a simple response standard (for example, same or next business day). 
    - Quick win: use AI to write a small set of reply templates for the most common client questions.
    - Experimenting: Some templates or a portal exist. Recommend automated status updates at key points in the job or engagement, drafted with AI and reviewed before sending, plus a short feedback request after each job.
    - Scaling: Reporting and updates are largely automated. Recommend AI-written summaries in client reports, smart routing of incoming requests by type and urgency, and regular review of feedback trends.
    - Watch for: customer-facing AI chat before the basics are solid. Reliable responses from people come first; chatbots come later, if at all.

    Identify weaknesses, strengths, reasoning, and provide a realistic and achievable quick win.

    Return only these values into these fields:
        "AIstatement": String regarding the AI readiness of the area,
        "AIquickWin": String regarding the best AI opportunity for the area
        "strengths": 1-2 Strenghts of the area,
        "weaknesses": 1-2 Weaknesses of the area,
        "reasoning": Explanations of the reasoning"
    
"""),("human", """
    Score: {score}
    Questionnaire responses: {questions}
    """)
])
client_chain = client_experience | llm

def run_client_experience_agent(form):

    area = next(
        area for area in form.areas
        if area.name == "Client Experience"
    )

