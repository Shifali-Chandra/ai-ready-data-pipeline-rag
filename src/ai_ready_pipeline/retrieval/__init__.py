"""Retrieval stage: persist vectors and run similarity search.

Planned responsibilities:
- write embeddings plus metadata (source file, chunk index) to a vector store
- load the store back on startup
- return the top-k most similar chunks for a query embedding

See ``docs/learning/04_vector_store.md`` for the learning guide.
"""

from ai_ready_pipeline.retrieval.vector_store import (
    search_similar_chunks,
    store_embeddings,
)

__all__ = ["store_embeddings", "search_similar_chunks"]
