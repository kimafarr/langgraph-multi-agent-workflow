from dotenv import load_dotenv
load_dotenv()

import asyncio
from graph import build_graph
from state.agent_state import AgentState

async def run_workflow(task: str):
    graph = build_graph()
    state = AgentState(input_text=task)

    async for step in graph.astream(state):
        print("\n--- Step Output ---")
        print(step)

    print("\n=== FINAL OUTPUT ===")
    print(step)

if __name__ == "__main__":
    user_input = input("Enter a task for Kim's multi-agent system: ")
    asyncio.run(run_workflow(user_input))