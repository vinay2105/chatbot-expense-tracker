import asyncio
from agent.graph import build_agent


async def main():
    agent = await build_agent()

    config = {
        "configurable": {
            "thread_id": "expense-chat"
        }
    }

    print("Expense Tracker Chatbot")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        response = await agent.ainvoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": user_input,
                    }
                ]
            },
            config=config,
        )

        print(
            "\nAssistant:",
            response["messages"][-1].content,
            "\n"
        )


if __name__ == "__main__":
    asyncio.run(main())