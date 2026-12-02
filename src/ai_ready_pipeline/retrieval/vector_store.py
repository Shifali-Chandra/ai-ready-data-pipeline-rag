"""Persist embeddings and run similarity search over them.

Placeholder module. Signatures, type hints and docstrings are final; the
bodies are not implemented yet.

The concrete vector database is deliberately not chosen yet; it will be
picked during the retrieval milestone and documented in ``docs/tracker.md``.
"""

from __future__ import annotations

from typing import Any


def store_embeddings(
    embeddings: list[list[float]],
    texts: list[str],
    metadata: list[dict[str, Any]] | None = None,
    persist_dir: str = "data/processed/vector_store",
) -> str:
    """Write embeddings, their source texts and metadata to a vector store.

    Args:
        embeddings: Vectors produced by ``create_embeddings()``.
        texts: The original chunk texts, index-aligned with ``embeddings``.
        metadata: Per-chunk metadata (``source``, ``chunk_index``, ...),
            index-aligned with ``embeddings``. Defaults to empty metadata
            for every chunk.
        persist_dir: Directory where the store is written so it can be
            reloaded without re-embedding.

    Returns:
        The path of the persisted vector store.

    Raises:
        ValueError: If the three index-aligned inputs have different lengths.
        NotImplementedError: Always, until this stage is implemented.

    TODO:
        - Choose a lightweight local vector store and record the choice.
        - Validate alignment of ``embeddings``, ``texts`` and ``metadata``.
        - Create the store idempotently (re-running replaces the old data).
        - Store chunk text alongside the vector so answers can cite it.
        - Keep all generated files under ``data/processed/`` (git-ignored).
    """
    raise NotImplementedError(
        "store_embeddings() is a scaffold placeholder. "
        "It will be implemented in the retrieval milestone. "
        "See docs/tracker.md."
    )


def search_similar_chunks(
    query: str,
    top_k: int = 4,
    persist_dir: str = "data/processed/vector_store",
) -> list[dict[str, Any]]:
    """Find the chunks most similar to ``query``.

    Args:
        query: Natural-language question from the user.
        top_k: How many chunks to return, best match first.
        persist_dir: Directory the vector store was written to.

    Returns:
        A list of ``top_k`` (or fewer) result dictionaries, each holding at
        least ``text``, ``score``, ``source`` and ``chunk_index``. Results
        are ordered from most to least similar.

    Raises:
        FileNotFoundError: If ``persist_dir`` does not contain a store yet.
        NotImplementedError: Always, until this stage is implemented.

    TODO:
        - Embed the query with the same model used for the chunks.
        - Run a cosine-similarity (or equivalent) search and take top_k.
        - Return both the chunk text and the metadata needed for citation.
        - Define what happens when ``top_k`` exceeds the number of chunks.
        - Document the score range so callers can filter weak matches later.
    """
    raise NotImplementedError(
        "search_similar_chunks() is a scaffold placeholder. "
        "It will be implemented in the retrieval milestone. "
        "See docs/tracker.md."
    )
