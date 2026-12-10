from typing import TypedDict


class AgentState(TypedDict):
    query: str
    plan: dict
    messages: list
    tool_trace: list
    final_answer: str
