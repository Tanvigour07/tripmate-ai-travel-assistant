\# TripMate – AI Travel Assistant



TripMate is an AI-powered travel assistant built using Python, LangGraph, Ollama and Retrieval-Augmented Generation (RAG).



\## Features

\- Natural-language travel queries.

\- Destination guide retrieval using TF-IDF and cosine similarity.

\- Weather information using a mock dataset.

\- Dynamic tool selection using a local LLM.

\- Multi-tool execution for packing advice.

\- Out-of-scope request handling.

\- Structured JSON logging.

\- Automated testing with Pytest.



\## Technology Stack

\- Python 3.12

\- LangGraph

\- Ollama

\- Qwen 2.5 3B

\- Scikit-learn

\- TF-IDF

\- Pytest

\- Python-dotenv



\## Supported Destinations

\- Tokyo

\- Bangkok

\- Barcelona

\- Reykjavik



\## Installation

1\. Clone the repository.

2\. Create and activate a Python virtual environment.

3\. Install dependencies using `pip install -r requirements.txt`.

4\. Install Ollama and download the model using `ollama pull qwen2.5:3b`.

5\. Copy `.env.example` to `.env`.

6\. Start the Ollama service.



\## Run Tests

```bash

pytest -v

```



Current test result: 25 passed.



\## Limitations

\- Weather information uses a mock dataset, not live forecasts.

\- Destination information is limited to four supplied guides.

\- Flight and hotel booking are not supported.

\- The application currently runs locally without a frontend.



\## Future Improvements

\- Integrate a live weather API.

\- Add more destination guides.

\- Improve retrieval using semantic embeddings.

\- Add a web interface and caching.



\## Author

AI Agent Developer Technical Assessment Project.

