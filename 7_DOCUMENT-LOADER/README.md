# Document Loaders

## What is a Document Loader?

A document loader reads data from a source (a file, folder, website, etc.) and converts it into LangChain `Document` objects. Each `Document` has two parts:

- `page_content`: the text itself
- `metadata`: information about the source, such as the file path or page number

Whatever the source format, the output is always the same, so the rest of the pipeline doesn't care where the data came from.

## Where RAG Needs It

RAG (Retrieval-Augmented Generation) lets an LLM answer questions using your own data instead of only what it learned in training.

```
Load  →  Split  →  Embed  →  Store  →  Retrieve  →  Generate
  ↑
Document Loader (this step)
```

1. **Load** your data (PDFs, text files, web pages, etc.)
2. **Split** it into small chunks
3. **Embed** the chunks and **store** them in a vector database
4. At question time, **retrieve** the relevant chunks and pass them to the LLM to **generate** an answer

The document loader is the first step. Nothing else can happen until the data is loaded.

## Why It Is Needed

- LLMs don't know your private or recent data (company PDFs, notes, spreadsheets, live web pages).
- Data comes in many formats, and each needs its own parsing logic.
- Loaders give every format one standard `Document` structure, so splitters, embeddings and vector stores work the same way on all of them.
- Metadata is kept along with the text, so answers can point back to their source.

## Types of Document Loaders

| Loader | Source | Use it for |
|--------|--------|-----------|
| `TextLoader` | `.txt` files | Plain text, notes, logs |
| `PyPDFLoader` | `.pdf` files | Reports, papers, books (one `Document` per page) |
| `CSVLoader` | `.csv` files | Tabular data (one `Document` per row) |
| `WebBaseLoader` | Web page URLs | Articles and online content |
| `DirectoryLoader` | A folder of files | Loading many files at once, combined with another loader such as `PyPDFLoader` |

LangChain also provides many other loaders, such as Word, JSON, Notion and Google Drive. See the full list here: [Document loader integrations](https://docs.langchain.com/oss/python/integrations/document_loaders).

## Usage Pattern

Every loader works the same way:

```python
from langchain_community.document_loaders import TextLoader

loader = TextLoader("cricket.txt", encoding="utf-8")
docs = loader.load()          # list of Document objects

print(docs[0].page_content)   # the text
print(docs[0].metadata)       # source info
```
