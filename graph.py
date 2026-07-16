from typing import TypedDict

from langgraph.graph import StateGraph, END

from agents import planner, researcher, writer


class AgentState(TypedDict):
    question: str
    plan: str
    research: str
    answer: str


workflow = StateGraph(AgentState)

workflow.add_node("planner", planner)
workflow.add_node("researcher", researcher)
workflow.add_node("writer", writer)

workflow.set_entry_point("planner")

workflow.add_edge("planner", "researcher")
workflow.add_edge("researcher", "writer")
workflow.add_edge("writer", END)

graph = workflow.compile()