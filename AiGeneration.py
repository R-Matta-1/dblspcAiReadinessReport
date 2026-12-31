import os
from typing import Optional
from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.language_models import BaseChatModel
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain.tools import tool
from langchain.chat_models import init_chat_model

import DefiningClasses

def build_chat_model(provider: Optional[str] = None, model: Optional[str] = None) -> BaseChatModel:
    choice = (provider or os.getenv("LLM_PROVIDER", "gemini")).lower().strip()
    if choice == "openai":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model=model or os.getenv("LLM_MODEL", "gpt-4.1-mini"), temperature=0.2)
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    return ChatGoogleGenerativeAI(
        model=model or os.getenv("LLM_MODEL", "gemini-2.5-flash"),
        temperature=0.2,
        google_api_key=api_key,
    )


def AiInsightGeneration(
    form: Optional[DefiningClasses.Form] = None,
    name: str = "",
    instructions: str = "",
    model: str = "",
    llm: Optional[BaseChatModel] = None,
):
    """
    Populate AI insights on a Form, or return an agent definition dict when form is None.
    """
    if form is not None:
        active_llm = llm or build_chat_model(model=model or None)
        run_client_experience_agent(form, llm=active_llm)

        for area in form.areas:
            if getattr(area, "name", "") != "Client Experience":
                #area.AIquickWin = area.AIquickWin or "You should bla bla bla"
                area.AIstatement = area.AIstatement or "Your AI statement goes here"

        form.QuickWins = form.QuickWins or "Your biggest AI opportunity goes here"
        form.finalVerdict = form.finalVerdict or "Your final AI readiness verdict goes here"
        return form

    return {
        "name": name,
        "instructions": instructions,
        "model": model,
    }

# client experience agent 

# client experience output
class ClientExperienceOutput(BaseModel):
    AIstatement: str = Field(description="AI readiness summary for Client Experience.")
    #-----Not Needed for this implementation-----# BUTTTT ILL KEEP IT FOR NOW JUST IN CASE
            #AIquickWin: str = Field(description="Realistic, achievable 30-day quick win with human review.")
    strengths: list[str] = Field(description="1-2 strengths of the area.")
    weaknesses: list[str] = Field(description="1-2 weaknesses of the area.")
    reasoning: str = Field(description="Explanation grounded in score and responses.")

def run_client_experience_agent(
    form: DefiningClasses.Form,
    llm: Optional[BaseChatModel] = None,
) -> Optional[ClientExperienceOutput]:
    area = next(
        (a for a in form.areas if getattr(a, "name", "") == "Client Experience"),
        None,
    )
    if area is None:
        return None
    #client experience prompt template
    client_experience = ChatPromptTemplate.from_template(
        """
        You are an expert AI consultant evaluating a business's Client Experience readiness.

        - What good looks like: clients get timely answers and updates without chasing one specific person, and the business hears what clients think.
        - Exploring: shared inbox/phone line and a simple response standard first; quick win is AI-drafted reply templates for common questions.
        - Experimenting: automated status updates at key milestones (human-reviewed) plus a short post-job feedback request.
        - Scaling: AI-written report summaries, smart routing, and feedback trend reviews.
        - Watch for: customer-facing AI chat before basics are solid. No pricing or invented vendor names.

        You will utilize this {info} to determine the business's Client Experience readiness score.
        """
    )
    
    #client experience agent chain
    chain = client_experience | (llm or build_chat_model()).with_structured_output(ClientExperienceOutput)
    #client experience agent chain invocation
    score = getattr(area, "score", 0)
    questions = getattr(area, "questions", getattr(area, "__dict__", {}))
    info_payload = {
        "company": getattr(form, "client_name", ""),
        "industry": getattr(form, "Industry", ""),
        "score": score,
        "questions": questions,
    }

    result: ClientExperienceOutput = chain.invoke({"info": info_payload})

    area.AIstatement = result.AIstatement
    #area.AIquickWin = result.AIquickWin
    area.strengths = result.strengths
    area.weaknesses = result.weaknesses
    area.reasoning = result.reasoning
    return result
