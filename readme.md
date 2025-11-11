# Local LLM Apps — Python + LangChain + Ollama

A compact collection of examples showing how to build fully local LLM workflows using Ollama, LangChain, ChromaDB, and Python. Each script is self-contained and demonstrates a specific capability: prompting, retrieval-augmented generation (RAG), tool-calling agents, and direct Ollama SDK/REST usage.

## Quick Links (files in this repo)
- [ollama-with-langchain.py](ollama-with-langchain.py) — prompt template → LLM example
- [RAG-application-using-Ollama-and-Langchain.py](RAG-application-using-Ollama-and-Langchain.py) — embeddings + Chroma RAG
- [Tools-and-Agents-using-Ollama-and-Langchain.py](Tools-and-Agents-using-Ollama-and-Langchain.py) — tool-calling agent example
- [using-ollama-with-python.py](using-ollama-with-python.py) — raw Ollama SDK & REST examples

## Highlights
- Fully local, no cloud required.
- RAG with embeddings and ChromaDB.
- Tool-calling agents (DuckDuckGo, Wikipedia).
- Direct Ollama usage (pull, generate, chat) via Python SDK and REST.

## Setup — minimal
1. Install Ollama: https://ollama.com/download  
2. Create & activate venv:
```sh
python3 -m venv .venv
source .venv/bin/activate

pip install langchain langchain-core langchain-community langchain-text-splitters langchain-ollama ollama duckduckgo-search wikipedia python-dotenv

## Run examples
Activate your environment then:
```bash
python using-ollama-with-python.py
python ollama-with-langchain.py
python RAG-application-using-Ollama-and-Langchain.py
python Tools-and-Agents-using-Ollama-and-Langchain.py
```

## Troubleshooting
- If VS Code reports "Import 'ollama' could not be resolved", ensure the selected interpreter matches your venv/pipenv and `pip install ollama` was run there.
- Ensure Ollama daemon is running: `ollama list` or `pgrep ollama`.

