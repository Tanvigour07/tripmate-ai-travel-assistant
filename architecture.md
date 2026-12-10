\# TripMate – System Architecture



```mermaid

flowchart TD

&#x20;   A\[User Query] --> B\[LangGraph Agent]

&#x20;   B --> C\[Planner - Ollama Qwen 2.5]

&#x20;   C --> D{Intent}

&#x20;   D -->|Out of Scope| H\[Final Response]

&#x20;   D -->|Clarification| H

&#x20;   D -->|In Scope| E\[Tool Executor]

&#x20;   E --> F\[Destination RAG Tool]

&#x20;   E --> G\[Weather Tool]

&#x20;   F --> I\[TF-IDF Retriever]

&#x20;   I --> J\[Destination Guide Documents]

&#x20;   G --> K\[Mock Weather Dataset]

&#x20;   J --> L\[Tool Results]

&#x20;   K --> L

&#x20;   L --> M\[Response Generator - Ollama]

&#x20;   M --> H

```



\## Main Components



1\. \*\*Agent Core:\*\* LangGraph manages the workflow.

2\. \*\*Planner:\*\* Local Ollama LLM selects appropriate tools.

3\. \*\*Destination RAG:\*\* TF-IDF and cosine similarity retrieve relevant guide sections.

4\. \*\*Weather Tool:\*\* Retrieves information from a mock weather dataset.

5\. \*\*Executor:\*\* Executes selected tools and handles errors.

6\. \*\*Response Generator:\*\* Combines tool results into a final answer.



\## Workflow



User Query → Planner → Tool Selection → Tool Execution → Response Generation → Final Answer.

