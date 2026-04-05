from Models.AgentState import AgentState

MAX_ITERATIONS = 4

def should_continue(state: AgentState):
    if state["decision"] < 0.3 and state["iteration"] < MAX_ITERATIONS:
        return "refiner"
    else:
        return "synthesizer"