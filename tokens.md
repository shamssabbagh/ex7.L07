# Token Cost & Break-Even Analysis

## Per-Question Comparison (from `measure.md`, rows 9–10)

| method | cost per question | answer (full / partial) |
| --- | --- | --- |
| Direct reads of both Excel files (row 9) | ≈19,100 tokens | full |
| Graph queries on both knowledge graphs (row 10)* | ≈163,400 tokens | partial (could not compute top 5; only 1 country, India, had both values across both graphs) |

\* *Note: Row 10 includes failed `graphify.exe` command attempts (blocked by Windows Application Control) and an extra message.*

## Graph Build Cost (from `cost.json`)

| graph | input tokens | output tokens | total recorded build cost |
| --- | ---: | ---: | ---: |
| `kg-a\graphify-out\cost.json` | 0 | 0 | 0 |
| `kg-b\graphify-out\cost.json` | 0 | 0 | 0 |
| **Combined build cost** | **0** | **0** | **0** |

*Note: Both `cost.json` files record `0` input and `0` output tokens (placeholder values when host-agent semantic extraction usage is not logged back into `cost.json`), so the true build cost was higher than 0.*

## Break-Even Calculation

For `"build both graphs + graph queries"` to be cheaper than `"direct reads of both Excel files"` after $n$ questions:

$$B + n \cdot C_{\text{graph}} < n \cdot C_{\text{direct}} \implies n \cdot (C_{\text{direct}} - C_{\text{graph}}) > B$$

- Combined recorded build cost: $B = 0 + 0 = 0\text{ tokens}$
- Direct read cost per question: $C_{\text{direct}} \approx 19{,}100\text{ tokens}$
- Graph query cost per question: $C_{\text{graph}} \approx 163{,}400\text{ tokens}$
- Per-question difference: $C_{\text{direct}} - C_{\text{graph}} \approx 19{,}100 - 163{,}400 = -144{,}300\text{ tokens/question}$

**Break-even: Never (no break-even point exists).** Even with a recorded build cost of 0 tokens (and even further from breaking even once the unlogged build tokens are counted), each graph query costs ≈144,300 tokens *more* than reading both Excel files directly, so the cumulative cost gap only widens with every additional question—while still producing only a partial answer.

## When Would You Build a Graph?

Build a knowledge graph when working with a large, unstructured or mixed corpus—such as codebases, documentation, or research papers—where many recurring questions depend on tracing multi-hop conceptual relationships across files rather than exact numeric lookups. A graph only pays off economically when each graph query costs significantly fewer tokens than reading the raw files directly, allowing the upfront build cost to amortize over enough questions to pass a real break-even point. For small structured tables like Excel spreadsheets that require complete row-level joins and exact arithmetic, querying the tabular data directly is both far cheaper and strictly more accurate than building a semantic knowledge graph.
