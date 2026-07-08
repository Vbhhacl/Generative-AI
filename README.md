# Generative AI (LangChain)

A small playground project demonstrating:

- LLM chat via **LangChain** (Mistral + optional HuggingFace backends)
- Movie information extraction using **Pydantic structured outputs**
- A simple Streamlit UI (movie extractor + personality chatbot)
- Embedding model experiments (OpenAI + HuggingFace)

---

## Project Structure

- `chatmodels/`
  - `chat.py` – quick chat invocation example
  - `chatbot.py` – personality-based chatbot class
  - `main.py` – Streamlit UI for the chatbot
  - `huggingface.py` – HuggingFace hosted endpoint example
  - `localmodel.py` – local HuggingFace model pipeline example
- `cinesage/`
  - `core.py` – movie extraction logic (CLI)
  - `UICore.py` – Streamlit UI for movie extraction
- `embeddingmodels/`
  - `embedding.py` – OpenAI embeddings example
  - `huggingface_embedding.py` – HuggingFace embeddings example
- `main.py` – placeholder entrypoint

---

## Requirements

See `requirements.txt`.

Key dependencies include:
- `langchain`, `langchain-core`, `langchain-community`, `langchain-mistralai`
- `python-dotenv`
- `streamlit`
- `faiss-cpu`, `tiktoken`
- `fastapi`, `uvicorn` (available if you extend the project)

---

## Setup

1. Create a virtual environment (recommended):
   - `python -m venv .venv`
   - `.
