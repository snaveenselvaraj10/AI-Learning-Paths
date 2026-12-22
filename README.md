# AI Banking Support Assistant – Generative AI Capstone

## Project Overview

This project is part of the **AI-Learning-Paths** repository, which contains multiple hands-on projects focused on learning Generative AI concepts and technologies.

This capstone combines the knowledge gained from two existing hands-on projects:

- **Embeddings and Sentence Transformers** – Understanding text embeddings, vector representations and semantic similarity.
- **RAG with ChromaDB** – Understanding document retrieval, vector databases and LLM-based response generation.

The capstone integrates these concepts into an interactive AI-powered banking support assistant using **Sarvam AI, LangChain, ChromaDB and Streamlit**.

## Features

- Retrieval-Augmented Generation (RAG)
- Text embeddings using Sentence Transformers
- Semantic similarity search
- Persistent ChromaDB vector storage
- Sarvam AI integration
- LangChain PromptTemplate
- LangChain SimpleSequentialChain
- Conversation memory for follow-up questions
- Interactive Streamlit chatbot interface
- Command-line chatbot support
- Secure API key configuration using a `.env` file

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Sarvam AI | Large Language Model |
| LangChain | Prompt engineering and chain orchestration |
| Sentence Transformers | Text embedding generation |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Vector database and semantic search |
| Streamlit | Interactive user interface |
| python-dotenv | Environment variable management |

## Why Sarvam AI?

This project uses **Sarvam AI**, an Indian artificial intelligence company focused on developing AI models and infrastructure for India.

The application uses the `sarvam-105b-conversations` model through the official Sarvam Python SDK to generate context-aware banking responses.

Official resources:

- [Sarvam AI](https://www.sarvam.ai/)
- [Sarvam AI API Documentation](https://docs.sarvam.ai/api/token-factory/chat-completions)

## Project Structure

```text
AI-Learning-Paths/
│
├── .env
├── Embedding/
├── RAG_Embeddings_ChromaDB/
│
└── LangChain-Capstone-Level/
    ├── app.py
    ├── rag.py
    ├── cli.py
    ├── bank_support.txt
    ├── requirements.txt
    ├── README.md
    └── .gitignore
```

| File | Description |
|---|---|
| app.py | Streamlit chatbot interface |
| rag.py | Core RAG, embeddings, chains and memory implementation |
| cli.py | Command-line chatbot |
| bank_support.txt | Banking FAQ knowledge base |
| requirements.txt | Required Python dependencies |
| .env | Sarvam AI API key configuration |

## Application Workflow

```text
User Question
      ↓
Conversation Memory
      ↓
Standalone Query Generation
      ↓
Sentence Transformer Embeddings
      ↓
ChromaDB Semantic Search
      ↓
Retrieve Relevant Banking FAQs
      ↓
LangChain PromptTemplate
      ↓
SimpleSequentialChain
      ├── Answer Generation
      └── Answer Formatting
      ↓
Update Conversation Memory
      ↓
Display Response
```

## Installation and Setup

### 1. Prerequisites

- Python 3.11 or 3.12 recommended
- VS Code or Command Prompt
- Sarvam AI API key
- Internet connection

### 2. Create a Virtual Environment

Open a terminal inside the project directory.

```powershell
py -3.12 -m venv .venv
```

Activate the virtual environment in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Alternatively, in Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

If an existing compatible Python virtual environment is available, it can be reused.

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Sarvam AI API Key

Create a `.env` file in the parent repository directory.

```text
AI-Learning-Paths/.env
```

Add your Sarvam AI API key:

```env
SARVAM_API_KEY=your_api_key_here
```

The application automatically searches the parent directories for the `.env` file.

**Never commit the `.env` file or API keys to GitHub.**

## Running the Application

### Option 1: Streamlit UI

Run the following command from the application directory:

```bash
python -m streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

The first execution may take longer because the Sentence Transformer model needs to be downloaded and the ChromaDB vector index needs to be initialized.

### Option 2: Command-Line Interface

```bash
python cli.py
```

Enter banking-related questions directly in the terminal.

Type `reset` to clear conversation memory or `exit` to close the application.

## Example Questions

- How do I open a savings account?
- What is a fixed deposit?
- Can I withdraw it early?
- How do I block my lost debit card?
- What is EMI?
- Should I share my OTP with bank staff?

The assistant retrieves relevant information from the banking knowledge base and uses conversation memory to understand follow-up questions.

## Knowledge Base and Vector Storage

The application uses `bank_support.txt`, containing 50 fictional banking FAQs covering topics such as:

- Bank accounts
- Debit and credit cards
- Digital banking and UPI
- Loans and EMI
- Fixed deposits
- Banking security
- Customer support

Sentence Transformers converts the FAQ documents into numerical embeddings. These embeddings are stored in a persistent ChromaDB collection for semantic retrieval.

## Learning Outcomes

Through this capstone project, the following Generative AI concepts are explored:

- Document loading and chunking
- Text embeddings and vector representations
- Semantic similarity search
- Vector database integration
- Retrieval-Augmented Generation
- LLM API integration
- Prompt engineering
- Sequential chain orchestration
- Conversation memory management
- Building an interactive AI application using Streamlit

## Future Enhancements

- Multilingual banking support
- REST API integration using FastAPI
- ASP.NET Core integration
- Persistent conversation history
- Improved RAG evaluation
- Docker-based deployment

## Validation and Limitations

- Python source code syntax has been validated.
- Dependency compatibility and live Sarvam AI execution require local verification.
- LangChain SimpleSequentialChain and LLMChain are legacy APIs and may produce deprecation warnings. They are intentionally retained for learning and assessment purposes.
- The knowledge base contains fictional banking information.
- AI-generated responses may not always be accurate.

This project is intended for educational, hands-on learning and portfolio demonstration purposes. It is not an official banking application.

## References

- [Sarvam AI](https://www.sarvam.ai/)
- [LangChain](https://docs.langchain.com/)
- [ChromaDB](https://docs.trychroma.com/)
- [Sentence Transformers](https://www.sbert.net/)
- [Streamlit](https://streamlit.io/)
- [Hugging Face – all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
