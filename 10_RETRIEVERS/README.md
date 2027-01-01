# Retrievers

## What is a Retriever?

A retriever is a LangChain component that fetches relevant documents from a data source in response to a user's query. In RAG, it sits between the stored data and the LLM.

```
Load  →  Split  →  Embed  →  Store  →  Retrieve  →  Generate
                                          ↑
                                  Retriever (this step)
```

Retrievers fall into two kinds:

1. **Based on the document source:** where the documents come from
2. **Based on the search strategy:** how the search is done

---

## 1. Document Source-Based Retrievers

### Wikipedia Retriever

Queries the Wikipedia API to fetch relevant content.

- The query is sent to the Wikipedia API.
- The API finds the most relevant articles.
- The results come back as LangChain `Document` objects.

### Vector Store Retriever

The most common retriever in LangChain. It searches a vector store by semantic similarity.

1. Documents are converted to dense vector embeddings by an embedding model and stored in the vector store.
2. The user query is converted to a vector in the same way.
3. The retriever compares the query vector with the document vectors.
4. It returns the top most similar documents.

---

## 2. Search Strategy-Based Retrievers

### MMR (Maximal Marginal Relevance)

Picks results that are relevant to the query *and* different from each other, which reduces redundancy.

- Controlled by `lambda_mult`, from 0 to 1:
  - `0`: most diverse
  - `1`: most similar (most relevant)
- Use it when plain similarity search returns near-duplicate chunks.

### Multi-Query Retriever

Reduces ambiguity in a user's question by searching with several versions of it.

1. An LLM generates *n* variations of the user's question.
2. The retriever searches the database for each variation.
3. The results are merged and the top ones are kept (for example, the top 5).

### Contextual Compression Retriever

An advanced retriever that improves retrieval quality by compressing the retrieved documents and keeping only the content relevant to the query.

1. The retriever fetches documents for the query (Doc 1, Doc 2, ...).
2. The query and documents are sent to an LLM.
3. The LLM trims each one to its relevant part (Doc 1 becomes Doc 1', Doc 2 becomes Doc 2').

**Advantages**

- Curates the retrieved information
- Reduces context length
- Improves answer accuracy in RAG pipelines

---

## Quick Comparison

| Retriever | Use it when |
|-----------|-------------|
| Wikipedia | You need general knowledge from Wikipedia |
| Vector store | Searching your own documents by meaning (the default choice) |
| MMR | Results are repetitive and you want variety |
| Multi-query | Questions are vague or can be phrased in different ways |
| Contextual compression | Retrieved documents are long and mostly irrelevant text |

## Learn More

- [Retriever integrations](https://docs.langchain.com/oss/python/integrations/retrievers)
