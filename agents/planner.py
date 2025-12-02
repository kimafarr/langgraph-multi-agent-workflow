from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from state.agent_state import AgentState

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

async def planner_node(state: AgentState) -> AgentState:
    messages = [
        SystemMessage(content="You are a planning agent. Create a plan for the task."),
        HumanMessage(content=f"Task: {state.input_text}")
    ]

    response = await llm.ainvoke(messages)
    state.plan = response.content
    return state