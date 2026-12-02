"""End-to-end RAG orchestration: retrieve context, then generate an answer.

Placeholder module. Signatures, type hints and docstrings are final; the
body is not implemented yet.

The chat model is expected to be served locally by LM Studio. Nothing is
downloaded or called during the scaffold phase.
"""

from __future__ import annotations

from typing import Any


def generate_answer(
    question: str,
    context_chunks: list[dict[str, Any]] | None = None,
    model: str | None = None,
) -> dict[str, Any]:
    """Answer ``question`` using retrieved context chunks.

    When ``context_chunks`` is ``None`` the function is expected to run the
    retrieval step itself, so callers can either wire the stages manually
    or call this single entry point.

    Args:
        question: The user's natural-language question.
        context_chunks: Chunks returned by ``search_similar_chunks()``. Each
            chunk needs at least ``text`` and ``source`` so the answer can
            be cited. Defaults to ``None``, meaning "retrieve for me".
        model: Identifier of the chat model to use. When ``None``, the
            project default configured later is used.

    Returns:
        A dictionary with at least:

        - ``answer``: the generated answer text
        - ``sources``: list of source references used for the answer
        - ``question``: the original question, echoed back

    Raises:
        NotImplementedError: Always, until this stage is implemented.
        ConnectionError: When the local chat endpoint is not reachable.

    TODO:
        - Retrieve chunks when ``context_chunks`` is ``None``.
        - Build a prompt that pastes the context and asks for a grounded
          answer, instructing the model to say "I don't know" when the
          context is insufficient.
        - Call the LM Studio chat completions endpoint.
        - Collect unique source files from the chunks into ``sources``.
        - Return empty context handling gracefully (no chunks found).
    """
    raise NotImplementedError(
        "generate_answer() is a scaffold placeholder. "
        "It will be implemented in the RAG milestone. "
        "See docs/tracker.md."
    )
