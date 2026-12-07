
import re
from typing import List


def clean_text(text: str) -> str:
    """
    Clean and normalize extracted medical document text.
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\w\s.,;:!?()%/-]", "", text)

    return text.strip()


def split_text_into_chunks(
    text: str,
    chunk_size: int = 500,
    overlap: int = 50
) -> List[str]:
    """
    Split text into overlapping chunks for RAG retrieval.
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be between 0 and chunk_size")

    words = text.split()
    chunks = []
    start = 0

    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunks.append(" ".join(words[start:end]))

        if end == len(words):
            break

        start = end - overlap

    return chunks


def validate_question(question: str) -> str:
    """
    Validate and normalize a user's chatbot question.
    """
    if not isinstance(question, str):
        raise TypeError("Question must be a string")

    question = question.strip()

    if not question:
        raise ValueError("Question cannot be empty")

    return question
