from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from litellm import LiteLlM
from pathlib import Path
from google.adk.tools.mcp_tool import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

folder = Path(__file__).parent.joinpath("files").resolve()
folder.mkdir(exist_ok=True)

root_agent = Agent(
    name='filesystem_agent',
    model=LiteLlM(model = "groq/qwen/qwen3.8-27b"),
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
    tools = [
        MCPToolset(
            connection_params = StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="npx",
                    args = ["-y,@modelcontextprotocol/server-filesystem",str(folder)],
                )
            )
        )
    ]
)
