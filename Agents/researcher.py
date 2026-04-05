from Models.AgentState import AgentState
from Services.WebSearch import search_tool

def researcher(state: AgentState):
    print(f"\n🔍 Searching: {state['current_step']}")
    result = search_tool(state["current_step"])

    results = state.get("results", [])
    results.append(result)
    
    print("Researcher Said:")
    print(result)
    print("######################")

    return {
        "results": results,
        "iteration": state["iteration"] + 1
    }