# AI-Ready Data Pipeline with RAG

A small, learning-focused proof-of-concept that builds a **Retrieval-Augmented Generation (RAG)** pipeline in Python, one stage at a time.

> **Status: scaffold only.** The repository structure, placeholder functions, tests and documentation are in place. **The RAG pipeline is not implemented yet** — every entry-point function currently raises `NotImplementedError`. See [`docs/architecture.md`](docs/architecture.md) for the planned design.

---

## 1. Project overview

This project is a personal learning exercise. The goal is to understand each component of a RAG system by implementing it yourself, in small steps, with readable code rather than a framework that hides the mechanics.

Everything runs **locally** on your own machine:

- Documents live in plain files under `data/raw/`.
- The chat and embedding models are served locally by **LM Studio** (your chosen replacement for Ollama).
- No cloud services, no API keys, no Docker, no deployment.

## 2. Project objective

Build a Python RAG pipeline that can:

1. Load text documents.
2. Clean and validate text.
3. Split documents into smaller chunks.
4. Generate embeddings for each chunk.
5. Store embeddings and metadata in a vector database.
6. Retrieve relevant chunks for a user query using similarity search.
7. Use the retrieved context to generate an answer with an LLM.
8. Return the answer together with its source document information.

The initial version works against a small collection of sample text documents in `data/raw/`.

## 3. Scope of this PoC

**In scope**

- A local, file-based RAG pipeline over plain text documents.
- Placeholder functions with type hints and docstrings for every stage.
- A test suite that validates the project structure.
- Documentation: architecture, implementation tracker, per-concept learning guides.

**Out of scope (explicitly)**

- **MCP** — not required for the core pipeline. No MCP packages, directories, servers or configuration. It may be considered later as an optional extension once RAG works end-to-end.
- Docker, cloud infrastructure, external APIs, deployment.
- Production concerns: authentication, monitoring, scaling, rate limiting.
- Downloading or running any AI model during this initial setup.
- Any invented datasets, metrics or evaluation results.

## 4. Planned pipeline flow

```
Documents
   ↓
Ingestion        load files from data/raw
   ↓
Cleaning         normalise and validate text
   ↓
Chunking         split into overlapping pieces
   ↓
Embeddings       turn each chunk into a vector
   ↓
Vector Store     persist vectors + text + metadata
   ↓
Retrieval        top-k similarity search for a query
   ↓
LLM Answer       generate an answer from the retrieved context
```

Full explanation of each stage: [`docs/architecture.md`](docs/architecture.md).

## 5. Project structure

```
ai-ready-data-pipeline-rag/
│
├── data/
│   ├── raw/                  # Sample source documents (committed)
│   └── processed/            # Generated artifacts (git-ignored)
│
├── src/
│   └── ai_ready_pipeline/
│       ├── __init__.py
│       ├── ingestion/
│       │   ├── __init__.py
│       │   └── loader.py             # load_documents()
│       ├── preprocessing/
│       │   ├── __init__.py
│       │   └── chunking.py           # clean_text(), chunk_text()
│       ├── embeddings/
│       │   ├── __init__.py
│       │   └── embedder.py           # create_embeddings()
│       ├── retrieval/
│       │   ├── __init__.py
│       │   └── vector_store.py       # store_embeddings(), search_similar_chunks()
│       └── rag/
│           ├── __init__.py
│           └── pipeline.py           # generate_answer()
│
├── tests/
│   ├── __init__.py
│   └── test_structure.py     # Verifies layout + placeholder API
│
├── docs/
│   └── architecture.md       # Pipeline explained stage by stage
│
├── .gitignore
├── README.md
├── requirements.txt
└── pyproject.toml
```

## 6. Windows setup instructions

Prerequisites:

- Windows 10/11
- Python **3.11 or 3.12** — this project's virtual environment runs on **Python 3.12**
- Git for Windows
- VS Code
- LM Studio installed (used later, for embeddings and chat)

Open a terminal in VS Code with **`` Ctrl + ` ``** (or *Terminal → New Terminal*).

### 6.1 Clone and enter the repository

```powershell
cd "C:\Users\shifa\OneDrive\Desktop 1\AI-RAG-PIPELINE-PROJECT"
git clone <your-repo-url> ai-ready-data-pipeline-rag
cd ai-ready-data-pipeline-rag
```

If you already have the empty repository locally, just `cd` into it.

### 6.2 Create the virtual environment

A virtual environment keeps this project's packages isolated from the rest of your system.

```powershell
py -3.12 -m venv .venv
```

This pins the environment to Python 3.12 (use plain `python -m venv .venv` only if your default `python` is already 3.12).

### 6.3 Activate it

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation scripts, run this once in an **elevated** PowerShell, then reopen VS Code:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Alternative for Command Prompt: `.\.venv\Scripts\activate.bat`

You should see `(.venv)` at the start of your prompt. VS Code usually detects the environment automatically; if not, press `Ctrl+Shift+P` → **Python: Select Interpreter** → choose `./.venv/`.

### 6.4 Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
```

The last command installs this project in editable mode so `import ai_ready_pipeline` works from anywhere in the repository.

`requirements.txt` is intentionally minimal (testing only). AI libraries are added later, stage by stage.

## 7. How to run tests

```powershell
pytest -q
```

All tests should pass. They check that:

- every planned directory and file exists,
- `data/raw` contains sample documents,
- `data/processed` contains no generated artifacts,
- all seven entry-point functions exist, are type-hinted and documented,
- those functions still raise `NotImplementedError` (i.e. no fake implementation),
- no MCP files have been introduced.

## 8. Verifying the project setup

```powershell
python -c "import ai_ready_pipeline; print(ai_ready_pipeline.__version__)"
pytest -q
git status
```

Expected: the version prints as `0.1.0`, tests pass, and `git status` shows a clean working tree after the initial commit.

## 9. Documentation map

| File | Purpose |
| --- | --- |
| [`README.md`](README.md) | Setup, structure, how to run |
| [`docs/architecture.md`](docs/architecture.md) | What each pipeline stage does |

> An implementation tracker and per-concept learning guides live locally in
> `docs/` but are intentionally excluded from version control (see
> `.gitignore`).

## 10. License

MIT — see `pyproject.toml`.
