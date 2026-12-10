from app.agent import executor


def test_executor_runs_destination_tool(monkeypatch):
    monkeypatch.setattr(
        executor,
        "search_destination_guide",
        lambda query: ["Tokyo guide information"]
    )

    result = executor.execute_tools([
        {
            "name": "search_destination_guide",
            "arguments": {"query": "Tokyo visa"}
        }
    ])

    assert result[0]["status"] == "success"
    assert result[0]["result"] == ["Tokyo guide information"]


def test_executor_handles_weather_error(monkeypatch):
    monkeypatch.setattr(
        executor,
        "get_weather_forecast",
        lambda city, date_or_month: {"error": "Weather unavailable"}
    )

    result = executor.execute_tools([
        {
            "name": "get_weather_forecast",
            "arguments": {"city": "Paris", "date_or_month": "July"}
        }
    ])

    assert result[0]["status"] == "error"
    assert "Weather unavailable" in result[0]["result"]["error"]


def test_executor_handles_tool_exception(monkeypatch):
    def failing_tool(query):
        raise RuntimeError("Tool connection failed")

    monkeypatch.setattr(
        executor,
        "search_destination_guide",
        failing_tool
    )

    result = executor.execute_tools([
        {
            "name": "search_destination_guide",
            "arguments": {"query": "Tokyo visa"}
        }
    ])

    assert result[0]["status"] == "error"
    assert "Tool connection failed" in result[0]["error"]
