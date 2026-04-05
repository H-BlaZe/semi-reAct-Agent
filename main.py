import os
from typing import TypedDict, List
from langgraph.graph import StateGraph, END
from dotenv import load_dotenv
from Models.AgentState import AgentState

from Agents.planner import planner
from Agents.refiner import refiner
from Agents.reflector import reflector
from Agents.researcher import researcher
from Agents.synthesizer import synthesizer

from Services.ContinuityChecker import should_continue
from config import get_openai_callback


builder = StateGraph(AgentState)

builder.add_node("planner", planner)
builder.add_node("researcher", researcher)
builder.add_node("reflector", reflector)
builder.add_node("refiner", refiner)
builder.add_node("synthesizer", synthesizer)

builder.set_entry_point("planner")

builder.add_edge("planner", "researcher")
builder.add_edge("researcher", "reflector")

builder.add_conditional_edges(
    "reflector",
    should_continue,
    {
        "refiner": "refiner",
        "synthesizer": "synthesizer"
    }
)

builder.add_edge("refiner", "researcher")
builder.add_edge("synthesizer", END)

graph = builder.compile()


# ---- RUN ----

if __name__ == "__main__":
    query = input("Enter your query: ")

    with get_openai_callback() as cb:
        result = graph.invoke({
            "query": query,
            "results": [],
            "previous_queries": []
        })

        print("\n✅ FINAL ANSWER:\n")
        print(result["final_answer"])

        print("\n📊 TOKEN USAGE:")
        print(f"Total Tokens: {cb.total_tokens}")
        print(f"Prompt Tokens: {cb.prompt_tokens}")
        print(f"Completion Tokens: {cb.completion_tokens}")
        print(f"Total Cost (USD): ${cb.total_cost}")