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
   - `.venv\Scripts\activate`

2. Install dependencies:
   - `pip install -r requirements.txt`

3. Configure environment variables:
   - Create a `.env` file in the project root.
   - Add the required API keys for whichever provider(s) you use (Mistral / OpenAI / etc.).

---

## Run the Streamlit Apps

### 1) Movie Information Extractor

Runs the Streamlit app defined in `cinesage/UICore.py`.

```bash
streamlit run cinesage/UICore.py
```

Paste a movie description paragraph and the app returns structured JSON (title, cast, genre, etc.).

### 2) AI Personality Chatbot

Runs the Streamlit app defined in `chatmodels/main.py`.

```bash
streamlit run chatmodels/main.py
```

---

## Run the CLI Movie Extractor

`cinesage/core.py` is a simple command-line version.

```bash
python cinesage/core.py
```

It prompts for a paragraph and prints the model output.

---

## Notes / Extending

- The movie extraction uses `PydanticOutputParser` with a `Movie` schema.
- If you add a new provider/model, keep the same prompt + parser pattern so outputs remain structured.

---

## License

Add a license file or update this section as needed.

