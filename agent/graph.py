from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver

from agent.llm import llm
from mcp_client.client import get_mcp_tools


async def build_agent():
    tools = await get_mcp_tools()

    memory = MemorySaver()

    agent = create_react_agent(
        model=llm,
        tools=tools,
        checkpointer=memory,
    )

    return agent