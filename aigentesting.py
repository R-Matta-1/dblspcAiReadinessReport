from __future__ import annotations

import os
from typing import Literal

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pydantic import BaseModel, Field

import DefiningClasses

MODEL_NAME = "gemma-4-31b-it"
EMBEDDING_MODEL = "models/text-embedding-004"
CHROMA_DIR = "./chroma_dblspc_playbook"

QUICK_WIN_LIBRARY = """
B2B services:
- Draft proposals and engagement letters from a shared template (Sales and BD; measure: time per proposal)
- Summarize meeting notes into client follow-up emails (Client Experience; measure: time from meeting to follow-up)
- Draft renewal reminders and quote comparison summaries (Production and Workflow; measure: hours saved per month)
- Turn intake forms into first-draft client documents for review (Production and Workflow; measure: drafting time per matter or client)
- Write first-pass job descriptions and candidate summaries (Production and Workflow; measure: time per placement)

Consumer services:
- Write listing descriptions and social posts from a standard template (Production and Workflow; measure: time per listing or post)
- Automated rebooking reminders and post-visit follow-ups (Client Experience; measure: rebooking rate)
- Personalized win-back messages to inactive customers (Sales and BD; measure: customers who return)
- Turn staff notes into progress updates for customers or parents (Client Experience; measure: time per update, retention)

Trades and home services:
- Reply templates for common inquiries and event or service proposals (Sales and BD; measure: response time to new inquiries)
- Turn inspection notes and photos into written estimates (Sales and BD; measure: time from visit to estimate sent)
- Service plan renewal and seasonal tune-up campaigns (Sales and BD; measure: renewals and booked jobs)
- Review request texts after every completed job (Client Experience; measure: new reviews per month)
- Follow-up messages on estimates that didn't book (Sales and BD; measure: estimates converted)
- Plain-language job summaries on invoices (Client Experience; measure: billing questions received)

Any:
- One-page AI use policy and approved tool list (Data and Governance; measure: policy in place, staff acknowledged)
- One-page new hire checklist from existing onboarding steps (Back Office; measure: time to onboard)
"""

PLAYBOOK_DOCS: list[tuple[str, str]] = [
    (
        "Sales and BD",
        """Playbook: Sales and BD. What good looks like: every lead is captured in one place, followed up on time, and prioritized by fit.
        Exploring (0-39): Leads live in inboxes, notebooks, or memory. Get every lead into one simple CRM before any AI. Quick win: AI follow-up email templates so no inquiry goes unanswered >1 day.
        Experimenting (40-69): Shared proposal/quote template library with AI drafting first versions + written lead prioritization.
        Scaling (70-100): Lead scoring from closed deals, automated follow-up sequences, AI-assisted prospect research with human review.
        Watch for: owners wanting AI to 'find more leads' before tracking existing ones.""",
    ),
    (
        "Production and Workflow",
        """Playbook: Production and Workflow. What good looks like: core work is written down, repetitive tasks use templates/automation/AI, human judgment stays central.
        Exploring (0-39): Document top five processes step by step first. Quick win: 30-day pilot on one high-volume writing task with approved AI and time tracking.
        Experimenting (40-69): Shared prompt library and 1-2 tasks moved to AI-assisted drafting with review.
        Scaling (70-100): Connected tools and multi-step workflow automation with human approvals.
        Watch for: automating a broken or undocumented process.""",
    ),
    (
        "Client Experience",
        """Playbook: Client Experience. What good looks like: timely answers/updates without chasing one person, plus feedback loops.
        Exploring (0-39): Shared inbox/phone line and response SLA. Quick win: reply templates for common client questions.
        Experimenting (40-69): Automated status updates drafted with AI + reviewed before sending, plus short post-job feedback.
        Scaling (70-100): AI-written report summaries, smart routing, regular feedback trend reviews.
        Watch for: customer-facing AI chat before human response basics are solid.""",
    ),
    (
        "Back Office",
        """Playbook: Back Office. What good looks like: invoicing, scheduling, finances, and onboarding on connected software with minimal retyping.
        Exploring (0-39): Standard accounting and scheduling software first. Quick win: one-page new hire checklist from onboarding steps.
        Experimenting (40-69): Connect accounting to bank/payments and link scheduling to invoicing.
        Scaling (70-100): Automated financial reporting with plain-language AI summaries and self-service onboarding.
        Watch for: back office is rarely where to start unless it's a top gap or blocker.""",
    ),
    (
        "Data and Governance",
        """Playbook: Data and Governance. What good looks like: approved AI tools, clear no-go data rules, organized storage, named tech owner.
        Exploring (0-39): Always comes first if <40. One-page AI use policy (approved tools, off-limits regulated/PII data, contact) + one paid business-grade AI tool.
        Experimenting (40-69): Written policy, shared data owners, designated IT/tech decision owner.
        Scaling (70-100): Annual training, periodic policy checks, tech plan with budget.
        Industry notes: insurance, legal, accounting, healthcare, staffing, education require extra care for regulated data.
        Watch for: sounding like a lecture instead of enabling confident, safe AI use.""",
    ),
]


class RecommendationItem(BaseModel):
    area: str
    title: str
    action_and_tool_type: str = Field(
        description="Plain task, type of tool, no vendor names unless in dblspc material, no pricing."
    )
    measurable_outcome: str = Field(description="What to measure and timeframe (e.g., within 30 days).")
    human_review_note: str = Field(description="How a person reviews output before client delivery.")


class AreaAssessment(BaseModel):
    readiness_level: Literal["Exploring", "Experimenting", "Scaling"]
    ai_statement: str
    ai_quick_win: str
    strengths: list[str] = Field(default_factory=list)
    weaknesses: list[str] = Field(default_factory=list)
    reasoning: str


class ReportSynthesis(BaseModel):
    biggest_goal: str
    recommendations: list[RecommendationItem] = Field(min_length=2, max_length=3)
    final_verdict: str


def _canonical_area(name: str) -> str:
    low = name.lower()
    if "business development" in low or "buisness development" in low or "bd" in low or "sales" in low:
        return "Sales and BD"
    if "production" in low or "workflow" in low:
        return "Production and Workflow"
    if "client" in low:
        return "Client Experience"
    if "back office" in low:
        return "Back Office"
    return "Data and Governance"


def _level(score: int) -> Literal["Exploring", "Experimenting", "Scaling"]:
    if score <= 39:
        return "Exploring"
    if score <= 69:
        return "Experimenting"
    return "Scaling"


def _next_step_message(overall_level: Literal["Exploring", "Experimenting", "Scaling"]) -> str:
    if overall_level == "Exploring":
        return (
            "Next step: book a free 30-minute conversation with dblspc to pick your first foundation step, "
            "usually AI ground rules and one 30-day quick win."
        )
    if overall_level == "Experimenting":
        return (
            "Next step: explore AI Enablement Essentials, dblspc's 60-day program that sets up the right tools, "
            "trains your team, and delivers up to two quick wins."
        )
    return (
        "Next step: schedule a conversation with dblspc about deeper automation and connecting systems "
        "through AI Enablement Essentials or an ongoing engagement."
    )


def get_retriever(persist_directory: str = CHROMA_DIR):
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    embeddings = GoogleGenerativeAIEmbeddings(model=EMBEDDING_MODEL, google_api_key=api_key)

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=80)
    raw_docs = [Document(page_content=text, metadata={"area": area}) for area, text in PLAYBOOK_DOCS]
    raw_docs.append(Document(page_content=QUICK_WIN_LIBRARY, metadata={"area": "QuickWins"}))
    chunks = splitter.split_documents(raw_docs)

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=persist_directory,
        collection_name="dblspc_ai_readiness",
    )
    return vectorstore.as_retriever(search_kwargs={"k": 4})


def _build_llm(temperature: float = 0.2) -> ChatGoogleGenerativeAI:
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    return ChatGoogleGenerativeAI(
        model=MODEL_NAME,
        temperature=temperature,
        api_key=api_key,
    )


def AiInsightGeneration(
    form: DefiningClasses.Form,
    overall_score: int,
    priority_areas: list[str] | None = None,
    use_rag: bool = True,
) -> DefiningClasses.Form:
    overall_level = _level(overall_score)
    priority_gaps = [a.name for a in form.areas if a.score < 40]
    target_areas = priority_areas or [_canonical_area(a.name) for a in sorted(form.areas, key=lambda x: x.score)[:2]]

    retriever = get_retriever() if use_rag else None

    base_llm = _build_llm(temperature=0.2)
    area_llm = base_llm.with_structured_output(AreaAssessment, method="json_schema")
    synth_llm = base_llm.with_structured_output(ReportSynthesis, method="json_schema")

    area_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a dblspc AI readiness advisor. Ground guidance in the retrieved playbook text. "
            "Do not mention outside vendor names or pricing. Keep human review in the loop.",
        ),
        (
            "human",
            "Company: {client_name} | Industry: {industry} | Employees: {num_employees} | Timeframe: {timeframe}\n"
            "Area: {area_name} (Canonical: {canonical}) | Score: {score}/100 | Level: {level}\n"
            "Q&A: {questions}\n"
            "Retrieved dblspc Context:\n{context}",
        ),
    ])

    area_inputs = []
    for area in form.areas:
        canonical = _canonical_area(area.name)
        if retriever is not None:
            docs = retriever.invoke(f"{canonical} {_level(area.score)} {form.Industry} quick win watch for")
            context = "\n\n".join(d.page_content for d in docs)
        else:
            context = dict(PLAYBOOK_DOCS).get(canonical, "")

        area_inputs.append({
            "client_name": form.client_name,
            "industry": form.Industry,
            "num_employees": form.NumEmployees,
            "timeframe": form.TimeFrame,
            "area_name": area.name,
            "canonical": canonical,
            "score": area.score,
            "level": _level(area.score),
            "questions": area.questions or {},
            "context": context,
        })

    assessments: list[AreaAssessment] = (area_prompt | area_llm).batch(area_inputs)
    for area, assessment in zip(form.areas, assessments):
        area.AIstatement = assessment.ai_statement
        area.AIquickWin = assessment.ai_quick_win
        area.strengths = assessment.strengths or area.strengths
        area.weaknesses = assessment.weaknesses or area.weaknesses
        area.reasoning = f"[{assessment.readiness_level}] {assessment.reasoning}"

    digest = "\n".join(
        f"- {_canonical_area(a.name)}: {a.score}/100 ({_level(a.score)}) | {a.AIstatement}"
        for a in form.areas
    )

    synth_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Write 2-3 recommendations following dblspc rules:\n"
            "1) Address target areas in priority order: {target_areas}\n"
            "2) If Data and Governance < 40, recommendation #1 MUST address Data and Governance\n"
            "3) Include at least one 30-day measurable quick win with human review\n"
            "4) Match readiness level ({overall_level}); no vendor names unless in context; no pricing.",
        ),
        (
            "human",
            "Company: {client_name} | Industry: {industry} | Employees: {num_employees} | Goal: {quick_wins}\n"
            "Overall Score: {overall_score} ({overall_level}) | Priority Gaps (<40): {priority_gaps}\n"
            "Quick-Win Library:\n{quick_wins_lib}\n"
            "Area Summaries:\n{digest}",
        ),
    ])

    synth: ReportSynthesis = (synth_prompt | synth_llm).invoke({
        "target_areas": target_areas,
        "overall_level": overall_level,
        "client_name": form.client_name,
        "industry": form.Industry,
        "num_employees": form.NumEmployees,
        "quick_wins": form.QuickWins,
        "overall_score": overall_score,
        "priority_gaps": priority_gaps or ["None"],
        "quick_wins_lib": QUICK_WIN_LIBRARY,
        "digest": digest,
    })

    setattr(form, "BiggestGoal", synth.biggest_goal)
    setattr(form, "Recommendations", [r.model_dump() for r in synth.recommendations])
    form.finalVerdict = f"{synth.final_verdict}\n\n{_next_step_message(overall_level)}"
    return form