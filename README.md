# RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot for document-based question answering, built with FastAPI, NiceGUI, and managed using the `uv` package manager.

## Features
- Upload PDF documents and ask questions about their content
- FastAPI backend for chat and PDF parsing endpoints
- NiceGUI frontend for interactive chat
- OpenAI GPT-4o-mini integration via Agno
- Session-based chat history

---

## Prerequisites
- Python 3.12+
- [uv](https://github.com/astral-sh/uv) package manager (recommended for fast installs)
- OpenAI API key (set as environment variable `OPENAI_API_KEY`)

---

## Setup

1. **Clone the repository**
   ```sh
   git clone <repo-url>
   cd rag-chatbot-2
   ```

2. **Install dependencies with uv**
   ```sh
   uv pip install -r requirements.txt
   # or, if using pyproject.toml:
   uv pip install -r <(uv pip compile pyproject.toml)
   ```
   Or simply:
   ```sh
   uv pip install .
   # or, uv sync
   ```

3. **Set your OpenAI API key**
   ```sh
   $env:OPENAI_API_KEY = "sk-..."   # PowerShell
   # or
   export OPENAI_API_KEY="sk-..."   # Bash
   ```

---

## Running the Backend (FastAPI)

```sh
uv run uvicorn app.main:app --reload
```
- The API will be available at http://localhost:8000

---

## Running the Frontend (NiceGUI)

```sh
uv run python ui/ui.py
```
- The UI will be available at http://localhost:8080

---

## Usage
1. Open the UI in your browser (http://localhost:8080)
2. Enter a session ID (or use the default)
3. Upload a PDF (if supported by the UI)
4. Ask questions about the document

---

## Testing

```sh
uv run pytest -v
```

---

## Project Structure

- `app/` - FastAPI backend, agent logic, PDF parsing
- `ui/` - NiceGUI frontend
- `data/` - PDF storage (if needed)
- `tests/` - Unit and integration tests

---

## Architecture Overview & Abstractions

This project is designed with the simplest abstractions that work for a document-based RAG chatbot:

- **Backend (FastAPI):**
   - Exposes endpoints for chat streaming and PDF upload.
   - Handles session-based chat using a minimal in-memory store.
   - Uses Agno's `Agent` abstraction for OpenAI chat, with session history and streaming enabled.
   - PDF parsing is isolated in a single function, with strict size and content checks.

- **Frontend (NiceGUI):**
   - Provides a simple web UI for chat and PDF upload.
   - Communicates with the backend via HTTPX async calls.

**Why these abstractions?**
- Each component is as thin as possible, delegating state and logic to the underlying libraries (Agno, FastAPI, NiceGUI).
- No custom memory or database layer: session state is handled by Agno and in-memory dicts.
- PDF parsing is a single function, not a class or service.

---

## Cursor Configuration (Mandatory)

**Cursor** here refers to the session identifier (`session_id`) used throughout the backend and frontend:
- Every chat and document upload is tied to a `session_id`.
- This enables persistent, session-based chat history and context.
- The `session_id` is mandatory for all chat requests and is configurable in the UI.

---

## Trade-offs, Limitations, and Next Steps

### Trade-offs & Limitations
- **No persistent storage:** All session data is in-memory; restarting the server loses all history.
- **Single-user focus:** No authentication or multi-user management.
- **PDF size limit:** Files over 5MB are rejected for simplicity and performance.
- **No advanced retrieval:** Only basic PDF text extraction; no chunking, embedding, or vector search.
- **Minimal error handling:** Only basic validation and error messages.

### What to Add Next
- Persistent session/document storage (e.g., SQLite, Redis, or cloud DB)
- User authentication and multi-user support
- PDF chunking and semantic search (vector DB integration)
- More robust UI for document management and chat history
- Better error handling and user feedback
- Deployment scripts and Docker support

## Notes
- Make sure your OpenAI API key has access to the required models.
- For production, remove `--reload` from the Uvicorn command.
- For large PDFs (>5MB), the backend will reject the upload.

---

## License
MIT
