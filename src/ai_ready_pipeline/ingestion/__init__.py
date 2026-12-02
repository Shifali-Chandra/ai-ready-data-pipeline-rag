"""Ingestion stage: load raw documents from disk.

Planned responsibilities:
- discover files in ``data/raw``
- read plain text (and later PDF/Markdown) into memory
- attach light metadata such as file name and path

See ``docs/learning/01_ingestion.md`` for the learning guide.
"""

from ai_ready_pipeline.ingestion.loader import load_documents

__all__ = ["load_documents"]
