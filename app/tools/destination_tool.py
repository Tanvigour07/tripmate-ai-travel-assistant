from app.rag.document_loader import load_documents
from app.rag.chunker import chunk_document
from app.rag.retriever import DestinationRetriever


documents = load_documents("data")

all_chunks = []

for document in documents:
    all_chunks.extend(chunk_document(document))


retriever = DestinationRetriever(all_chunks)


def search_destination_guide(query: str) -> list[str]:
    """Search destination guides and return relevant information."""

    results = retriever.search(query, top_k=3)

    return [
        f"City: {result['city']}\n"
        f"Section: {result['section']}\n"
        f"Information: {result['content']}"
        for result in results
    ]
