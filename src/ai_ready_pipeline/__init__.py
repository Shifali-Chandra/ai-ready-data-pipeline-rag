"""ai_ready_pipeline package.

A learning-focused proof-of-concept for an AI-ready data pipeline with RAG
(Retrieval-Augmented Generation).

The package is intentionally split into small sub-packages, one per pipeline
stage:

- ``ingestion``      -> load raw documents from disk
- ``preprocessing``  -> clean and chunk text
- ``embeddings``     -> turn text into vectors
- ``retrieval``      -> store and search vectors
- ``rag``            -> tie retrieval together with an LLM to answer questions

Every module currently ships placeholder functions only. See
``docs/architecture.md`` for the planned flow and ``docs/tracker.md`` for
what is implemented versus pending.
"""

__version__ = "0.1.0"

__all__ = ["__version__"]
