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
import AiTools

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
    llm: Optional[BaseChatModel] = None,
):
    """
    Populate AI insights on a Form, or return an agent definition dict when form is None.
    """
    if form is not None:
        active_llm = llm or build_chat_model(model=AiTools.model or None)
        run_bd_and_sales_agent(form, llm=active_llm)
        run_client_experience_agent(form, llm=active_llm)
        run_back_office_agent(form, llm=active_llm)
        run_production_workflow_agent(form, llm=active_llm)
        run_data_and_governance_agent(form, llm=active_llm)

        run_final_agent(form, llm=active_llm)

        handled_areas = {
            DefiningClasses.AreaType.BDAndSales.value,
            DefiningClasses.AreaType.ClientExperience.value,
            DefiningClasses.AreaType.BackOffice.value,
            DefiningClasses.AreaType.ProductionWorkflow.value,
            DefiningClasses.AreaType.DataAndGovernance.value,
        }

        for area in form.areas:
            if getattr(area, "name", "") not in handled_areas:
                area.AIstatement = area.AIstatement or "Your AI statement goes here"

        form.QuickWins = form.QuickWins or "Your biggest AI opportunity goes here"
        form.finalVerdict = form.finalVerdict or "Your final AI readiness verdict goes here"
        return form

    return {
        "name": name,
        "instructions": instructions,
        "model": model,
    }
#----------- BD AND SALES (START) -----------

class BDAndSalesOutput(BaseModel):
    AIstatement: str = Field(description="AI readiness summary for Business Development & Sales.")
    strengths: list[str] = Field(description="1-2 strengths of the area.")
    weaknesses: list[str] = Field(description="1-2 weaknesses of the area.")
    reasoning: str = Field(description="Explanation grounded in score and responses.")

def run_bd_and_sales_agent(
    form: DefiningClasses.Form,
    llm: Optional[BaseChatModel] = None,
) -> Optional[BDAndSalesOutput]:
    area = next(
        (a for a in form.areas if getattr(a, "name", "") == "Business Development & Sales"),
        None,
    )
    if area is None:
        return None
    #bd and sales prompt template
    bd_and_sales = ChatPromptTemplate.from_template(
        """
        You are an expert AI consultant evaluating a business's Business Development & Sales readiness.

        - What good looks like: every lead is captured in one place, followed up on time, and prioritized by fit, so the owner isn't the bottleneck for growth.
        - Exploring: Leads live in inboxes, notebooks, or memory, and follow-up depends on who remembers. Recommend getting every lead into one simple CRM before any AI. A CRM the team actually uses beats a powerful one nobody opens.
        - Experimenting: A CRM or spreadsheet exists but is used unevenly, and proposals are rebuilt each time. Recommend a shared proposal and quote template library, with AI drafting first versions from the template and the prospect's details. Add written criteria for which leads get attention first.
        - Scaling: The CRM is used consistently. Recommend lead scoring based on the business's own closed deals, automated follow-up sequences, and AI-assisted prospect research before first calls. Keep a person reviewing anything sent to a prospect.
        - Watch for: owners who want AI to "find more leads" before they can track the ones they already get. Fix tracking first.

        You will utilize this {info} to determine the business's Business Development & Sales readiness score.
        """
    )

    #bd and sales agent chain
    chain = bd_and_sales | (llm or build_chat_model()).with_structured_output(BDAndSalesOutput)
    #bd and sales agent chain invocation
    score = getattr(area, "score", 0)
    questions = getattr(area, "questions", getattr(area, "__dict__", {}))
    info_payload = {
        "company": getattr(form, "client_name", ""),
        "industry": getattr(form, "Industry", ""),
        "score": score,
        "questions": questions,
    }

    result: BDAndSalesOutput = chain.invoke({"info": info_payload})

    area.AIstatement = result.AIstatement
    area.strengths = result.strengths
    area.weaknesses = result.weaknesses
    area.reasoning = result.reasoning
    return result

#----------- BD AND SALES (END) -----------

#----------- BACK OFFICE (START) -----------

class BackOfficeOutput(BaseModel):
    AIstatement: str = Field(description="AI readiness summary for Back Office.")
    strengths: list[str] = Field(description="1-2 strengths of the area.")
    weaknesses: list[str] = Field(description="1-2 weaknesses of the area.")
    reasoning: str = Field(description="Explanation grounded in score and responses.")

def run_back_office_agent(
    form: DefiningClasses.Form,
    llm: Optional[BaseChatModel] = None,
) -> Optional[BackOfficeOutput]:
    area = next(
        (a for a in form.areas if getattr(a, "name", "") == "Back Office"),
        None,
    )
    if area is None:
        return None
    #back office prompt template
    back_office = ChatPromptTemplate.from_template(
        """
        You are an expert AI consultant evaluating a business's Back Office readiness.

        - What good looks like: the business has clear, documented processes for finance, HR, and operations, and uses automation or AI to handle repetitive tasks.
        - Exploring: Processes are inconsistent or undocumented. Recommend documenting key processes first before considering AI.
        - Experimenting: Some processes are documented and some automation exists. Recommend expanding documentation and using AI to assist with repetitive tasks.
        - Scaling: Most processes are documented and automated. Recommend integrating AI into workflows for efficiency and accuracy.
        - Watch for: automating broken processes. Ensure processes are optimized before applying AI.

        You will utilize this {info} to determine the business's Back Office readiness score.
        """
    )

    #back office agent chain
    chain = back_office | (llm or build_chat_model()).with_structured_output(BackOfficeOutput)
    #back office agent chain invocation
    score = getattr(area, "score", 0)
    questions = getattr(area, "questions", getattr(area, "__dict__", {}))
    info_payload = {
        "company": getattr(form, "client_name", ""),
        "industry": getattr(form, "Industry", ""),
        "score": score,
        "questions": questions,
    }

    result: BackOfficeOutput = chain.invoke({"info": info_payload})

    area.AIstatement = result.AIstatement
    area.strengths = result.strengths
    area.weaknesses = result.weaknesses
    area.reasoning = result.reasoning
    return result

#----------- BACK OFFICE (END) -----------

#----------- Production and Workflow (START) -----------

class ProductionWorkflowOutput(BaseModel):
    AIstatement: str = Field(description="AI readiness summary for Production and Workflow.")
    strengths: list[str] = Field(description="1-2 strengths of the area.")
    weaknesses: list[str] = Field(description="1-2 weaknesses of the area.")
    reasoning: str = Field(description="Explanation grounded in score and responses.")

def run_production_workflow_agent(
    form: DefiningClasses.Form,
    llm: Optional[BaseChatModel] = None,
) -> Optional[ProductionWorkflowOutput]:
    area = next(
        (a for a in form.areas if getattr(a, "name", "") == "Production and Workflow"),
        None,
    )
    if area is None:
        return None
    #production and workflow prompt template
    production_workflow = ChatPromptTemplate.from_template(
        """
        You are an expert AI consultant evaluating a business's Production and Workflow readiness.

        - What good looks like: the team's core work is written down, repetitive tasks are handled by templates, automation, or AI, and people spend their time on work that needs judgment.
        - Exploring: Processes live in people's heads and repetitive work is fully manual. Recommend writing down the top five processes first, step by step. AI can't help with a process nobody can describe. 
        - Experimenting: Some templates and automation exist, and a few people use AI on their own. Recommend turning individual AI use into shared, repeatable workflows: one prompt library the whole team uses, and one or two tasks moved fully to AI-assisted drafting with review. Start tracking time on the tasks being changed so results can be measured.
        - Scaling: AI is part of daily work. Recommend connecting tools so work passes between them without retyping, and automating multi-step workflows (intake to job to invoice) with people approving key steps.
        - Watch for: automating a broken process. If the steps are unclear or inconsistent, document and simplify before automating.

        You will utilize this {info} to determine the business's Production and Workflow readiness score.
        """
    )

    #production and workflow agent chain
    chain = production_workflow | (llm or build_chat_model()).with_structured_output(ProductionWorkflowOutput)
    #production and workflow agent chain invocation
    score = getattr(area, "score", 0)
    questions = getattr(area, "questions", getattr(area, "__dict__", {}))
    info_payload = {
        "company": getattr(form, "client_name", ""),
        "industry": getattr(form, "Industry", ""),
        "score": score,
        "questions": questions,
    }

    result: ProductionWorkflowOutput = chain.invoke({"info": info_payload})

    area.AIstatement = result.AIstatement
    area.strengths = result.strengths
    area.weaknesses = result.weaknesses
    area.reasoning = result.reasoning
    return result

#----------- Production and Workflow (END) -----------

#----------- CLIENT EXPERIENCE (START) -----------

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
        - Exploring: Clients call or email one person, and updates are built by hand. Recommend a shared inbox or phone line and a simple response standard (for example, same or next business day).
        - Experimenting: Some templates or a portal exist. Recommend automated status updates at key points in the job or engagement, drafted with AI and reviewed before sending, plus a short feedback request after each job.
        - Scaling: . Reporting and updates are largely automated. Recommend AI-written summaries in client reports, smart routing of incoming requests by type and urgency, and regular review of feedback trends.
        - Watch for:  customer-facing AI chat before the basics are solid. Reliable responses from people come first; chatbots come later, if at all.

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

#----------- CLIENT EXPERIENCE (END) -----------

#----------- DATA AND GOVERNANCE (START) -----------

class DataAndGovernanceOutput(BaseModel):
    AIstatement: str = Field(description="AI readiness summary for Data and Governance.")
    strengths: list[str] = Field(description="1-2 strengths of the area.")
    weaknesses: list[str] = Field(description="1-2 weaknesses of the area.")
    reasoning: str = Field(description="Explanation grounded in score and responses.")

def run_data_and_governance_agent(
    form: DefiningClasses.Form,
    llm: Optional[BaseChatModel] = None,
) -> Optional[DataAndGovernanceOutput]:
    area = next(
        (a for a in form.areas if getattr(a, "name", "") == "Data And Governance"),
        None,
    )
    if area is None:
        return None
    #data and governance prompt template
    data_and_governance = ChatPromptTemplate.from_template(
        """
        You are an expert AI consultant evaluating a business's Data and Governance readiness.

        - What good looks like: the team knows which AI tools are approved, what information must never go into them, where business data lives, and who makes technology decisions.
        - Exploring: No rules, and the owner doesn't know who is using what. This always comes first: staff are almost certainly already pasting client information into free AI tools. Recommend a one-page AI use policy covering approved tools, what data is off limits (client personal and financial information, anything regulated), and who to ask. Pair it with one paid, business-grade AI tool so staff have a safe option.
        - Experimenting: Informal guidance exists and data is on a shared drive. Recommend writing the policy down, organizing shared data so each system has an owner, and naming one person (or an outside provider) responsible for technology decisions.
        - Scaling: A policy and approved tools are in place. Recommend short annual training, periodic checks that the policy is followed, and a simple technology plan with a budget.
        - Industry notes: insurance, legal, accounting, healthcare, staffing, and education handle regulated or sensitive personal data, so governance carries more weight there. Recommend these businesses confirm any rules specific to their industry before adopting AI tools.
        - Watch for: governance advice that sounds like a lecture. Frame it as what lets the team use AI confidently, not as a list of restrictions.

        You will utilize this {info} to determine the business's Data and Governance readiness score.
        """
    )

    #data and governance agent chain
    chain = data_and_governance | (llm or build_chat_model()).with_structured_output(DataAndGovernanceOutput)
    #data and governance agent chain invocation
    score = getattr(area, "score", 0)
    questions = getattr(area, "questions", getattr(area, "__dict__", {}))
    info_payload = {
        "company": getattr(form, "client_name", ""),
        "industry": getattr(form, "Industry", ""),
        "score": score,
        "questions": questions,
    }

    result: DataAndGovernanceOutput = chain.invoke({"info": info_payload})

    area.AIstatement = result.AIstatement
    area.strengths = result.strengths
    area.weaknesses = result.weaknesses
    area.reasoning = result.reasoning
    return result

#----------- DATA AND GOVERNANCE (END) -----------

#----------- FINAL AGENT (START) -----------
class finalAgentOutput(BaseModel):
    QuickWins: str = Field(description="Realistic, achievable 30-day quick win with human review.")
    finalVerdict: str = Field(description="Final AI readiness verdict for the business.")


def run_final_agent(
    form: DefiningClasses.Form, 
    llm: Optional[BaseChatModel] = None,
    ) -> Optional[finalAgentOutput]:
    agent_outputs = []
    for area in form.areas:
        agent_outputs.append({
            "name": getattr(area, "name", ""),
            "score": getattr(area, "score", 0),
            "AIstatement": getattr(area, "AIstatement", ""),
            "strengths": getattr(area, "strengths", []),
            "weaknesses": getattr(area, "weaknesses", []),
            "reasoning": getattr(area, "reasoning", ""),
        })
    #final agent prompt template
    final_agent = ChatPromptTemplate.from_template(
        """
        You are an expert in AI Efficiency as readiness. You will go through each category of a buisnesses' AI
        readiness and provide a final verdict and realistic quick wins for the buisness.

        The information from the previous agents and departmental scores will be provided to you here
        <context>
        {agent_outputs}
        </context>

        The companies information will be provided to you here
        <context>
        {info}
        </context>

        Your task 
        - Quick Wins: Identify realistic improvements that can be achieved within 30 days,
        give basic reccomendations on the weaknesses of each department. Provide a summary of quick wins and
        explain how they will improve the overall readiness of each department and the overall readiness of the buisness.


        - Final Verdict: Provide a summary of the overall AI readiness of the business,
        summarize each depaartments AI readiness individually, include the scores of each department, 
        explain the reasoning (strengths and weaknesses) behind the scores of each department, explain
        how all of these together determine/define the buisness' overall AI readiness and give a final verdict
        on the business' overall AI readiness.

        Do not change any scores given to you, and do not make up any information. Base your conclusions
        soley on the information provided to you. If information is missing, note that in your response.
        Keep the verdict detailed but easy to understand for the busiess owner.
        """
    )

    #final agent chain
    chain = final_agent | (llm or build_chat_model()).with_structured_output(finalAgentOutput)
    #final agent chain invocation
    info_payload = {
        "company": getattr(form, "client_name", ""),
        "industry": getattr(form, "Industry", ""),
    }

    result: finalAgentOutput = chain.invoke({"info": info_payload, "agent_outputs": agent_outputs})

    form.QuickWins = result.QuickWins
    form.finalVerdict = result.finalVerdict
    return result
#----------- FINAL AGENT (END) -----------