from importlib.metadata import files

from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools import google_search
from litellm import LiteLLM
from pathlib import Path
from google.adk.tools.mcp_tool import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

folder = Path(__file__).parent.joinpath("files").resolve()
folder.mkdir(exist_ok=True)
# // Sandbox Environment , all the files will work in this folder only , so we are providing closed environment


root_agent = Agent(
    name='filesystem_agent',
    model=LiteLlm(model ="groq/openai/gpt-oss-20b",
                  extra_body={"tools": [{"type": "browser_search"}]},
                  ),
    instruction=f"help user manage files in {folder}. use absolute paths. ",
    tools = [ google_search,
        MCPToolset(
            connection_params = StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="npx",
                    args = ["-y","@modelcontextprotocol/server-filesystem",str(folder)],
                )
            )
        )
    ]
)
