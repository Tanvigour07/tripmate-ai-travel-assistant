import json
import pytest
from app.agent import planner


def test_planner_selects_single_tool(monkeypatch):
    response = {
        "intent": "in_scope",
        "tools": [
            {
                "name": "search_destination_guide",
                "arguments": {"query": "Tokyo visa requirements"}
            }
        ],
        "message": "Searching destination guide."
    }

    monkeypatch.setattr(
        planner, "ask_llm",
        lambda prompt: json.dumps(response)
    )

    result = planner.plan_tools("What are Tokyo visa requirements?")

    assert result["intent"] == "in_scope"
    assert len(result["tools"]) == 1
    assert result["tools"][0]["name"] == "search_destination_guide"


def test_planner_selects_multiple_tools(monkeypatch):
    response = {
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

    monkeypatch.setattr(
        planner, "ask_llm",
        lambda prompt: json.dumps(response)
    )

    result = planner.plan_tools(
        "What should I pack for Tokyo in July?"
    )

    assert result["intent"] == "in_scope"
    assert len(result["tools"]) == 2


def test_planner_handles_out_of_scope_request(monkeypatch):
    response = {
        "intent": "out_of_scope",
        "tools": [],
        "message": "Flight booking is not supported."
    }

    monkeypatch.setattr(
        planner, "ask_llm",
        lambda prompt: json.dumps(response)
    )

    result = planner.plan_tools("Book a flight to Tokyo")

    assert result["intent"] == "out_of_scope"
    assert result["tools"] == []


def test_planner_rejects_invalid_json(monkeypatch):
    monkeypatch.setattr(
        planner, "ask_llm",
        lambda prompt: "This is not valid JSON"
    )

    with pytest.raises(ValueError):
        planner.plan_tools("Tell me about Tokyo")
