# Runnables

## Why Runnables Came into the Picture

Before Runnables, the LangChain team noticed that building LLM applications meant following a typical order of steps, which needed a lot of manual coding. Each common pattern got its own chain:

- Input goes to an LLM, which gives an output: **LLM Chain**
- A natural-language query goes to a database and gets an output: **SQL Chain**
- Documents are retrieved and passed to the LLM, which gives an output: **Retrieval QA Chain**

This led to far too many chains, making the codebase heavy and complex. Runnables were introduced to fix this.

## What is a Runnable?

A Runnable is a unit of work that follows a simple pattern: **input → process → output**.

- **Common interface:** every Runnable supports the same methods, such as `invoke`, `batch` and `stream`.
- **Connectable:** because they share one interface, multiple Runnables can be connected together into a pipeline.

## Types of Runnables

### 1. Task-Specific Runnables

Core LangChain components that have been converted into Runnables so they can be used in pipelines. Each does one specific job.

Examples: `ChatOpenAI` (LLM calls), `PromptTemplate`, retrievers, output parsers.

### 2. Runnable Primitives

Fundamental building blocks for structuring execution logic in AI workflows. They don't do a task themselves. They orchestrate how other Runnables run.

| Primitive | What it does |
|-----------|--------------|
| `RunnableSequence` | Runs multiple parts one after another |
| `RunnableParallel` (also called `RunnableMap`) | Runs multiple parts at the same time |
| `RunnablePassthrough` | Returns the input as it is |
| `RunnableLambda` | Turns a normal Python function into a Runnable so it can be used in a chain |
| `RunnableBranch` | Chooses which path to run based on a condition (if/else) |

## Learn More

- [LangChain Runnable interface](https://docs.langchain.com/oss/python/langchain/overview)
