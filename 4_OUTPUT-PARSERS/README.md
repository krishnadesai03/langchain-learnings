# Output Parsers

## What are Output Parsers?

Output parsers in LangChain convert the raw response from an LLM into a structured format such as JSON, CSV or Pydantic models. They give your application consistency, validation and ease of use.

They are the way to get structured output from models that don't support `with_structured_output()` natively (see [3_STRUCTURED-OUTPUT](../3_STRUCTURED-OUTPUT)). They also work with models that do.

## Types of Output Parsers

### 1. String Output Parser (`StrOutputParser`)

Converts the model's raw response into a clean, simple text string and removes unnecessary metadata.

### 2. JSON Output Parser (`JsonOutputParser`)

Converts the LLM's unstructured text into a structured Python dictionary or list.

### 3. Structured Output Parser (`StructuredOutputParser`)

Extracts structured JSON data from the LLM response based on a predefined schema.

- You define a list of fields as `ResponseSchema` objects that the model should return.
- This ensures the output follows that structure.
- **Disadvantage:** there is no data validation.

### 4. Pydantic Output Parser (`PydanticOutputParser`)

A structured output parser that uses Pydantic models to enforce schema validation when processing LLM responses.

**Why use it?**

- Strict schema enforcement
- Type safety
- Easy validation
- Seamless integration

## Quick Comparison

| Parser | Output | Schema defined by you | Validation |
|--------|--------|-----------------------|------------|
| `StrOutputParser` | Plain string | No | No |
| `JsonOutputParser` | Dictionary or list | Optional | No |
| `StructuredOutputParser` | JSON based on `ResponseSchema` fields | Yes | No |
| `PydanticOutputParser` | Pydantic object | Yes | Yes |

## Usage Pattern

Parsers sit at the end of a chain, so the model's reply is parsed automatically:

```python
chain = prompt | model | parser
result = chain.invoke({"topic": "black holes"})
```

For the JSON, structured and Pydantic parsers, `parser.get_format_instructions()` produces text that tells the model what format to reply in. It is added to the prompt as a partial variable.
