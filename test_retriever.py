from app.rag.document_loader import load_documents
from app.rag.chunker import chunk_document
from app.rag.retriever import DestinationRetriever


def create_retriever():
    documents = load_documents("data")
    all_chunks = []

    for document in documents:
        all_chunks.extend(chunk_document(document))

    return DestinationRetriever(all_chunks)


def test_retrieve_tokyo_information():
    retriever = create_retriever()

    results = retriever.search("Tokyo visa requirements")

    assert len(results) > 0
    assert all(result["city"] == "Tokyo" for result in results)


def test_unsupported_destination_returns_empty():
    retriever = create_retriever()

    results = retriever.search("Paris visa requirements")

    assert results == []


def test_empty_query_returns_empty():
    retriever = create_retriever()

    results = retriever.search("")

    assert results == []
