from app.agent import graph


def test_multi_tool_agent_flow(monkeypatch):
    plan = {
        "intent": "in_scope",
        "tools": [
            {
                "name": "search_destination_guide",
                "arguments": {"query": "Tokyo packing tips"}
            },
            {
                "name": "get_weather_forecast",
                "arguments": {"city": "Tokyo", "date_or_month": "July"}
            }
        ],
        "message": "Using both tools."
    }

    tool_results = [
        {
            "tool": "search_destination_guide",
            "arguments": {"query": "Tokyo packing tips"},
            "result": ["Tokyo packing information"],
            "status": "success"
        },
        {
            "tool": "get_weather_forecast",
            "arguments": {"city": "Tokyo", "date_or_month": "July"},
            "result": {"temperature": "25-32°C"},
            "status": "success"
        }
    ]

    monkeypatch.setattr(graph, "plan_tools", lambda query: plan)
    monkeypatch.setattr(graph, "execute_tools", lambda tools: tool_results)
    monkeypatch.setattr(
        graph, "ask_llm",
        lambda prompt: "Pack light clothes and carry an umbrella."
    )

    result = graph.run_tripmate(
        "What should I pack for Tokyo in July?"
    )

    assert result["final_answer"] == (
        "Pack light clothes and carry an umbrella."
    )
    assert len(result["messages"]) == 2
    assert len(result["tool_trace"]) == 3


def test_out_of_scope_request_skips_tools(monkeypatch):
    plan = {
        "intent": "out_of_scope",
        "tools": [],
        "message": "Flight booking is not supported."
    }

    monkeypatch.setattr(graph, "plan_tools", lambda query: plan)

    def unexpected_execution(tools):
        raise AssertionError("Tools should not execute.")

    monkeypatch.setattr(graph, "execute_tools", unexpected_execution)

    result = graph.run_tripmate("Book a flight to Tokyo")

    assert "not supported" in result["final_answer"]
    assert len(result["messages"]) == 0
    assert result["tool_trace"][0]["intent"] == "out_of_scope"


def test_empty_destination_results_are_handled(monkeypatch):
    plan = {
        "intent": "in_scope",
        "tools": [
            {
                "name": "search_destination_guide",
                "arguments": {"query": "Paris visa requirements"}
            }
        ],
        "message": "Searching destination guide."
    }

    tool_results = [
        {
            "tool": "search_destination_guide",
            "arguments": {"query": "Paris visa requirements"},
            "result": [],
            "status": "success"
        }
    ]

    monkeypatch.setattr(graph, "plan_tools", lambda query: plan)
    monkeypatch.setattr(graph, "execute_tools", lambda tools: tool_results)

    result = graph.run_tripmate("What are Paris visa requirements?")

    assert "not available" in result["final_answer"]
