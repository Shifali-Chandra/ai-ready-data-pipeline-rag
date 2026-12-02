"""Load raw documents from disk.

This is the first stage of the pipeline. It is a placeholder: the function
signature, type hints and docstring are final, but the body is not
implemented yet.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


def load_documents(raw_dir: str | Path) -> list[dict[str, Any]]:
    """Load every text document found in ``raw_dir``.

    The directory usually points at ``data/raw``. Each returned dictionary
    represents one document and is expected to carry at least:

    - ``text``: the full document text
    - ``source``: the file path the text came from
    - ``metadata``: free-form metadata (file name, size, load timestamp, ...)

    Args:
        raw_dir: Directory to scan for supported source files
            (``.txt`` initially, Markdown/PDF later).

    Returns:
        A list of document dictionaries, one per file that was read
        successfully. Files that cannot be read are skipped and reported.

    Raises:
        FileNotFoundError: If ``raw_dir`` does not exist.

    TODO:
        - Walk ``raw_dir`` recursively and filter by supported extension.
        - Read each file as UTF-8 text and build the document dictionary.
        - Collect per-file metadata (name, path, byte size, mtime).
        - Decide how to handle unreadable or binary files (skip + warn).
        - Keep the function pure: no network access, no model calls.
    """
    raise NotImplementedError(
        "load_documents() is a scaffold placeholder. "
        "It will be implemented in the ingestion milestone. "
        "See docs/tracker.md."
    )
