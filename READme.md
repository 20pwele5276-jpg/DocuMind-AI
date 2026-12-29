# ✦ DocuMind AI

### Intelligent Multi-Document RAG Assistant

DocuMind AI is an AI-powered document assistant that allows users to upload multiple documents, ask questions, explore information, and receive context-aware answers grounded in their uploaded content.

Built using Retrieval-Augmented Generation (RAG), LangChain, Hugging Face embeddings, ChromaDB, and the Groq API.

## ✨ Features

- **Multi-Document Upload:** Upload PDF, DOCX, and TXT files.
- **Intelligent Question Answering:** Ask natural-language questions about uploaded documents.
- **Document Comparison:** Compare information across multiple documents.
- **Semantic Search:** Retrieve relevant content using vector embeddings.
- **Source References:** View document names and page references.
- **Interactive Chat:** Ask follow-up questions through a conversational interface.
- **Modern UI:** Clean and responsive Streamlit workspace.

## 🧠 How It Works

DocuMind AI follows a Retrieval-Augmented Generation architecture.

1. **Document Ingestion:** Extract text from uploaded documents.
2. **Text Chunking:** Divide extracted content into smaller overlapping chunks.
3. **Embedding Generation:** Convert text chunks into vector representations using BGE embeddings.
4. **Vector Storage:** Store embeddings in ChromaDB.
5. **Semantic Retrieval:** Retrieve relevant document chunks based on user questions.
6. **Answer Generation:** Use the Groq API to generate answers from retrieved context.
7. **Source Attribution:** Display document names and available page references.

## 🏗️ Architecture

```text
        User
         |
         v
   Streamlit Interface
         |
         v
   Document Upload
         |
         v
   Text Extraction
         |
         v
     Chunking
         |
         v
 Hugging Face Embeddings
         |
         v
      ChromaDB
         |
         v
   Semantic Retrieval
         |
         v
       Groq LLM
         |
         v
  Contextual Answer
         |
         v
   Source References
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | User interface |
| LangChain | RAG pipeline |
| Hugging Face | Text embeddings |
| BGE-small-en-v1.5 | Embedding model |
| ChromaDB | Vector database |
| Groq API | LLM inference |
| PyPDF | PDF extraction |
| python-docx | DOCX extraction |

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/20pwele5276-jpg/DocuMind-AI.git
cd DocuMind-AI
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the environment**

Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Configure your Groq API key**

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own API key.

**6. Run the application**

```bash
streamlit run app.py
```

The application will open in your browser.

## 📁 Project Structure

```text
DocuMind-AI/
│
├── app.py
├── document_processor.py
├── rag_pipeline.py
├── llm_handler.py
├── requirements.txt
│
├── data/
│   └── sample.txt
│
├── .streamlit/
│   └── config.toml
│
├── test_complete_rag.py
├── test_processor.py
├── test_rag.py
├── .gitignore
└── README.md
```

## 🔮 Future Improvements

- Improved retrieval and reranking.
- Conversation memory.
- Document-specific summarization.
- Advanced RAG evaluation.
- Improved source-level citations.
- Deployment for public access.

## Developer

Wajiha Gul

BS Artificial Intelligence Student


GitHub

⭐ If you find this project interesting, consider giving the repository a star.

DocuMind AI | Making Document Knowledge Accessible
