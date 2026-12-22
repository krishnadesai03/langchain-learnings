# Structured Output

## What is Structured Output?

By default, an LLM replies in plain text, which is unstructured. That's fine for talking to humans, but if you want to hand the output to someone else or build something with it, you need to convert it to a structured format like JSON.

That JSON can be used for:

- **API building:** return clean, predictable responses
- **Data extraction:** pull fields out of text (names, ratings, dates)
- **Agents:** let an agent use the data to take further actions

LLMs can talk to humans using text. With structured output, they can also talk to other systems.

## Two Kinds of Models

| Model | How to get structured output |
|-------|------------------------------|
| **Supports it natively** (for example OpenAI's ChatGPT) | Use the `with_structured_output()` function |
| **Doesn't support it** | Use output parsers (covered in [4_OUTPUT-PARSERS](../4_OUTPUT-PARSERS)) |

## Using `with_structured_output()`

Before invoking the model, call `with_structured_output()` and tell it the data format you want:

```python
structured_model = model.with_structured_output(Review)
result = structured_model.invoke("...review text...")
```

The format can be defined in three ways:

| Format | What it is | Runtime validation | Use it when |
|--------|-----------|--------------------|-------------|
| **TypedDict** | A Python way to describe the shape of a dictionary | No (only a hint) | You just need a simple structure |
| **Pydantic** | A Python validation and parsing library that keeps data correct, structured and type-safe | Yes | You need validation, defaults or type conversion (the usual best choice) |
| **JSON Schema** | A language-neutral way to describe JSON | Depends on the library used | You work across several languages (Python, Java, etc.) |

## Output Format: JSON vs Function Calling

Under the hood, the structured output is delivered in one of two ways:

| Method | Used for |
|--------|----------|
| **JSON** | API building and data extraction |
| **Function calling** | AI agents |
