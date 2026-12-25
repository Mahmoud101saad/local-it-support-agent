import re
from pathlib import Path


def load_knowledge():
    file_path = Path(__file__).parent / "it_support_policy.txt"

    return file_path.read_text(encoding="utf-8")


def create_chunks():
    knowledge = load_knowledge()

    chunks = re.split(
        r"={5,}\s*\n(?=\d+\.)",
        knowledge
    )

    return [
        chunk.strip()
        for chunk in chunks
        if chunk.strip()
    ]