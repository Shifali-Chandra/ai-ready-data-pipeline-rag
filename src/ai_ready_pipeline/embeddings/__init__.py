"""Embeddings stage: convert text chunks into numeric vectors.

Planned responsibilities:
- call an embedding model (LM Studio local endpoint or a small local model)
- return one vector per chunk plus a stable chunk identifier
- keep batching simple so the pipeline stays easy to read

See ``docs/learning/03_embeddings.md`` for the learning guide.
"""

from ai_ready_pipeline.embeddings.embedder import create_embeddings

__all__ = ["create_embeddings"]
