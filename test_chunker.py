from app.rag.document_loader import load_documents
from app.rag.chunker import chunk_document


def test_each_city_has_five_sections():
    documents = load_documents("data")

    for document in documents:
        chunks = chunk_document(document)
        assert len(chunks) == 5


def test_total_chunks_are_twenty():
    documents = load_documents("data")

    all_chunks = []

    for document in documents:
        all_chunks.extend(chunk_document(document))

    assert len(all_chunks) == 20


def test_chunks_have_required_fields():
    documents = load_documents("data")

    for document in documents:
        chunks = chunk_document(document)

        for chunk in chunks:
            assert chunk["city"] == document["city"]
            assert chunk["section"]
            assert chunk["content"]
