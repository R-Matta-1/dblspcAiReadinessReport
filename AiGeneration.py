import DefiningClasses
import langchain
from langchain import OpenAI



def AiInsightGeneration(form : DefiningClasses.Form):
    for area in form.areas:
        area.AIquickWin = "You should bla bla bla"
        area.AIstatement = "Your AI statement goes here"
        
        
    form.QuickWins = "Your biggest AI opportunity goes here"
    form.finalVerdict = "Your final AI readiness verdict goes here"
    return form

# if statement that determines which agents will be utilized based on the form data.

# final agent used to generate the AI insights
# Define the agent name and instructions for what it should do with the form data
# My agent will take all the information from the previous agents and summarize them.


                     

