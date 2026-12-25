import re
from knowledge import create_chunks


chunks = create_chunks()

STOP_WORDS = {
    "what", "is", "the", "a", "an",
    "how", "do", "does", "i", "my",
    "are", "can", "to", "for", "of",
    "when", "will", "me", "in",
    "be", "been", "being", "it",
    "and", "or", "with", "on",
    "you", "your", "should", "must",
    "have", "has", "long"
}


WORD_MAPPING = {
    "emails": "email",
    "accounts": "account",
    "passwords": "password",
    "locked": "lock",
    "locking": "lock",
    "lockout": "lock",
    "retention": "retain",
    "retained": "retain",
    "attempts": "attempt",
    "resets": "reset",
    "laptops": "laptop"
}


def tokenize(text):

    words = re.findall(r"\b\w+\b", text.lower())

    normalized_words = {
        WORD_MAPPING.get(word, word)
        for word in words
        if word not in STOP_WORDS
    }

    return normalized_words


def retrieve(question, top_k=2):

    question_words = tokenize(question)

    results = []

    for chunk in chunks:

        chunk_words = tokenize(chunk)

        title = chunk.splitlines()[0]

        title_words = tokenize(title)

        content_score = len(
            question_words & chunk_words
        )

        title_score = len(
            question_words & title_words
        )

        score = content_score + (title_score * 2)

        if score > 0:

            results.append((score, chunk))

    results.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return results[:top_k]