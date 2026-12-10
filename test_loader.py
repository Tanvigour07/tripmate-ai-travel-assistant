import pytest
from app.rag.document_loader import load_documents


def test_load_all_destination_documents():
    documents = load_documents("data")

    assert len(documents) == 4


def test_documents_have_required_fields():
    documents = load_documents("data")

    for document in documents:
        assert "city" in document
        assert "content" in document
        assert document["content"].strip()


def test_missing_directory_raises_error():
    with pytest.raises(FileNotFoundError):
        load_documents("missing_folder")
