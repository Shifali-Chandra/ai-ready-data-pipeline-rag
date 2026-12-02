"""RAG stage: combine retrieved context with an LLM to answer a question.

Planned responsibilities:
- build a prompt from the user query and the retrieved chunks
- call a chat model served by LM Studio
- return the answer together with the source documents it came from

See ``docs/learning/05_rag.md`` for the learning guide.
"""

from ai_ready_pipeline.rag.pipeline import generate_answer

__all__ = ["generate_answer"]
