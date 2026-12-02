"""Preprocessing stage: clean text and split it into chunks.

Planned responsibilities:
- normalise whitespace, strip control characters, drop empty input
- validate that documents meet minimum quality rules
- split long documents into overlapping chunks that fit an embedding model

See ``docs/learning/02_preprocessing.md`` for the learning guide.
"""

from ai_ready_pipeline.preprocessing.chunking import chunk_text, clean_text

__all__ = ["clean_text", "chunk_text"]
