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

import AiGeneration
import DefiningClasses as dc


class FakeChatModel(BaseChatModel):
    """Offline fake LLM so you can test wiring without using API quota."""

    @property
    def _llm_type(self) -> str:
        return "fake-chat-model"

    def _generate(self, messages, stop=None, run_manager=None, **kwargs) -> ChatResult:
        return ChatResult(generations=[ChatGeneration(message=AIMessage(content="ok"))])

    def with_structured_output(self, schema, **kwargs):
        return RunnableLambda(
            lambda _input: AiGeneration.ClientExperienceOutput(
                AIstatement="Client Experience is in the Experimenting band (45/100) and needs consistent milestone updates.",
                #AIquickWin="Draft human-reviewed status update templates for key job stages over 30 days.",
                strengths=["Customer inquiries are tracked"],
                weaknesses=["No self-service support", "Feedback is rarely analyzed"],
                reasoning="Score of 45 and manual email/phone handling align with Experimenting.",
            )
        )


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
    # Gemma 4 via init_chat_model avoids the deprecated gemini-2.5-flash 404
    # and skips temperature warnings on models with fixed sampling defaults.
    return init_chat_model(model=model_name, model_provider=provider)


def maybe_enrich_website_info(form: dc.Form, fetch_web: bool) -> None:
    if not fetch_web or not getattr(form, "website_url", None):
        return
    try:
        from company_info import GetCompanyInfo  # rename if your scraper lives in another module

        form.ClientInfoFromWebsite = GetCompanyInfo(form.website_url)
    except Exception as exc:
        print(f"WARN: website enrichment skipped ({exc})")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run AiInsightGeneration against DefiningClasses.test_form.")
    parser.add_argument("--fake", action="store_true", help="Use offline FakeChatModel instead of Gemma.")
    parser.add_argument("--model", default=None, help="Override model ID (default: gemma-4-31b-it).")
    parser.add_argument("--fetch-web", action="store_true", help="Refresh ClientInfoFromWebsite from website_url.")
    args = parser.parse_args()

    form = copy.deepcopy(dc.test_form)

    if args.fake:
        llm: BaseChatModel = FakeChatModel()
    else:
        load_env_and_key()
        llm = build_gemma_model(args.model)
        maybe_enrich_website_info(form, fetch_web=args.fetch_web)

    updated = AiGeneration.AiInsightGeneration(form=form, llm=llm)
    assert updated is form

    ce = next(
        (a for a in updated.areas if a.name == dc.AreaType.ClientExperience.value),
        None,
    )
    assert ce is not None, "Client Experience area not found on test_form"

    print(f"Client     : {updated.client_name} ({updated.Industry}, {updated.NumEmployees} employees)")
    print(f"Model      : {'FakeChatModel' if args.fake else (args.model or os.getenv('LLM_MODEL'))}")
    print(f"Area       : {ce.name} [{ce.score}/100]")
    print(f"  Statement : {ce.AIstatement}")
    #print(f"  Quick Win : {ce.AIquickWin}")
    print(f"  Strengths : {ce.strengths}")
    print(f"  Weaknesses: {ce.weaknesses}")
    print(f"  Reasoning : {ce.reasoning}")


if __name__ == "__main__":
    main()