import os
from dotenv import load_dotenv

from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv()


async def get_mcp_tools():
    client = MultiServerMCPClient(
        {
            "expense_tracker": {
                "url": os.getenv("MCP_URL"),
                "transport": "streamable_http",
            }
        }
    )

    tools = await client.get_tools()

    return tools