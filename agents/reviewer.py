from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from state.agent_state import AgentState

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

async def reviewer_node(state: AgentState) -> AgentState:
    messages = [
        SystemMessage(content="You are a reviewer agent. Review and rate the output."),
        HumanMessage(content=f"Output: {state.draft_output}\nRate 1–5 and explain.")
    ]

    response = await llm.ainvoke(messages)
    state.reviewer_comment = response.content
    state.final_output = state.draft_output
    state.score = 4.0  # placeholder or extract from LLM
    state.status = "completed"
    return state