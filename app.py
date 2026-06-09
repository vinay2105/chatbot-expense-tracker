import asyncio
import streamlit as st

from agent.graph import build_agent


st.set_page_config(
    page_title="Expense Tracker Chatbot",
    page_icon="💰",
)

st.title(" Expense Tracker Chatbot")


if "messages" not in st.session_state:
    st.session_state.messages = []

if "agent" not in st.session_state:
    st.session_state.agent = asyncio.run(build_agent())


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


prompt = st.chat_input("Ask about your expenses...")


if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = asyncio.run(
                st.session_state.agent.ainvoke(
                    {
                        "messages": [
                            {
                                "role": "user",
                                "content": prompt,
                            }
                        ]
                    },
                    config={
                        "configurable": {
                            "thread_id": "streamlit-user"
                        }
                    },
                )
            )

            answer = response["messages"][-1].content

            st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
        }
    )


if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()