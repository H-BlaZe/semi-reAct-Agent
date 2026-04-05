from typing import TypedDict, List

class AgentState(TypedDict):
    query: str
    current_step: str
    results: List[str]
    decision: float
    final_answer: str
    iteration: int
    previous_queries: List[str]