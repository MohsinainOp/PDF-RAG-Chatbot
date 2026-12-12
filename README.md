# 📄 PDF RAG Chatbot

An AI-powered PDF Question Answering application built using **Python, LangChain, Google Gemini, and Streamlit**.

Upload your own PDF document and ask questions about its content. The application retrieves relevant information from the uploaded PDF and generates answers using Google's Gemini AI model.

## 🚀 Features

- 📁 Upload your own PDF documents.
- 📖 Extract text using PyPDFLoader.
- ✂️ Split documents into smaller chunks.
- 🧠 Generate embeddings using Google Gemini.
- 🗄️ Store embeddings in InMemoryVectorStore.
- 🔍 Retrieve relevant information using similarity search.
- 🤖 Generate AI answers using Google Gemini.
- 💬 Interactive chat interface using Streamlit.
- 🔐 Secure API key management using environment variables.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangChain | RAG framework |
| PyPDFLoader | PDF document loading |
| RecursiveCharacterTextSplitter | Text chunking |
| Google Gemini Embeddings | Embedding generation |
| InMemoryVectorStore | Vector storage |
| Gemini LLM | AI answer generation |
| Streamlit | Web application |
| Python-dotenv | Environment variable management |

## 🏗️ How It Works

```text
User Uploads PDF
       |
       v
   PyPDFLoader
       |
       v
 Text Extraction
       |
       v
 Text Chunking
       |
       v
 Google Embeddings
       |
       v
 InMemoryVectorStore
       |
       v
 User Asks Question
       |
       v
 Similarity Search
       |
       v
 Relevant Context
       |
       v
 Google Gemini
       |
       v
    AI Answer
```

## 📂 Project Structure

```text
PDF-RAG-Chatbot/
│
├── main.py
├── README.md
├── requirements.txt
├── .env
├── .gitignore
```

**Note:** The `.env` file is created locally and must never be uploaded to GitHub.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/PDF-RAG-Chatbot.git
```

### 2. Navigate to the Project

```bash
cd PDF-RAG-Chatbot
```

### 3. Create a Virtual Environment

```bash
python -m venv env
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
.\env\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Google Gemini API Key

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_google_api_key
```

Get your API key from:

https://aistudio.google.com/apikey

**Important:** Never share your API key or upload your `.env` file to GitHub.

### 7. Run the Application

```bash
streamlit run main.py
```

Open your browser:

```text
http://localhost:8501
```

## 💡 How to Use

1. Run the Streamlit application.
2. Upload your PDF document.
3. Wait for the PDF processing to complete.
4. Enter your question in the chat input.
5. Get an AI-generated answer based on your PDF content.

## 🧠 RAG Concepts Implemented

This project demonstrates the fundamental Retrieval-Augmented Generation workflow:

- Document Loading
- Text Splitting
- Embedding Generation
- Vector Storage
- Semantic Similarity Search
- Context-Based Prompting
- LLM Response Generation

## ⚠️ Current Limitations

- Uses an in-memory vector database, so vectors are not permanently stored.
- Documents need to be processed again after restarting the application.
- Answer quality depends on PDF text extraction and retrieved context.
- Currently designed for PDF-based question answering.

## 🔮 Future Improvements

- Multiple PDF uploads.
- Source page citations.
- Persistent vector storage using Qdrant or PostgreSQL with pgvector.
- Improved conversational memory.
- Advanced retrieval techniques.
- Better support for large PDF documents.

## 👨‍💻 Author

Built as a hands-on project to learn Python, LangChain, Retrieval-Augmented Generation (RAG), embeddings, vector databases, and AI application development.

---

⭐ If you find this project useful, consider giving it a star!

**Built with Python and AI.**
