from google.adk.agents.llm_agent import Agent
from google.adk.tools import google_search
from google.adk.models.google_llm import Gemini
from google.adk.models.lite_llm import LiteLlm
from litellm import LiteLLM

root_agent = Agent(
    name="research_assistant",
    model=LiteLlm(model="groq/llama-3.3-70b-versatile"),
    description="Researches current topics and synthesizes concise, cited briefs.",
    instruction=(
        "You are a precise research assistant. "
        "Always use the google_search tool for recent events, facts, or live data. "
        "Return a structured summary with 6 bullet points and include your sources"
    )
)
