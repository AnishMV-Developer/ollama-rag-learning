# Ollama RAG Learning

**A hands-on journey from a local AI chatbot to a document-aware RAG assistant using Ollama, LangChain, and MongoDB.**

This repository is my step-by-step AI engineering learning project. I am starting with a reusable local chat application, then adding prompt templates, document retrieval, embeddings, vector search, and eventually a web interface and agent workflows.

> **Current milestone:** Project 1, Local AI Chat. Project 2, Prompt Templates, is next. The repository is a learning project, not a production-ready service.

## Highlights

Project 1 includes the following implementation goals:

- Run a local language model via **Ollama**, without a paid cloud API key.
- Use **LangChain's `ChatOllama`** integration.
- Configure the model through a `.env` file.
- Keep Ollama integration in a reusable `OllamaClient` class.
- Stream responses into the terminal as they arrive.
- Keep in-memory chat history for multi-turn questions.
- Limit context sent to the model to recent conversation turns.
- Handle connection problems, failed generation, empty prompts, and keyboard interrupts.
- Use commands to inspect or clear chat history.

**Note:** Chat history is held in memory and is lost when the program exits. There is no MongoDB connection or document retrieval in Project 1.

## Tech Stack

| Component | Technology |
| --- | --- |
| Language | Python 3 |
| Local model runtime | Ollama |
| LLM integration | `langchain-ollama` |
| Configuration | `python-dotenv` |
| Vector database (planned) | MongoDB Atlas Vector Search |
| Web app (planned) | Streamlit |
| Agents (planned) | LangGraph |

## Project Layout

```text
ollama-rag-learning/
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── docs/                          # Notes to index in a future RAG project
└── src/
    ├── __init__.py
    ├── config/
    │   ├── __init__.py
    │   └── settings.py
    ├── services/
    │   ├── __init__.py
    │   └── ollama_client.py
    ├── project1_chat/
    │   ├── __init__.py
    │   └── chat.py
    └── project2_prompts/          # Next project
```

The tree shows the intended organization. Create the directories and files as each project is added; future project folders do not need to exist yet.

## Prerequisites

- Python 3 installed and available in your terminal.
- Ollama installed and running on your machine.
- At least one compatible Ollama chat model downloaded locally.
- PowerShell and VS Code are convenient on Windows, but not required.

Check your installation in PowerShell:

```powershell
python --version
ollama --version
ollama list
```

If your preferred model isn't listed, download it using its exact Ollama model tag:

```powershell
ollama pull qwen2.5-coder:7b
```

Feel free to use another *installed* model, including a smaller model if your computer struggles with larger ones.

## Getting Started (Windows PowerShell)

### 1. Clone the repository

```powershell
git clone https://github.com/YOUR_USERNAME/ollama-rag-learning.git
cd ollama-rag-learning
```

Replace `YOUR_USERNAME` with the actual GitHub account name once the repository has been published. If you're working in an existing local folder, skip cloning.

### 2. Create and activate a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use a Command Prompt terminal with `venv\Scripts\activate.bat` instead.

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

Minimal `requirements.txt`:

```text
langchain-ollama
python-dotenv
```

### 4. Configure the model

Copy the provided environment template:

```powershell
Copy-Item .env.example .env
```

Example `.env.example`:

```dotenv
OLLAMA_MODEL=qwen2.5-coder:7b
```

Edit `.env` so that `OLLAMA_MODEL` exactly matches a model shown by `ollama list`.

### 5. Start Ollama

Start the Ollama desktop application if needed. If you run Ollama manually, start its server in a separate terminal:

```powershell
ollama serve
```

If Ollama is already running, you don't need another server instance.

### 6. Launch Project 1

Run this command **from the repository root** (the directory containing `src/`):

```powershell
python -m src.project1_chat.chat
```

## Example Session

```text
You: My name is John Doe.
AI: Nice to meet you, John Doe!

You: What is my name?
AI: Your name is John Doe.

You: Explain PostgreSQL LEFT JOIN simply.
AI: A LEFT JOIN returns every row from the left table...
```

Responses vary by model. They stream progressively instead of appearing only after generation finishes.

### Chat Commands

| Input | Action |
| --- | --- |
| `history` | Show chat messages stored in memory |
| `clear` | Clear chat history |
| `exit` | Leave the application |

You can also stop with **Ctrl+C**.

## How Project 1 Works

1. `settings.py` loads the chosen model name from `.env`.
2. `chat.py` creates an `OllamaClient` and starts an interactive terminal loop.
3. `OllamaClient` connects to the locally running Ollama service.
4. Each new question is sent with a bounded set of previous user/assistant turns.
5. Generated text is streamed to the terminal.
6. After a successful response, the completed user/assistant exchange is kept in memory.

### Chat History Limit

The intended default is **5 completed turns**, where one turn means one user message and one assistant response. The current question is added separately, so the model sees up to **11 chat messages** (10 history messages plus the new question).

This is a message-count limit, **not a strict token or RAM limit**. Very long messages may still require additional truncation or token budgeting in a later project.

For reliability, a partially streamed or failed response should not be saved as though it were a complete exchange.

## Troubleshooting

**Ollama connection refused**

- Verify that Ollama is running.
- Check whether the local Ollama server can be reached.
- Start Ollama if it is not already running.

**Model not found**

```powershell
ollama list
```

Check that `OLLAMA_MODEL` matches the installed model tag exactly. Download the model if necessary.

**Slow answers on a 16 GB RAM computer**

Try a smaller model, close memory-intensive applications, and keep conversation history short.

**Download connection error**

An interrupted model download is different from an error in the Python chat application. Retry `ollama pull` after diagnosing connectivity; avoid deleting completed model layers unnecessarily.

**Import error: `No module named src`**

Run `python -m src.project1_chat.chat` from the repository root, not from inside `src/project1_chat`.

## Roadmap

- [x] **Project 1:** Local Ollama chat, streaming, and in-memory history (implementation drafted; verify locally before release)
- [ ] **Project 2:** Prompt templates, system instructions, and a mini SQL tutor
- [ ] **Project 3:** Extract chat memory into a dedicated manager
- [ ] **Project 4:** Load documents and split text into chunks
- [ ] **Project 5:** Generate embeddings and experiment with similarity
- [ ] **Project 6:** Store vectors and retrieve relevant notes using MongoDB
- [ ] **Project 7:** Build a PostgreSQL-notes RAG assistant
- [ ] **Project 8:** Add a Streamlit interface
- [ ] **Project 9:** Explore single-agent workflows with LangGraph

## Before Your First GitHub Push

- [ ] Verify that the chat runs with an installed model.
- [ ] Test `history`, `clear`, `exit`, and Ctrl+C.
- [ ] Stop Ollama temporarily and confirm the connection error is understandable.
- [ ] Ensure `.env` and virtual environment files are ignored by Git.
- [ ] Check `git status` for credentials or unintended large files.

Suggested `.gitignore` entries:

```gitignore
.env
venv/
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
.vscode/
.idea/
*.log
```

## Privacy and Costs

The chat model runs through local Ollama. **No Anthropic or OpenAI API credits are needed for Project 1.** Future MongoDB Atlas hosting or other services may have separate costs. Do not commit secrets or personal documents to the repository.

## Project Status

**Learning project, under active development.** The immediate next milestone is Project 2: reusable prompts and a small PostgreSQL tutor.
