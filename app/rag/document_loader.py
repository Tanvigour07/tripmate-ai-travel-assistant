
from pathlib import Path


def load_documents(data_dir: str) -> list[dict]:
    """Load destination guide documents from the data folder."""

    documents = []
    directory = Path(data_dir)

    if not directory.exists():
        raise FileNotFoundError(f"Data directory not found: {directory}")

    for file_path in directory.glob("*.txt"):
        if file_path.name.lower() == "readme.txt":
            continue

        content = file_path.read_text(encoding="utf-8").strip()

        if content:
            documents.append({
                "city": file_path.stem.capitalize(),
                "content": content
            })

    return documents
