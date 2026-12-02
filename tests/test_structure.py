"""Scaffold tests: verify the repository structure and placeholder API.

These tests deliberately do **not** test RAG behaviour. Their job is to fail
loudly if the project layout drifts or if a placeholder function silently
changes shape before it is implemented.

Run from the repository root:

    pytest -q
"""

from __future__ import annotations

import inspect
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]

EXPECTED_DIRS = [
    "data/raw",
    "data/processed",
    "src/ai_ready_pipeline",
    "src/ai_ready_pipeline/ingestion",
    "src/ai_ready_pipeline/preprocessing",
    "src/ai_ready_pipeline/embeddings",
    "src/ai_ready_pipeline/retrieval",
    "src/ai_ready_pipeline/rag",
    "tests",
    "docs",
]

EXPECTED_FILES = [
    "src/ai_ready_pipeline/__init__.py",
    "src/ai_ready_pipeline/ingestion/__init__.py",
    "src/ai_ready_pipeline/ingestion/loader.py",
    "src/ai_ready_pipeline/preprocessing/__init__.py",
    "src/ai_ready_pipeline/preprocessing/chunking.py",
    "src/ai_ready_pipeline/embeddings/__init__.py",
    "src/ai_ready_pipeline/embeddings/embedder.py",
    "src/ai_ready_pipeline/retrieval/__init__.py",
    "src/ai_ready_pipeline/retrieval/vector_store.py",
    "src/ai_ready_pipeline/rag/__init__.py",
    "src/ai_ready_pipeline/rag/pipeline.py",
    "tests/test_structure.py",
    "docs/architecture.md",
    ".gitignore",
    "README.md",
    "requirements.txt",
    "pyproject.toml",
]


def test_expected_directories_exist() -> None:
    """Every planned directory is present in the repository."""
    missing = [d for d in EXPECTED_DIRS if not (REPO_ROOT / d).is_dir()]
    assert not missing, f"Missing directories: {missing}"


def test_expected_files_exist() -> None:
    """Every planned file is present in the repository."""
    missing = [f for f in EXPECTED_FILES if not (REPO_ROOT / f).is_file()]
    assert not missing, f"Missing files: {missing}"


def test_raw_data_is_populated() -> None:
    """``data/raw`` ships with sample documents for local experimentation."""
    sample_docs = list((REPO_ROOT / "data" / "raw").glob("*.txt"))
    assert sample_docs, "Expected at least one sample .txt file in data/raw"


def test_processed_data_is_empty() -> None:
    """``data/processed`` holds generated artifacts and stays untracked."""
    processed = REPO_ROOT / "data" / "processed"
    generated = [
        p for p in processed.rglob("*") if p.is_file() and p.name != ".gitkeep"
    ]
    assert not generated, (
        "data/processed should contain no generated artifacts "
        f"(found: {[p.name for p in generated]})"
    )


def test_placeholder_functions_are_exported() -> None:
    """All seven planned entry points exist and are callable."""
    from ai_ready_pipeline.embeddings import create_embeddings
    from ai_ready_pipeline.ingestion import load_documents
    from ai_ready_pipeline.preprocessing import chunk_text, clean_text
    from ai_ready_pipeline.rag import generate_answer
    from ai_ready_pipeline.retrieval import search_similar_chunks, store_embeddings

    for func in (
        load_documents,
        clean_text,
        chunk_text,
        create_embeddings,
        store_embeddings,
        search_similar_chunks,
        generate_answer,
    ):
        assert callable(func), f"{func.__name__} is not callable"


@pytest.mark.parametrize(
    ("module_path", "func_name"),
    [
        ("ai_ready_pipeline.ingestion.loader", "load_documents"),
        ("ai_ready_pipeline.preprocessing.chunking", "clean_text"),
        ("ai_ready_pipeline.preprocessing.chunking", "chunk_text"),
        ("ai_ready_pipeline.embeddings.embedder", "create_embeddings"),
        ("ai_ready_pipeline.retrieval.vector_store", "store_embeddings"),
        ("ai_ready_pipeline.retrieval.vector_store", "search_similar_chunks"),
        ("ai_ready_pipeline.rag.pipeline", "generate_answer"),
    ],
)
def test_placeholders_raise_not_implemented(module_path: str, func_name: str) -> None:
    """Scaffold functions stay unimplemented until their milestone arrives."""
    import importlib

    module = importlib.import_module(module_path)
    func = getattr(module, func_name)

    signature = inspect.signature(func)
    assert signature.parameters, f"{func_name} must declare parameters"
    assert signature.return_annotation is not inspect.Signature.empty, (
        f"{func_name} must declare a return type"
    )
    assert func.__doc__, f"{func_name} must have a docstring"

    # Pass a dummy value for every required parameter: the stub must reject
    # the call with NotImplementedError, not with a TypeError about missing
    # arguments, which would hide the real contract.
    args = [
        [] if param.kind is inspect.Parameter.VAR_POSITIONAL else "dummy"
        for param in signature.parameters.values()
        if param.default is inspect.Parameter.empty
        and param.kind
        in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)
    ]

    with pytest.raises(NotImplementedError):
        func(*args)


def test_no_mcp_in_project() -> None:
    """MCP is explicitly out of scope for this proof of concept."""
    offenders = [
        p.name
        for p in REPO_ROOT.rglob("*")
        if p.is_file() and "mcp" in p.name.lower() and ".git" not in p.parts
    ]
    assert not offenders, f"MCP files should not exist yet: {offenders}"
