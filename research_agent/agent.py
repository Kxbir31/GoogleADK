from google.adk.agents.llm_agent import Agent
from google.adk.tools import google_search
from google.adk.models.google_llm import Gemini
root_agent = Agent(
    name="research_assistant",
    model=Litellm(model = "grok"),
    description="Researches current topics and synthesizes concise, cited briefs.",
    instruction=(
        "You are a precise research assistant. "
        "Always use the google_search tool for recent events, facts, or live data. "
        "Return a structured summary with 6 bullet points and include your sources"
    ),
    tools=[google_search],
)
