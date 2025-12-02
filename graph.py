from langgraph.graph import StateGraph, END
from state.agent_state import AgentState
from agents.planner import planner_node
from agents.worker import worker_node
from agents.reviewer import reviewer_node

def build_graph():
    workflow = StateGraph(AgentState)

    # Register nodes
    workflow.add_node("planner", planner_node)
    workflow.add_node("worker", worker_node)
    workflow.add_node("reviewer", reviewer_node)

    # Define edges
    workflow.set_entry_point("planner")
    workflow.add_edge("planner", "worker")
    workflow.add_edge("worker", "reviewer")
    workflow.add_edge("reviewer", END)

    return workflow.compile()