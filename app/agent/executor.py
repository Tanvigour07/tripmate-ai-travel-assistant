from app.tools.destination_tool import search_destination_guide
from app.tools.weather_tool import get_weather_forecast
from app.logging_config import get_logger


logger = get_logger(__name__)


def execute_tools(tool_calls: list[dict]) -> list[dict]:
    results = []

    for tool_call in tool_calls:
        name = tool_call["name"]
        arguments = tool_call["arguments"]

        logger.info(
            "Tool execution started",
            extra={"details": {"tool": name, "arguments": arguments}}
        )

        try:
            if name == "search_destination_guide":
                result = search_destination_guide(**arguments)

            elif name == "get_weather_forecast":
                result = get_weather_forecast(**arguments)

            else:
                raise ValueError(f"Unknown tool: {name}")

            has_error = (
                isinstance(result, dict) and "error" in result
            )

            status = "error" if has_error else "success"

            results.append({
                "tool": name,
                "arguments": arguments,
                "result": result,
                "status": status
            })

            if has_error:
                logger.error(
                    "Tool returned an error",
                    extra={"details": {"tool": name, "result": result}}
                )
            else:
                logger.info(
                    "Tool execution completed",
                    extra={"details": {"tool": name, "status": status}}
                )

        except Exception as error:
            logger.exception(
                "Tool execution failed",
                extra={"details": {"tool": name, "arguments": arguments}}
            )

            results.append({
                "tool": name,
                "arguments": arguments,
                "error": str(error),
                "status": "error"
            })

    return results
