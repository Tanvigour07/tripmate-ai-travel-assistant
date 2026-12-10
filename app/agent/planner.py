import json
from app.agent.llm import ask_llm
from app.logging_config import get_logger


logger = get_logger(__name__)

ALLOWED_TOOLS = {
    "search_destination_guide",
    "get_weather_forecast"
}


def plan_tools(user_query: str) -> dict:
    prompt = f"""
You are TripMate travel assistant planner.

Available tools:
1. search_destination_guide(query: string)
2. get_weather_forecast(city: string, date_or_month: string)

Select tools based on the user's request.

Rules:
- Visa, customs, safety and destination information: use search_destination_guide.
- Weather questions: use get_weather_forecast.
- Packing advice involving a city and travel period: use BOTH tools.
- Flight or hotel booking: out_of_scope, no tools.
- Missing essential information: clarification, no tools.

Return ONLY valid JSON in this exact format:
{{
  "intent": "in_scope",
  "tools": [
    {{
      "name": "search_destination_guide",
      "arguments": {{"query": "Tokyo packing tips"}}
    }},
    {{
      "name": "get_weather_forecast",
      "arguments": {{"city": "Tokyo", "date_or_month": "July"}}
    }}
  ],
  "message": "Short explanation"
}}

Use only these intent values: in_scope, out_of_scope, clarification.
Never return tool names as plain strings.

User query: {user_query}
"""

    logger.info(
        "Planning user request",
        extra={"details": {"query": user_query}}
    )

    response = ask_llm(prompt)

    try:
        result = json.loads(response)
    except json.JSONDecodeError as error:
        logger.error(
            "Planner returned invalid JSON",
            extra={"details": {"error": str(error)}}
        )
        raise ValueError(f"Invalid JSON from LLM: {response}")

    if not isinstance(result, dict):
        raise ValueError("Planner response must be a JSON object.")

    if result.get("intent") not in {
        "in_scope", "out_of_scope", "clarification"
    }:
        raise ValueError("Invalid planner intent.")

    selected_tools = result.get("tools")

    if not isinstance(selected_tools, list) or len(selected_tools) > 2:
        raise ValueError("Invalid tools list.")

    if result["intent"] != "in_scope" and selected_tools:
        raise ValueError("Unsupported intent cannot select tools.")

    for tool in selected_tools:
        if not isinstance(tool, dict):
            raise ValueError("Invalid tool specification.")

        name = tool.get("name")
        arguments = tool.get("arguments")

        if name not in ALLOWED_TOOLS:
            raise ValueError(f"Unknown tool: {name}")

        if not isinstance(arguments, dict):
            raise ValueError("Tool arguments must be an object.")

        if name == "search_destination_guide":
            if not isinstance(arguments.get("query"), str):
                raise ValueError("Missing destination query.")

        if name == "get_weather_forecast":
            if not all(
                isinstance(arguments.get(key), str)
                for key in ("city", "date_or_month")
            ):
                raise ValueError("Missing weather arguments.")

    logger.info(
        "Planner selected tools",
        extra={
            "details": {
                "intent": result["intent"],
                "tools": [
                    {
                        "name": tool["name"],
                        "arguments": tool["arguments"]
                    }
                    for tool in selected_tools
                ]
            }
        }
    )

    return result
