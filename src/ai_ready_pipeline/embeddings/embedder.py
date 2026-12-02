"""Turn text chunks into embedding vectors.

Placeholder module. Signatures, type hints and docstrings are final; the
bodies are not implemented yet.

No model is downloaded or called during the scaffold phase. The intended
backend for this project is a local embedding model served by LM Studio.
"""

from __future__ import annotations

from typing import Any


def create_embeddings(
    chunks: list[str],
    model: str | None = None,
) -> list[list[float]]:
    """Embed a list of text chunks into vectors.

    Args:
        chunks: Text chunks produced by ``chunk_text()``. Order is
            preserved so index ``i`` of the output corresponds to index
            ``i`` of the input.
        model: Identifier of the embedding model to use. When ``None``, a
            project default configured later (via environment variable or
            config file) is used.

    Returns:
        One dense vector per input chunk, each vector being a list of
        floats. Vectors are returned in the same order as ``chunks``.

    Raises:
        NotImplementedError: Always, until this stage is implemented.
        ConnectionError: When the local embedding endpoint (LM Studio) is
            not running or not reachable.

    TODO:
        - Read the embedding endpoint URL and model name from environment
          variables with sensible local defaults (LM Studio).
        - Send chunks in small batches to keep memory usage low.
        - Validate that every returned vector has the same dimensionality.
        - Attach a stable ``chunk_id`` to each vector for the vector store.
        - Surface a clear error if the server is offline instead of a raw
          connection traceback.
    """
    raise NotImplementedError(
        "create_embeddings() is a scaffold placeholder. "
        "It will be implemented in the embeddings milestone. "
        "See docs/tracker.md."
    )
