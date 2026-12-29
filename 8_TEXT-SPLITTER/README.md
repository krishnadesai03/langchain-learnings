# Text Splitters (Chunking)

## What is Chunking?

Chunking is breaking a large document into smaller pieces (chunks) before it goes into a RAG pipeline. A text splitter does this. Two settings control it:

- `chunk_size`: the maximum size of each chunk
- `chunk_overlap`: how much text is shared between neighbouring chunks, so context isn't lost at the boundary

## Why It Is Needed

- **Context limits:** LLMs and embedding models can only handle a limited amount of text at once.
- **Better retrieval:** A small, focused chunk matches a question more precisely than a 100-page document, so the retriever finds the right part.
- **Lower cost and noise:** Only the relevant chunks go to the LLM, not the whole document.
- **Overlap keeps meaning:** Without it, a sentence or idea cut at a boundary can lose its context.

## Where It Fits in RAG

```
Load  →  Split  →  Embed  →  Store  →  Retrieve  →  Generate
           ↑
     Text Splitter (this step)
```

Splitting comes right after the document loader and before embedding. Each chunk is embedded and stored in the vector database, and the retriever later returns the best-matching chunks.

## Chunking Strategies and When to Use Which

| Strategy | Splitter | How it splits | Use it when |
|----------|----------|---------------|-------------|
| **Length-based** | `CharacterTextSplitter` | Fixed size by characters or tokens, on a single separator | You want a simple, predictable split, or you are testing quickly |
| **Text-structure based** | `RecursiveCharacterTextSplitter` | Tries paragraphs, then lines, then words, then characters, until chunks fit | General-purpose default for most text (articles, PDFs, notes) |
| **Document-structure based** | `RecursiveCharacterTextSplitter.from_language(...)` | Splits on language-specific boundaries (Markdown headings, Python classes and functions) | The content is code or Markdown and you want to keep logical blocks together |
| **Semantic** | `SemanticChunker` | Splits where the meaning changes, found by comparing embeddings | Topic boundaries matter more than size, and the extra embedding cost is acceptable |

**Rule of thumb:** start with `RecursiveCharacterTextSplitter`. Move to the language-aware version for code or Markdown, and to semantic chunking only when quality needs it.

## Usage Pattern

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(docs)   # docs come from a document loader
```

## Learn More

- [Text splitter integrations](https://docs.langchain.com/oss/python/integrations/splitters)
