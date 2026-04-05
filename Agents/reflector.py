from Models.AgentState import AgentState
from config import llm

def reflector(state: AgentState):
    last_result = state["results"][-1]

    prompt = f"""
    Query: {state['query']}

    Result:
    {last_result}

    Give a relevance score between 0.0 and 1.0

    Rules:
    - 1.0 = perfectly answers query
    - 0.6+ = useful enough
    - 0.4–0.6 = partially useful
    - <0.4 = not useful

    Output ONLY a number (e.g., 0.82)
    """

    raw = llm.invoke(prompt).content.strip()
    decision = float(raw.split()[0])    
    
    print("Reflector Said:")
    print(decision)
    print("######################")
    
    return {"decision": decision}