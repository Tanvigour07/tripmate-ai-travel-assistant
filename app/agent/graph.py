from langgraph.graph import StateGraph, START, END

from app.agent.state import AgentState
from app.agent.planner import plan_tools
from app.agent.executor import execute_tools
from app.agent.llm import ask_llm


def planner_node(state: AgentState) -> dict:
    plan = plan_tools(state["query"])

    trace = [{
        "step": "planner",
        "intent": plan["intent"],
        "selected_tools": [
            tool["name"] for tool in plan["tools"]
        ],
        "message": plan.get("message", "")
    }]

    return {
        "plan": plan,
        "tool_trace": trace
    }


def executor_node(state: AgentState) -> dict:
    plan = state["plan"]

    if plan["intent"] != "in_scope":
        return {"tool_trace": state["tool_trace"]}

    results = execute_tools(plan["tools"])

    return {
        "tool_trace": state["tool_trace"] + results,
        "messages": results
    }


def response_node(state: AgentState) -> dict:
    plan = state["plan"]

    if plan["intent"] == "out_of_scope":
        answer = (
            "Sorry, TripMate currently supports destination "
            "guides, weather, packing and travel safety information. "
            "Flight and hotel bookings are not supported."
        )

    elif plan["intent"] == "clarification":
        answer = plan.get(
            "message",
            "Could you please provide more details about your trip?"
        )

    else:
        messages = state.get("messages", [])

        empty_destination_result = any(
            item.get("tool") == "search_destination_guide"
            and item.get("status") == "success"
            and not item.get("result")
            for item in messages
        )

        if empty_destination_result:
            answer = (
                "Sorry, destination guide information is not available "
                "for this destination in my current dataset. "
                "Please check an official travel source for reliable information."
            )
        else:
            prompt = f"""
You are TripMate, a helpful travel assistant.

Answer the user's question using the tool results below.

Rules:
- Use only information supported by the tool results.
- Clearly mention when weather information is mock data.
- If a tool fails or returns an error, explain that information
  is unavailable.
- Do not invent travel facts.
- Give a clear, friendly and concise answer.
- Do not add irrelevant seasonal advice.

User question:
{state["query"]}

Tool results:
{messages}

Write the final answer:
"""
            answer = ask_llm(prompt)

    return {"final_answer": answer}


def build_graph():
    workflow = StateGraph(AgentState)

    workflow.add_node("planner", planner_node)
    workflow.add_node("executor", executor_node)
    workflow.add_node("response", response_node)

    workflow.add_edge(START, "planner")
    workflow.add_edge("planner", "executor")
    workflow.add_edge("executor", "response")
    workflow.add_edge("response", END)

    return workflow.compile()


tripmate_graph = build_graph()


def run_tripmate(query: str) -> dict:
    initial_state = {
        "query": query,
        "plan": {},
        "messages": [],
        "tool_trace": [],
        "final_answer": ""
    }

    return tripmate_graph.invoke(initial_state)
