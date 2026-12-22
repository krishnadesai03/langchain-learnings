# Prompts

## What is a Prompt?

A prompt is the input, an instruction or a query, given to a model to guide its output.

- **Text-based:** most prompts are plain text.
- **Multimodal:** some models, like ChatGPT, also accept images, audio, video and more.

## Types of Prompts

The prompt is what you pass to the model's `invoke` function. It comes in two forms: **single-turn** (one message) and **multi-turn** (a conversation).

### 1. Single-Turn (Single Chat)

One question, one answer. There is no memory of earlier messages.

| Kind | How | LangChain class |
|------|-----|-----------------|
| **Plain Q&A** | Pass the question directly as a string | `model.invoke("...")` |
| **Templated question** | Write the question once with `{placeholders}` and fill them in at run time | `PromptTemplate` |

```python
from langchain_core.prompts import PromptTemplate

template = PromptTemplate(
    template="Summarize the paper {paper_input} in a {style_input} style",
    input_variables=["paper_input", "style_input"],
)
prompt = template.invoke({"paper_input": "BERT", "style_input": "Beginner-Friendly"})
```

A template can also be saved to a file with `template.save('template.json')` and reloaded with `load_prompt(...)`, which helps when the same prompt is used in several places, such as a Streamlit app.

### 2. Multi-Turn (Multi Chat)

A back-and-forth conversation where earlier messages are sent along, so the model remembers the context. Each message has a role:

| Message | Role |
|---------|------|
| `SystemMessage` | Sets the model's behaviour ("You are a helpful assistant") |
| `HumanMessage` | What the user says |
| `AIMessage` | What the model replied |

| Kind | How | LangChain class |
|------|-----|-----------------|
| **Plain chat** (like ChatGPT) | You ask, the model answers, and the history is kept in a list of messages | `SystemMessage`, `HumanMessage`, `AIMessage` |
| **Chat with a template** | A reusable chat prompt with placeholders, optionally with a slot for past chat history | `ChatPromptTemplate`, `MessagesPlaceholder` |

**Plain chat**

```python
messages = [
    SystemMessage(content="You are a helpful Assistant."),
    HumanMessage(content="Tell me something about LangChain"),
]
result = model.invoke(messages)
messages.append(AIMessage(content=result.content))   # keep the history
```

**Chat with a template**

```python
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

chat_template = ChatPromptTemplate([
    ("system", "You are a helpful {domain} expert"),
    MessagesPlaceholder(variable_name="chat_history"),   # past messages go here
    ("human", "{query}"),
])
```

## Quick Guide

| Need | Use |
|------|-----|
| One-off question | Plain string |
| Same prompt, different inputs | `PromptTemplate` |
| Chatbot with memory | List of `SystemMessage` / `HumanMessage` / `AIMessage` |
| Reusable chat prompt, with or without history | `ChatPromptTemplate` + `MessagesPlaceholder` |
