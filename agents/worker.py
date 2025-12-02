import os
from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from state.agent_state import AgentState

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

async def worker_node(state: AgentState) -> AgentState:
    messages = [
        SystemMessage(content="You are a worker agent. Execute the plan."),
        HumanMessage(content=f"Plan: {state.plan}\n\nTask: {state.input_text}")
    ]

    response = await llm.ainvoke(messages)
    state.draft_output = response.content
    return state