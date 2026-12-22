# Chains

## What is a Chain?

A chain connects several steps (a prompt, a model, a parser, and so on) into one pipeline, where the output of each step becomes the input of the next. You build the whole workflow once and run it with a single `invoke` call.

```python
chain = prompt | model | parser
result = chain.invoke({"topic": "cricket"})
```

The `|` operator links the steps. It works because each component is a [Runnable](../6_RUNNABLES).

## Why Chains Are Needed

- Real applications need more than one LLM call (generate, then summarize, then format).
- Without chains, you pass outputs between steps by hand.
- A chain makes the workflow reusable, readable and easy to extend.

## Types of Chains

### 1. Simple Chain

One straight line: prompt → model → parser.

```
Prompt  →  Model  →  Parser
```

**Use it for:** a single task, such as "give 5 facts about a topic".

### 2. Sequential Chain

Several steps in a row, where each LLM output feeds the next prompt.

```
Prompt 1  →  Model  →  Parser  →  Prompt 2  →  Model  →  Parser
```

**Use it for:** multi-stage tasks, such as writing a detailed report and then summarizing it.

### 3. Parallel Chain

Several chains run at the same time on the same input, then their results are merged.

```
              ┌→ Notes chain ─┐
Input text ───┤               ├→ Merge chain → Final document
              └→ Quiz chain  ─┘
```

Built with `RunnableParallel`.

**Use it for:** independent tasks on the same input, such as making notes and a quiz from one text. It can also use a different model for each branch.

### 4. Conditional Chain

The chain picks a path based on a condition, like if/else.

```
Feedback → Classify sentiment ─┬→ positive → positive reply
                               └→ negative → negative reply
```

Built with `RunnableBranch`. A parser such as `PydanticOutputParser` makes the classification reliable enough to branch on.

**Use it for:** routing, such as replying differently to positive and negative feedback.

## Quick Comparison

| Chain | Flow | Use it when |
|-------|------|-------------|
| Simple | A → B → C | One task, one answer |
| Sequential | Step 1 → Step 2 → ... | Each step depends on the previous output |
| Parallel | Branches side by side, then merge | Steps are independent and can run together |
| Conditional | Pick a path by a condition | Different inputs need different handling |

## Tip

`chain.get_graph().print_ascii()` prints the structure of a chain, which helps when debugging.
