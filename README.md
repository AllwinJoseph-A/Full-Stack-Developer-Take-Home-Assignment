# Prime Partners Take-Home Assignment

## Part A: Python Bug Fixes
* **Security Issue (SQL Injection):** The original query used direct string interpolation. I fixed this by implementing parameterized queries (`?`) to ensure the database driver safely sanitizes the input.
* **Logic Issue (Off-By-One):** The `range(len(line_items) - 1)` loop skipped the final item. I fixed this by directly iterating over the `line_items` list.
* **Precision Issue (Floating-Point):** Financial calculations using standard floats and aggressive rounding cause precision loss. I replaced floats with Python's `Decimal` module for exact monetary math and rounded to two decimal places (cents).

## Part B: React Bug Fixes
* **Lagging State:** Relying on a separate `filtered` state updated asynchronously after `setSearchTerm` caused a one-character lag. I fixed this by removing the `filtered` state entirely and deriving the filtered list natively during the render phase.
* **Rendering Instability:** The mapped list lacked unique keys. I added a `key={inv.id}` prop to the `<li>` elements to optimize React's rendering and prevent UI glitches.

## Assumptions Made
* **Data Schema:** I assumed the `invoices` objects passed to the React component contain unique `id` fields.
* **RAG Architecture:** I assumed the proposed system has access to dedicated layout-parsing models (OCR) for accurate table extraction.

## Future Improvements
* **Security & Testing:** With more time, I would write unit tests for the calculation logic and implement stricter input validation pipelines.
* **ML Optimization:** I would explore fine-tuning a specialized embedding model directly on tabular financial data to maximize the RAG system's structural retrieval accuracy.

---

## Part C: System Design (RAG for Finance)

### 1. Chunking Strategy: Prose vs. Tables
Standard tokenization works for prose (like contracts), where I'd use semantic chunking by natural boundaries (paragraphs) with slight token overlap. However, this destroys the rigid structure of financial tables (like invoices). I would route PDFs through a layout-aware OCR model to extract tables intact, convert them to a structured format (Markdown/HTML), and embed the table as a *single* cohesive chunk, prepended with an LLM-generated summary for better retrieval.

### 2. Query Execution: "What did we spend with Vendor X in Q2?"
This is a trap for standard RAG, which searches for semantic similarity rather than mathematical completeness. I would use an **Agentic Router**:
1.  **Intent Classification:** The router identifies the query as an *aggregation/analytical* request.
2.  **Routing:** Instead of querying the vector database, the prompt goes to a Text-to-SQL agent.
3.  **Execution:** The agent queries a structured, relational database containing extracted invoice metadata to get an exact mathematical sum.

### 3. Failure Mode: Hallucinated Aggregations (Top-K Truncation)
The biggest risk is the LLM confidently summing an incomplete set of documents due to context window limits (e.g., retrieving only 5 out of 50 invoices). To mitigate this, the system must have strict operational boundaries. If a user asks a math/aggregation question, the system is hardcoded to *decline* calculating sums over unstructured vector chunks and must fall back to the structured database, clearly stating its limitations if full structured data isn't available.