# Corrective RAG (CRAG)

## Problems with Traditional RAG

- **Blind trust in retrieval:** Whatever the retriever returns is passed straight to the LLM, relevant or not.
- **Noisy chunks:** Irrelevant or partially relevant context leads to distracted or wrong answers (hallucinations).
- **Coverage gaps:** If the knowledge base doesn't contain the answer, the LLM still gets weak context and guesses.
- **No fallback:** There is no recovery path when retrieval fails.

## How CRAG Solves Them

CRAG adds a quality check *between* retrieval and generation, and falls back to other sources when retrieval is poor.

## Key Points

- **External quality gate:** CRAG evaluates the retrieved context *before generation*, i.e. before the LLM ever sees it.
- **Separate evaluator:** A dedicated evaluator triages each retrieved chunk as **correct**, **incorrect**, or **ambiguous**.
- **Knowledge refinement:** Useful content is kept and refined into focused knowledge strips, and the rest is dropped.
- **External fallbacks:** When local chunks are weak or missing, CRAG relies on web search or query rewriting to get better context.

## When to Use CRAG

Choose CRAG when your knowledge base:

- often lacks coverage for the questions asked, or
- returns noisy chunks,

so that web search or query rewriting can stop bad context from reaching the LLM.
