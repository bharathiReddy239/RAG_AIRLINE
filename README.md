<<<<<<< Updated upstream
# AirPolicy — Airline Customer AI Agent

> A local Retrieval-Augmented Generation (RAG) chatbot that answers customer support queries strictly based on an airline policy PDF document.

## ✈️ Overview

**AirPolicy** is an AI-powered customer support assistant built with **Gradio**, **FAISS**, and **Ollama**. It extracts text from an airline policy PDF (`data/airline_policy_rag_practice.pdf`), converts text chunks into vector embeddings using `all-MiniLM-L6-v2`, and retrieves the most relevant policy sections to generate grounded responses via **Llama 3.2**.

### Key Features
* **PDF Document Ingestion:** Automatically extracts multi-page airline policy text using `pypdf`.
* **Semantic Search with FAISS:** Embeds policy chunks with `SentenceTransformer` (`all-MiniLM-L6-v2`) and indexes them for fast inner-product similarity search.
* **Local LLM Inference:** Connects to a local **Ollama** instance running `llama3.2` so policy data stays private and runs offline.
* **Grounded Guardrails:** Instructs the assistant to answer strictly from the retrieved policy context and decline out-of-scope questions.
* **Interactive Web UI:** Provides a ChatGPT-style conversational interface powered by **Gradio**.

---

## 🛠️ Tech Stack

* **Frontend UI:** Gradio (`gr.ChatInterface`)
* **PDF Parsing:** `pypdf`
* **Embeddings:** `sentence-transformers` (`all-MiniLM-L6-v2`)
* **Vector Store:** FAISS (`faiss-cpu` / `IndexFlatIP`)
* **LLM Runtime:** Ollama (`llama3.2`)

---

## 🚀 Getting Started

### 1. Prerequisites
* **Python 3.9+**
* **[Ollama](https://ollama.com)** installed and running locally

Pull the required Llama model before running the app:
```bash
ollama pull llama3.2
=======
# AirPolicy — Airline Customer AI Agent

> A local Retrieval-Augmented Generation (RAG) chatbot that answers customer support queries strictly based on an airline policy PDF document.

## ✈️ Overview

**AirPolicy** is an AI-powered customer support assistant built with **Gradio**, **FAISS**, and **Ollama**. It extracts text from an airline policy PDF (`data/airline_policy_rag_practice.pdf`), converts text chunks into vector embeddings using `all-MiniLM-L6-v2`, and retrieves the most relevant policy sections to generate grounded responses via **Llama 3.2**.

### Key Features
* **PDF Document Ingestion:** Automatically extracts multi-page airline policy text using `pypdf`.
* **Semantic Search with FAISS:** Embeds policy chunks with `SentenceTransformer` (`all-MiniLM-L6-v2`) and indexes them for fast inner-product similarity search.
* **Local LLM Inference:** Connects to a local **Ollama** instance running `llama3.2` so policy data stays private and runs offline.
* **Grounded Guardrails:** Instructs the assistant to answer strictly from the retrieved policy context and decline out-of-scope questions.
* **Interactive Web UI:** Provides a ChatGPT-style conversational interface powered by **Gradio**.

---

## 🛠️ Tech Stack

* **Frontend UI:** Gradio (`gr.ChatInterface`)
* **PDF Parsing:** `pypdf`
* **Embeddings:** `sentence-transformers` (`all-MiniLM-L6-v2`)
* **Vector Store:** FAISS (`faiss-cpu` / `IndexFlatIP`)
* **LLM Runtime:** Ollama (`llama3.2`)

---

## 🚀 Getting Started

### 1. Prerequisites
* **Python 3.9+**
* **[Ollama](https://ollama.com)** installed and running locally

Pull the required Llama model before running the app:
```bash
ollama pull llama3.2
>>>>>>> Stashed changes
