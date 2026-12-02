# Architecture

> **Read this first:** this document describes the **planned** pipeline. With the
> exception of the project skeleton and the structure tests, **none of the stages
> below are implemented yet.** Every function raises `NotImplementedError` until
> its milestone is completed.

---

## The pipeline in one line

```
Documents → Ingestion → Cleaning → Chunking → Embeddings → Vector Store → Retrieval → LLM Answer
```

Think of it as two halves:

- **Offline (indexing) half** — runs once (or whenever documents change) and prepares the knowledge base: *Ingestion → Cleaning → Chunking → Embeddings → Vector Store*.
- **Online (query) half** — runs every time a user asks something: *Retrieval → LLM Answer*.

```
        OFFLINE / INDEXING                          ONLINE / QUERY

 data/raw/*.txt
        │
        ▼
   ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌────────────┐   ┌──────────────┐
   │Ingestion │ → │ Cleaning │ → │ Chunking │ → │ Embeddings │ → │ Vector Store │
   └──────────┘   └──────────┘   └──────────┘   └────────────┘   └──────┬───────┘
                                                                       │
                        user question ─────────────────────────────────┤
                                                                       ▼
                                                          ┌────────────────────┐
                                                          │     Retrieval      │
                                                          │ (top-k similarity) │
                                                          └─────────┬──────────┘
                                                                    ▼
                                                          ┌────────────────────┐
                                                          │     LLM Answer     │
                                                          │  + source files    │
                                                          └────────────────────┘
```

---

## Stage by stage

### 1. Documents — `data/raw/`

The starting point: plain `.txt` files sitting on disk. In this PoC there are a
few small sample documents that explain RAG concepts, so you always have
something to run against. Raw source documents are **committed** to git;
everything the pipeline *generates* goes to `data/processed/` and is
**ignored** by git.

- **Code:** none yet — files only.
- **Learning guide:** `docs/learning/01_ingestion.md` (local only, not in git).

### 2. Ingestion — `src/ai_ready_pipeline/ingestion/loader.py`

Reads the raw files into memory and attaches metadata (file name, path, size).
It turns "a folder of files" into a list of document dictionaries that the
rest of the pipeline can process without touching the filesystem again.

- **Function:** `load_documents(raw_dir) -> list[dict]`
- **Status:** placeholder.
- **Learning guide:** `docs/learning/01_ingestion.md` (local only, not in git).

### 3. Cleaning — `src/ai_ready_pipeline/preprocessing/chunking.py`

Normalises text so later stages see consistent input: unify line endings,
strip control and zero-width characters, collapse blank-line runs, drop
documents that end up empty. Validation happens here too — a document with no
usable content should be rejected early rather than embedded as an empty
vector.

- **Function:** `clean_text(text) -> str`
- **Status:** placeholder.
- **Learning guide:** `docs/learning/02_preprocessing.md` (local only, not in git).

### 4. Chunking — same module, `chunking.py`

Splits a long document into smaller overlapping pieces. A chunk must be small
enough for the embedding model to represent as one vector, yet large enough to
carry a single complete idea. Overlap between neighbouring chunks means a fact
sitting on a boundary is not lost.

- **Function:** `chunk_text(text, chunk_size=500, overlap=50) -> list[str]`
- **Status:** placeholder.
- **Learning guide:** `docs/learning/02_preprocessing.md` (local only, not in git).

### 5. Embeddings — `src/ai_ready_pipeline/embeddings/embedder.py`

Converts each chunk of text into a list of numbers (a vector) such that
semantically similar texts land close together. This is the step that makes
"search by meaning" possible instead of search by keyword.

- **Function:** `create_embeddings(chunks, model=None) -> list[list[float]]`
- **Status:** placeholder. No model is downloaded at scaffold time.
- **Planned backend:** a local embedding model served by **LM Studio**.
- **Learning guide:** `docs/learning/03_embeddings.md` (local only, not in git).

### 6. Vector Store — `src/ai_ready_pipeline/retrieval/vector_store.py`

Persists each vector next to the chunk text and its metadata (`source` file,
`chunk_index`). The metadata is what later allows an answer to cite where it
came from. The concrete database is deliberately not chosen yet; it will be
picked during the retrieval milestone.

- **Functions:** `store_embeddings(...) -> str`, `search_similar_chunks(...) -> list[dict]`
- **Status:** placeholders.
- **Learning guide:** `docs/learning/04_vector_store.md` (local only, not in git).

### 7. Retrieval — same module, `vector_store.py`

At query time the user's question is embedded with the **same** model used for
the chunks, then compared against everything in the store. The top-*k* closest
chunks are returned, best match first, each with its text, score and source.

- **Function:** `search_similar_chunks(query, top_k=4) -> list[dict]`
- **Status:** placeholder.
- **Learning guide:** `docs/learning/04_vector_store.md` (local only, not in git).

### 8. LLM Answer — `src/ai_ready_pipeline/rag/pipeline.py`

Builds a prompt from the question plus the retrieved chunks and asks a local
chat model (again via **LM Studio**) to answer using *only* that context. The
result is returned as a dictionary containing the answer text and the list of
source documents the chunks came from — so the reader can verify the claim.

- **Function:** `generate_answer(question, context_chunks=None, model=None) -> dict`
- **Status:** placeholder.
- **Learning guide:** `docs/learning/05_rag.md` (local only, not in git).

---

## Design choices in this PoC

| Choice | Why |
| --- | --- |
| One module per pipeline stage | Mirrors the mental model of the pipeline; easy to locate and replace. |
| Plain dicts instead of classes | Fewer concepts to learn while the shapes are still moving. |
| Type hints + docstrings on every function | Self-documenting signatures; testable with `pytest`. |
| Placeholders raise `NotImplementedError` | Impossible to mistake a stub for working code. |
| Local-only (LM Studio) | Free, offline, no API keys, no secrets in the repo. |
| No MCP, no Docker, no cloud | Keeps the PoC small enough to actually finish and understand. |

## Related documentation

- [`../README.md`](../README.md) — setup and commands

> **Local-only files:** `docs/tracker.md` (implementation status) and
> `docs/learning/` (per-concept learning guides) exist in your working copy but
> are excluded from version control via `.gitignore`, so they are not part of
> this list.
