# 🤖 Thoughtful AI - Customer Support Agent

A smart customer support agent built with **Python**, **LangChain**, and **Gradio**. This agent uses a hybrid approach: prioritizing hardcoded Thoughtful AI knowledge via semantic search and falling back to a local LLM (**Ollama**) for general inquiries.

## 🚀 Features

- **Hardcoded QA Priority**: Uses FAISS vector store to match user questions against a predefined knowledge base about Thoughtful AI agents (EVA, CAM, PHIL).
- **Local LLM Fallback**: If no high-confidence match is found in the QA bank, the agent uses **Ollama (Llama 3)** to generate a helpful response.
- **Modern Chat UI**: A clean, premium Gradio interface with an enhanced, highly visible input box and conversation history.
- **Privacy First**: Runs entirely locally using Ollama—no OpenAI API key required.

---

## 🛠️ Tech Stack

- **Framework**: LangChain
- **LLM/Embeddings**: Ollama (Llama 3)
- **Vector Store**: FAISS
- **UI**: Gradio
- **Language**: Python 3.9+

---

## 📋 Prerequisites

Before running the application, ensure you have the following installed:

1.  **Python**: [Download Python](https://www.python.org/downloads/)
2.  **Ollama**: [Download Ollama](https://ollama.com)
    - After installing, pull the required model by running the following in your terminal:
      ```bash
      ollama pull llama3
      ```

---

## ⚙️ Installation & Setup

1.  **Clone the project** to your local machine.
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

---

## 🏃 How to Run

1.  **Start Ollama**: Make sure the Ollama application is running on your computer.
2.  **Launch the Agent**:
    ```bash
    python app.py
    ```
3.  **Access the UI**: The terminal will provide a local URL (usually `http://127.0.0.1:7860`). Open this in your browser to start chatting!

---

## 📁 Project Structure

- `app.py`: Main entry point containing the Gradio UI and styling.
- `agent.py`: Logic for retrieval, similarity thresholding, and LLM fallback.
- `qa_data.py`: The hardcoded Q&A dataset for Thoughtful AI.
- `requirements.txt`: List of necessary Python libraries.

---

## 💡 Example Questions

- *"What does EVA do?"* (Matches hardcoded data)
- *"Tell me about the benefits of Thoughtful AI."* (Matches hardcoded data)
- *"Who are you?"* (Falls back to Llama 3)
