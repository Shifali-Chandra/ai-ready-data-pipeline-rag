"""Clean and validate text, then split it into chunks.

Placeholder module. Signatures, type hints and docstrings are final; the
bodies are not implemented yet.
"""

from __future__ import annotations


def clean_text(text: str) -> str:
    """Normalise and validate a piece of raw text.

    Cleaning keeps downstream stages (chunking, embedding) predictable by
    removing noise that does not help retrieval.

    Args:
        text: Raw text exactly as read from a source document.

    Returns:
        Cleaned text. Whitespace runs are collapsed, trailing spaces are
        removed, and an empty string is returned for input that contains no
        meaningful characters.

    Raises:
        TypeError: If ``text`` is not a string.

    TODO:
        - Normalise line endings (``\\r\\n`` -> ``\\n``).
        - Strip control characters and zero-width characters.
        - Collapse runs of blank lines and trailing whitespace.
        - Reject input that is empty or whitespace-only after cleaning.
        - Decide whether to keep (or optionally drop) Markdown formatting.
    """
    raise NotImplementedError(
        "clean_text() is a scaffold placeholder. "
        "It will be implemented in the preprocessing milestone. "
        "See docs/tracker.md."
    )


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    """Split cleaned text into overlapping chunks.

    Chunks are the unit that gets embedded, stored and later retrieved, so
    their size directly affects both cost and answer quality.

    Args:
        text: Cleaned document text.
        chunk_size: Target maximum size of a chunk, measured in characters
            for the first implementation.
        overlap: Number of characters shared between consecutive chunks so
            that context crossing a boundary is not lost.

    Returns:
        A list of chunk strings in document order. An empty list is returned
        when ``text`` is empty or whitespace-only.

    Raises:
        ValueError: If ``chunk_size`` is not positive, or if ``overlap`` is
            negative or not smaller than ``chunk_size``.

    TODO:
        - Split on sentence boundaries first, then fall back to word bounds
          so chunks do not end mid-word.
        - Carry a small header (source + chunk index) into each chunk, or
          keep it as metadata for the vector store.
        - Handle documents shorter than ``chunk_size`` as a single chunk.
        - Log/return chunk count so tests can assert on it.
    """
    raise NotImplementedError(
        "chunk_text() is a scaffold placeholder. "
        "It will be implemented in the preprocessing milestone. "
        "See docs/tracker.md."
    )
