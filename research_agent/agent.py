from google.adk.agents.llm_agent import Agent
from google.adk.tools import google_search
from google.adk.models.google_llm import Gemini
from google.adk.models.lite_llm import LiteLlm
from litellm import LiteLLM


root_agent = Agent(
    name="research_assistant",
    model=LiteLlm(model="groq/qwen/qwen3.8-27b"),
    description="Act as a senior teacher ",
    instruction=(
         "you are a senior teacher and teach the topic like a senior teacher and explain like a teacher with all concepts"
    )
)
