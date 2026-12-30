
from bs4 import BeautifulSoup
import requests
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain.tools import tool
from langchain.chat_models import init_chat_model


import os
from dotenv import load_dotenv
load_dotenv()

def GetCompanyPage(WebsiteURL:str):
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


@tool
def GetCompanyInfo(WebsiteURL:str):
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
    
    prompt = ChatPromptTemplate.from_template(
    """you are a tool to extract company information from a website,
    the following context is provided:
    {info} 
     The user already has the company name, number of employees, and buisness type,
     extract any additional relevant information you can find and present it concisely.
     """)
     
    model = init_chat_model(model="gemma-4-31b-it" , model_provider = "google_genai")
    parser = StrOutputParser()

    chain = prompt | model | parser

    result = chain.invoke({"info": Context})

    return result


    
    
    
print(GetCompanyInfo.invoke({"WebsiteURL": "https://dblspc.com"}))