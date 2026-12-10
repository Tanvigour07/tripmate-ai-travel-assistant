from app.tools.destination_tool import search_destination_guide


def test_tokyo_guide_returns_results():
    results = search_destination_guide("Tokyo packing tips")

    assert len(results) > 0
    assert any("Tokyo" in result for result in results)


def test_unsupported_city_returns_empty():
    results = search_destination_guide("Paris visa requirements")

    assert results == []


def test_empty_query_returns_empty():
    results = search_destination_guide("")

    assert results == []
