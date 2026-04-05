from Models.AgentState import AgentState
from config import llm

def planner(state: AgentState):
    prompt = f"""
    Break this into ONE focused search query:
    {state['query']}
    """
    step = llm.invoke(prompt).content.strip()
    print("Planner Said:")
    print(step)
    print("######################")
    return {"current_step": step, "iteration": 0}