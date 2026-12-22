# Self-RAG

## Problems with Traditional RAG

- **Always retrieves:** Retrieval runs on every query, even when the LLM could answer without it.
- **Blind trust in retrieval:** Whatever the retriever returns is passed straight to the LLM, relevant or not.
- **Unsupported answers:** Nothing checks whether the generated answer is actually backed by the retrieved context.
- **No self-correction:** Bad retrieval or bad generation goes straight to the user.

## How Self-RAG Solves Them

Self-RAG builds self-evaluation and reflection into the generation loop itself. The model critiques both the retrieved context and its own output, and decides whether to retrieve at all.

## Key Points

- **Self-evaluation inside the loop:** It critiques retrieval and output quality during generation.
- **Reflection tokens:** The model emits tokens such as `retrieve`, `is_relevant`, `is_supported` and `is_useful`, and uses them to score the context and responses.
- **Step-by-step self-critique:** Critique loops let it skip unnecessary retrieval and discard unsupported generations.

## When to Use Self-RAG

Choose Self-RAG when you want:

- fine-grained control over whether retrieval happens at all, and
- strict self-checking on every part of the answer, so each claim is supported by evidence.
