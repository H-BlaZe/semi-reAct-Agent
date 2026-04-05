from Models.AgentState import AgentState
from config import llm

def refiner(state: AgentState):
    last_result = state["results"][-1]

    prompt = f"""
    The previous search failed.

    Original query:
    {state['query']}

    Previous query:
    {state['current_step']}

    WHY it failed:
    - Too generic OR wrong angle

    Generate a NEW search query with:
    - Different keywords
    - Different angle (policy / statements / actions / timeline)

    Rules:
    - Max 12 words
    - Only ONE query
    - No explanation
    """

    new_query = llm.invoke(prompt).content.strip()
    
    if new_query in state.get("previous_queries", []):
        new_query += state['query']
    
    print("Refiner Said:")
    print("New Query: ",new_query)
    print("######################")

    return {
    "current_step": new_query,
    "previous_queries": state.get("previous_queries", []) + [new_query]
    }