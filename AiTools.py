
import json

from bs4 import BeautifulSoup
import requests
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from DefiningClasses import Area , AreaType , Form, test_form
from pydantic import BaseModel , Field
import os
from dotenv import load_dotenv

load_dotenv()
model = init_chat_model(model="gemma-4-31b-it" , model_provider = "google_genai")


def GetCompanyPage(WebsiteURL:str ):
    try:
        response = requests.get(WebsiteURL)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            return {
                "title": soup.title.string if soup.title else "",
                "meta_description": soup.find("meta", {"name": "description"})["content"]
                if soup.find("meta", {"name": "description"}) else "",
                "h1": soup.find("h1").get_text() if soup.find("h1") else "",
                "text": soup.get_text() if soup else "",
            }
        else:
            raise Exception(f"Failed to fetch website, status code: {response.status_code}")
    except Exception as e:
        return {"error": str(e)}



def GetCompanyInfo(WebsiteURL:str,  form: Form):
    """
    Extracts additional company information from a company's website.

    Args:
        WebsiteURL (str): The URL of the company's website.

    Returns:
        str: A concise summary of relevant company information
             extracted from the website, excluding information
             the user already possesses (company name,
             employee count, and business type).

    Process:
        1. Retrieves the company's webpage content using GetCompanyPage.
        2. Passes the extracted context to a LangChain prompt.
        3. Uses Gemma 4 31B to identify additional relevant
           company information.
        4. Parses and returns the model's response as a string.
    """
    Context = GetCompanyPage(WebsiteURL)
    
    if "error" in Context:
        Context =  f"""Error fetching company page: {Context['error']} Note in your response that the company page could not be retrieved.
    Keep in mind that scraping tools could have been banned and sermise information from the buisness through their name and other information
    """
    
    prompt = ChatPromptTemplate.from_template(
    """you are a tool to extract company information from a website,
    the following is the extracted company page content:
    ``` 
    {info} 
    ```
     The user already has the client name, industry, num employees, which is available here
     ```
     {existing_info}
     ```
     extract any additional relevant information you can find and present it concisely.
     """)
     
    parser = StrOutputParser()

    chain = prompt | model | parser

    result = chain.invoke({"info": Context, "existing_info": f"Client Name: {form.client_name}\nIndustry: {form.Industry}\nNumber of Employees: {form.num_employees}" })

    return result





# The following classes and functions are used to generate custom questions and areas based on the company's AI readiness.
class CustomGeneratedQuestion(BaseModel):
    question: str = Field(description="The question to be asked")
    answers: list[str] = Field(
        description="Possible answers, ordered from least to most AI-ready"
    )

class CustomGeneratedQuestions(BaseModel):
    questions: list[CustomGeneratedQuestion] = Field(min_length=3, max_length=4)


question_prompt = ChatPromptTemplate.from_template(
    "Write 3-4 multiple choice questions assessing this company's AI readiness, "
    "specific to the context below.\n\n<context>\n{context}\n</context>"
)
question_chain = question_prompt | model.with_structured_output(CustomGeneratedQuestions)


# Gets a form and returns a custom area
def GenerateCustomArea(form: Form):

    context = json.dumps({
        "client_name": form.client_name,
        "industry": form.Industry,
        "num_employees": form.NumEmployees,
        "InfoFromWebsite": form.ClientInfoFromWebsite,
        "Previous Awnsers": {
            a.name: a.questionAwnser for a in form.areas if a.questionAwnser
            },
      
    },   indent=2 ) 

    result = question_chain.invoke({"context": context})

    questions = {
        q.question: {answer: score for score, answer in enumerate(q.answers)}
        for q in result.questions
    }

    return Area(
        name=AreaType.CustomArea,
        score=0,
        AIstatement="",
        questions=questions,
        questionAwnser={}
    )
    

print(GenerateCustomArea(test_form))


#print(GetCompanyInfo("https://dblspc.com"))

