from Models.AgentState import AgentState
from config import llm

def synthesizer(state: AgentState):
    combined = "\n\n".join(state["results"][-2:])
    
    prompt = f"""
    Based on the following question and research, give a clear, structured answer:
    Question: {state['query']}
    {combined}

    Make it accurate and concise.
    """

    final = llm.invoke(prompt).content
    
    print("Synhesiser Said:")
    print(final)
    print("###################333")
    
    return {"final_answer": final}