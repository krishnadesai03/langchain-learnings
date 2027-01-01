# Vector Stores

## What is a Vector Store?

A vector store is a system designed to store and retrieve data represented as numerical vectors (embeddings).

**Key features**

- **Storage:** keeps vectors along with their original text and metadata
- **Similarity search:** finds the vectors closest in meaning to a query vector
- **Indexing:** speeds up search using techniques such as clustering and approximate nearest neighbor (ANN)
- **CRUD operations:** create, read, update and delete vectors

**Use cases**

- Semantic search
- RAG (Retrieval-Augmented Generation)
- Recommender systems
- Image and multimedia search

## Where It Fits in RAG

```
Load  →  Split  →  Embed  →  Store  →  Retrieve  →  Generate
                              ↑
                        Vector Store (this step)
```

Chunks are converted to embeddings and saved in the vector store. At question time, the question is embedded too, and the store returns the most similar chunks to send to the LLM.

## Vector Store vs Vector Database

| | Vector Store | Vector Database |
|---|---|---|
| **Main purpose** | Storage and retrieval of vectors | Storage and retrieval, plus full database capabilities |
| **Distributed storage / backup** | Not typical | Yes |
| **ACID transactions** | Not typical | Yes |
| **Concurrency** | Limited | Yes |
| **Authentication** | Not typical | Yes |
| **Best for** | Prototypes, learning, small or local projects | Production systems at scale |
| **Relationship** | Every vector store is not a vector database, because it may lack the database properties | Every vector database is also a vector store, since it can store and search vectors |
| **Examples** | FAISS, Annoy, ScaNN, HNSWlib | Weaviate, Pinecone, Qdrant, ChromaDB |

## Learn More

- [Vector store integrations](https://docs.langchain.com/oss/python/integrations/vectorstores)
