import argparse
import copy
import os
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from langchain_core.runnables import RunnableLambda

import AiGeneration as ai_gen
import DefiningClasses as dc


class FakeChatModel(BaseChatModel):
    """Offline fake LLM so you can test wiring without using API quota."""

    @property
    def _llm_type(self) -> str:
        return "fake-chat-model"

    def _generate(self, messages, stop=None, run_manager=None, **kwargs) -> ChatResult:
        return ChatResult(generations=[ChatGeneration(message=AIMessage(content="ok"))])

    def with_structured_output(self, schema, **kwargs):
        schema_name = getattr(schema, "__name__", "")

        def _respond(_input):
            if schema is ai_gen.BDAndSalesOutput or schema_name == "BDAndSalesOutput":
                return ai_gen.BDAndSalesOutput(
                    AIstatement=(
                        "Business Development & Sales is in the Experimenting band (65/100) "
                        "with room to standardize follow-ups and lead prioritization."
                    ),
                    strengths=["Customer inquiries and outreach are actively tracked"],
                    weaknesses=[
                        "Follow-ups are not yet automated",
                        "Lead prioritization can be made more consistent",
                    ],
                    reasoning="Score of 65 with partial centralization and manual follow-ups fits Experimenting.",
                )

            if schema is ai_gen.ProductionWorkflowOutput or schema_name == "ProductionWorkflowOutput":
                return ai_gen.ProductionWorkflowOutput(
                    AIstatement=(
                        "Production and Workflow is in the Scaling band (80/100) "
                        "with documented processes and digital metrics tracking."
                    ),
                    strengths=[
                        "Production workflows are documented",
                        "Production metrics are tracked digitally",
                    ],
                    weaknesses=["Scheduling is only partially automated"],
                    reasoning="Score of 80 with documented workflows and digital tracking aligns with Scaling.",
                )

            if schema is ai_gen.BackOfficeOutput or schema_name == "BackOfficeOutput":
                return ai_gen.BackOfficeOutput(
                    AIstatement=(
                        "Back Office is in the Scaling band (90/100) with digital invoicing "
                        "and centralized document storage ready for further workflow automation."
                    ),
                    strengths=[
                        "Invoices are processed digitally",
                        "Documents are stored centrally",
                    ],
                    weaknesses=["Repetitive administrative tasks are only partially automated"],
                    reasoning="Score of 90 with digital systems and partial automation aligns with Scaling.",
                )

            if schema is ai_gen.DataAndGovernanceOutput or schema_name == "DataAndGovernanceOutput":
                return ai_gen.DataAndGovernanceOutput(
                    AIstatement=(
                        "Data and Governance is in the Exploring band (35/100) and should be "
                        "addressed first with a simple one-page AI use policy and approved tool list."
                    ),
                    strengths=["A centralized data repository is partially in place"],
                    weaknesses=[
                        "Data access permissions are not documented",
                        "No data retention policies are established",
                    ],
                    reasoning="Score of 35 with missing access and retention policies aligns with Exploring.",
                )

            return ai_gen.ClientExperienceOutput(
                AIstatement=(
                    "Client Experience is in the Experimenting band (45/100) "
                    "and needs consistent milestone updates."
                ),
                strengths=["Customer inquiries are tracked"],
                weaknesses=["No self-service support", "Feedback is rarely analyzed"],
                reasoning="Score of 45 and manual email/phone handling align with Experimenting.",
            )

        return RunnableLambda(_respond)


def load_env_and_key() -> str:
    env_path = Path(__file__).resolve().parent / ".env"
    load_dotenv(dotenv_path=env_path, override=False)

    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(f"No Gemini/Google API key found in {env_path} or environment.")

    os.environ.setdefault("GOOGLE_API_KEY", api_key)
    os.environ.setdefault("LLM_PROVIDER", "google_genai")
    os.environ.setdefault("LLM_MODEL", "gemma-4-31b-it")
    return api_key


def build_gemma_model(model: Optional[str] = None) -> BaseChatModel:
    model_name = model or os.getenv("LLM_MODEL", "gemma-4-31b-it")
    provider = os.getenv("LLM_PROVIDER", "google_genai")
    return init_chat_model(model=model_name, model_provider=provider)


def maybe_enrich_website_info(form: dc.Form, fetch_web: bool) -> None:
    if not fetch_web or not getattr(form, "website_url", None):
        return
    try:
        from AiTools import GetCompanyInfo

        form.ClientInfoFromWebsite = GetCompanyInfo(form.website_url)
    except Exception as exc:
        print(f"WARN: website enrichment skipped ({exc})")


def print_area_result(area: Optional[dc.Area], expected_name: str) -> None:
    assert area is not None, f"{expected_name} area not found on form"
    print(f"Area       : {area.name} [{area.score}/100]")
    print(f"  Statement : {area.AIstatement}")
    print(f"  Strengths : {area.strengths}")
    print(f"  Weaknesses: {area.weaknesses}")
    print(f"  Reasoning : {area.reasoning}")


def get_area(form: dc.Form, area_type: dc.AreaType) -> Optional[dc.Area]:
    return next((a for a in form.areas if a.name == area_type.value), None)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run AI insight generation against DefiningClasses.test_form.")
    parser.add_argument("--fake", action="store_true", help="Use offline FakeChatModel instead of Gemma.")
    parser.add_argument("--model", default=None, help="Override model ID (default: gemma-4-31b-it).")
    parser.add_argument("--fetch-web", action="store_true", help="Refresh ClientInfoFromWebsite from website_url.")
    parser.add_argument(
        "--area",
        choices=["bd", "pw", "bo", "ce", "dg", "all"],
        default="all",
        help="Which agent function to run.",
    )
    args = parser.parse_args()

    form = copy.deepcopy(dc.test_form)

    if args.fake:
        llm: BaseChatModel = FakeChatModel()
    else:
        load_env_and_key()
        llm = build_gemma_model(args.model)
        maybe_enrich_website_info(form, fetch_web=args.fetch_web)

    print(f"Client     : {form.client_name} ({form.Industry}, {form.NumEmployees} employees)")
    print(f"Model      : {'FakeChatModel' if args.fake else (args.model or os.getenv('LLM_MODEL'))}")

    if args.area == "bd":
        ai_gen.run_bd_and_sales_agent(form, llm=llm)
        print("-" * 60)
        print_area_result(get_area(form, dc.AreaType.BDAndSales), dc.AreaType.BDAndSales.value)
    elif args.area == "pw":
        ai_gen.run_production_workflow_agent(form, llm=llm)
        print("-" * 60)
        print_area_result(get_area(form, dc.AreaType.ProductionWorkflow), dc.AreaType.ProductionWorkflow.value)
    elif args.area == "bo":
        ai_gen.run_back_office_agent(form, llm=llm)
        print("-" * 60)
        print_area_result(get_area(form, dc.AreaType.BackOffice), dc.AreaType.BackOffice.value)
    elif args.area == "ce":
        ai_gen.run_client_experience_agent(form, llm=llm)
        print("-" * 60)
        print_area_result(get_area(form, dc.AreaType.ClientExperience), dc.AreaType.ClientExperience.value)
    elif args.area == "dg":
        ai_gen.run_data_and_governance_agent(form, llm=llm)
        print("-" * 60)
        print_area_result(get_area(form, dc.AreaType.DataAndGovernance), dc.AreaType.DataAndGovernance.value)
    else:
        updated = ai_gen.AiInsightGeneration(form=form, llm=llm)
        assert updated is form
        for area_type in (
            dc.AreaType.BDAndSales,
            dc.AreaType.ProductionWorkflow,
            dc.AreaType.BackOffice,
            dc.AreaType.ClientExperience,
            dc.AreaType.DataAndGovernance,
        ):
            print("-" * 60)
            print_area_result(get_area(updated, area_type), area_type.value)


if __name__ == "__main__":
    main()