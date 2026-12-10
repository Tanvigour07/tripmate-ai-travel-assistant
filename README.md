\# TripMate – AI-Powered Travel Assistant



TripMate is an AI-powered travel assistant that helps users get destination-specific travel information, weather forecasts, packing recommendations, and basic travel safety guidance.



It uses a local LLM through Ollama, a Retrieval-Augmented Generation (RAG) pipeline for destination information, and a custom agent workflow built with LangGraph.



\## 1. Features



\- Understands natural-language travel queries.

\- Dynamically selects the appropriate tools.

\- Retrieves destination information using TF-IDF-based retrieval.

\- Provides weather forecasts using a mock assessment dataset.

\- Supports multi-tool execution for queries that require both destination information and weather.

\- Handles unsupported requests, such as flight and hotel bookings.

\- Maintains a visible tool execution trace.

\- Includes structured JSON logging and error handling.



\## 2. Technology Stack



| Component | Technology |

|---|---|

| Language | Python 3.12 |

| Agent workflow | LangGraph |

| LLM | Ollama – Qwen 2.5 3B |

| RAG retrieval | Scikit-learn TF-IDF |

| Similarity | Cosine similarity |

| API communication | Requests |

| Configuration | python-dotenv |

| Testing | Pytest |

| Logging | Python logging with JSON formatting |



\## 3. Architecture



The application follows a modular, layered architecture.



1\. \*\*Agent Planner:\*\* Understands the user query and creates a JSON execution plan.

2\. \*\*Executor:\*\* Executes the selected tools and captures their results.

3\. \*\*RAG Pipeline:\*\* Loads destination documents, splits them into sections, and retrieves relevant information.

4\. \*\*Weather Tool:\*\* Returns weather information from the mock dataset.

5\. \*\*Response Generator:\*\* Uses the tool results to generate a natural-language response.

6\. \*\*Logging:\*\* Records planning decisions, tool arguments, execution results, and errors.



See \[architecture.md](architecture.md) for the system architecture diagram.



\## 4. Available Tools



\### Destination Guide Tool



Function signature:



`search\_destination\_guide(query: str) -> List\[str]`



Retrieves relevant information from the destination guide documents.



Supported destinations:

\- Tokyo

\- Bangkok

\- Barcelona

\- Reykjavik



The destination documents contain:

\- Visa \& Entry

\- Best Time to Visit

\- Local Customs

\- Packing Tips

\- Safety \& Health



\### Weather Tool



Function signature:



`get\_weather\_forecast(city: str, date\_or\_month: str) -> dict`



Returns forecast information from the local mock dataset, including:

\- City

\- Period

\- Temperature

\- Weather condition

\- Rain probability

\- Data source



\*\*Note:\*\* Weather information is mocked for this assessment and is not a live weather API.



\## 5. Project Structure



```text

tripmate-agent/

│

├── app/

│   ├── agent/

│   │   ├── state.py

│   │   ├── llm.py

│   │   ├── planner.py

│   │   ├── executor.py

│   │   └── graph.py

│   │

│   ├── rag/

│   │   ├── document\_loader.py

│   │   ├── chunker.py

│   │   └── retriever.py

│   │

│   ├── tools/

│   │   ├── destination\_tool.py

│   │   └── weather\_tool.py

│   │

│   └── logging\_config.py

│

├── data/

│   ├── tokyo.txt

│   ├── bangkok.txt

│   ├── barcelona.txt

│   └── reykjavik.txt

│

├── test\_chunker.py

├── test\_destination\_tool.py

├── test\_executor.py

├── test\_graph.py

├── test\_loader.py

├── test\_planner.py

├── test\_retriever.py

├── test\_weather.py

│

├── requirements.txt

├── README.md

├── architecture.md

└── .env.example

```



\## 6. Setup and Installation



\### Prerequisites



\- Python 3.10 or above

\- Git

\- Ollama



\### Step 1: Clone the repository



```bash

git clone https://github.com/Tanvigour07/tripmate-ai-travel-assistant.git

cd tripmate-ai-travel-assistant

```



\### Step 2: Create a virtual environment



```bash

python -m venv venv

```



Activate it on Windows:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### Step 3: Install dependencies



```bash

pip install -r requirements.txt

```



\### Step 4: Configure Ollama



Install Ollama and download the model:



```bash

ollama pull qwen2.5:3b

```



Make sure the Ollama service is running.



\### Step 5: Configure environment variables



Create a `.env` file in the project root:



```env

OLLAMA\_URL=http://localhost:11434/api/chat

MODEL\_NAME=qwen2.5:3b

```



\### Step 6: Run the application



Import and invoke the agent:



```python

from app.agent.graph import run\_tripmate



result = run\_tripmate("What are the visa requirements for Tokyo?")



print(result\["final\_answer"])

print(result\["tool\_trace"])

```



\## 7. Example Execution Traces



\### Example 1: Single-tool execution



\*\*User query:\*\*



"What are the visa requirements for Tokyo?"



\*\*Agent decision:\*\*

\- Intent: `in\_scope`

\- Selected tool: `search\_destination\_guide`



\*\*Execution result:\*\*



The destination guide retrieves the Tokyo Visa \& Entry section. The LLM generates a response based on the retrieved information.



\### Example 2: Multi-tool execution



\*\*User query:\*\*



"What should I pack for Tokyo in July?"



\*\*Agent decision:\*\*

\- Intent: `in\_scope`

\- Selected tools:

&#x20; - `search\_destination\_guide`

&#x20; - `get\_weather\_forecast`



\*\*Execution result:\*\*



\- RAG retrieves Tokyo's packing tips.

\- Weather tool returns the July mock forecast.

\- The LLM combines both results into one response.



\### Example 3: Out-of-scope request



\*\*User query:\*\*



"Book a flight to Tokyo."



\*\*Agent decision:\*\*

\- Intent: `out\_of\_scope`

\- Selected tools: None



\*\*Execution result:\*\*



The agent politely informs the user that flight and hotel bookings are not supported.



\### Example 4: Weather lookup



\*\*User query:\*\*



"Get the weather forecast for Tokyo in July."



\*\*Agent decision:\*\*

\- Intent: `in\_scope`

\- Selected tool: `get\_weather\_forecast`



The weather tool returns the available mock forecast for the requested city and period.



\## 8. Testing



The project uses Pytest for automated testing.



Test coverage includes:

\- Destination document loading.

\- Document chunking.

\- Destination retrieval.

\- Weather tool responses.

\- Planner tool selection.

\- Multi-tool planning.

\- Out-of-scope request handling.

\- Executor success and failure handling.

\- Agent workflow integration.



Run the test suite:



```bash

pytest -v

```



\*\*Current test result:\*\* 25 tests passed.



\## 9. Design Decisions



\- \*\*Local LLM:\*\* Ollama and Qwen 2.5 3B were selected to avoid paid API usage and keep inference local.

\- \*\*Custom planning workflow:\*\* The planner generates a structured tool plan, while the executor handles tool calls separately.

\- \*\*TF-IDF retrieval:\*\* A lightweight retrieval approach was selected to keep the assessment simple and avoid requiring an external vector database.

\- \*\*Mock weather data:\*\* A local dataset was used instead of a paid or live weather API.

\- \*\*Modular architecture:\*\* Agent, RAG, tools, and logging are separated to make future changes easier.

\- \*\*Structured traces:\*\* Tool decisions and execution results are recorded for debugging and transparency.



\## 10. Assumptions and Limitations



\- The destination guide dataset is simplified assessment data, not an authoritative source for current travel requirements.

\- Visa requirements depend on nationality and can change. Users should verify them with official government or embassy sources.

\- Weather forecasts are mocked and are not live forecasts.

\- Only four destinations are included.

\- Flight booking and hotel booking are outside the application's scope.

\- Response quality depends on the local LLM and the retrieved information.

\- The application requires Ollama and the configured local model to be available.



\## 11. Scalability and Future Improvements



\### Adding more destinations

New destination guide documents can be added to the data directory. The document loader and retrieval pipeline can then be extended to support them.



\### Caching

Frequently requested destination information and weather responses can be cached to reduce repeated processing and improve response time.



\### Cost management

Local inference avoids per-request hosted LLM API charges. If the system moves to a hosted model, token usage and request limits should be monitored.



\### Latency optimization

Possible improvements include smaller or faster models, optimized retrieval, caching, and parallel execution of independent tools.



\### Future enhancements

\- Integrate a live weather API.

\- Use official visa information sources.

\- Add more destinations and languages.

\- Add persistent conversation memory.

\- Introduce a production vector database.

\- Add monitoring and deployment support.



\## 12. Repository



GitHub: https://github.com/Tanvigour07/tripmate-ai-travel-assistant



\---



\*\*TripMate – AI-powered travel assistance using agentic workflows and RAG.\*\*

