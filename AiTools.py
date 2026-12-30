
from bs4 import BeautifulSoup
import requests
import langchain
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


def GetCompanyInfo(WebsiteURL:str):
    Context = GetCompanyPage(WebsiteURL)
        
    
    
    return 
    
    
print(GetCompanyInfo("https://dblspc.com"))