import os
from importlib.metadata import files
from dotenv import load_dotenv
from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools import google_search
from litellm import LiteLLM
from pathlib import Path
from google.adk.tools.mcp_tool import MCPToolset, StreamableHTTPConnectionParams
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters
from mcp.client.streamable_http import streamable_http_client

load_dotenv()
github_token = os.getenv("GITHUB_TOKEN")

folder = Path(__file__).parent.joinpath("files").resolve()
folder.mkdir(exist_ok=True)
# // Sandbox Environment , all the files will work in this folder only , so we are providing closed environment


root_agent = Agent(
    name='filesystem_agent',
    model=LiteLlm(model ="groq/openai/gpt-oss-20b"),
    instruction=f"""You have access to filesystem and github mcp server.
                    use the thier tools to manage the files and github workflows.
                    local files are present in {folder}. use absolute filepaths for filesystem operations""",
    tools = [
        MCPToolset(
            connection_params = StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="npx",
                    args = ["-y","@modelcontextprotocol/server-filesystem",str(folder)],
                ),

            )
        ),
        MCPToolset(
            connection_params = StreamableHTTPConnectionParams(
                url="https://api.githubcopilot.com/mcp/",
                headers={
                    "Authorization" : f"Bearer {github_token}",
                }
            )
        )
    ]
)
