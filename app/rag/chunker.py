import re


EXPECTED_SECTIONS = {
    "VISA & ENTRY",
    "BEST TIME TO VISIT",
    "LOCAL CUSTOMS",
    "PACKING TIPS",
    "SAFETY & HEALTH",
}


def chunk_document(document: dict) -> list[dict]:
    city = document["city"]
    content = document["content"]

    sections = re.split(
        r"(?m)(?=^(?:VISA & ENTRY|BEST TIME TO VISIT|LOCAL CUSTOMS|PACKING TIPS|SAFETY & HEALTH)\s*$)",
        content,
        flags=re.IGNORECASE
    )

    chunks = []

    for section in sections:
        section = section.strip()

        if not section:
            continue

        heading = section.splitlines()[0].strip()
        normalized_heading = heading.upper()

        if normalized_heading not in EXPECTED_SECTIONS:
            continue

        chunks.append({
            "city": city,
            "section": heading,
            "content": section
        })

    return chunks
