# 🤖 AI Customer Support Chatbot (RAG System)

A production-ready AI-powered customer support chatbot that answers questions from your documents using RAG (Retrieval-Augmented Generation) technology.

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![LangChain](https://img.shields.io/badge/LangChain-0.1.20-green.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-teal.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## 🎯 Features

- **📄 Document Processing**: Upload PDF or TXT files and get instant answers
- **🧠 RAG Technology**: Uses vector embeddings for accurate, context-aware responses
- **💬 Conversational Memory**: Maintains chat history for follow-up questions
- **📚 Source Citations**: Shows which parts of documents were used for answers
- **⚡ Fast Response**: Powered by Google Gemini 2.0 Flash
- **🎨 Modern UI**: Clean, responsive chat interface

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| **LLM** | Google Gemini 2.0 Flash |
| **Embeddings** | Google Gemini Embedding 001 |
| **Framework** | LangChain |
| **Vector DB** | ChromaDB |
| **Backend** | FastAPI + Uvicorn |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |

---

## 📸 Screenshots

### Chat Interface
![Chat Interface](demo/chat-interface.png)

### Document Upload
![Upload Feature](demo/upload-feature.png)

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- Google AI Studio API Key ([Get it free](https://aistudio.google.com/))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/ai-support-chatbot.git
   cd ai-support-chatbot
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Create .env file in backend folder
   echo "GOOGLE_API_KEY=your_api_key_here" > .env
   ```

5. **Run the backend server**
   ```bash
   python main.py
   ```

6. **Run the frontend** (new terminal)
   ```bash
   cd frontend
   python3 -m http.server 3000
   ```

7. **Open in browser**
   ```
   http://localhost:3000
   ```

---

## 📁 Project Structure

```
ai-support-chatbot/
├── backend/
│   ├── main.py              # FastAPI server & endpoints
│   ├── rag_engine.py        # RAG logic & LangChain setup
│   ├── requirements.txt     # Python dependencies
│   ├── .env                 # API keys (not in repo)
│   └── uploads/             # Uploaded documents
├── frontend/
│   └── index.html           # Chat UI
├── docs/
│   └── sample_faq.txt       # Sample document for testing
├── demo/
│   └── screenshots/         # Demo images
├── .gitignore
└── README.md
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check |
| `POST` | `/upload` | Upload document (PDF/TXT) |
| `POST` | `/chat` | Send question, get answer |
| `POST` | `/clear` | Clear conversation history |

### Example API Usage

```bash
# Upload document
curl -X POST -F "file=@document.pdf" http://localhost:8000/upload

# Ask question
curl -X POST -H "Content-Type: application/json" \
  -d '{"question": "What is your refund policy?"}' \
  http://localhost:8000/chat
```

---

## 🎮 How It Works

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Upload    │────▶│   Chunk &   │────▶│   Store in  │
│  Document   │     │   Embed     │     │  ChromaDB   │
└─────────────┘     └─────────────┘     └─────────────┘
                                              │
┌─────────────┐     ┌─────────────┐     ┌─────▼───────┐
│   Answer    │◀────│   Gemini    │◀────│  Retrieve   │
│  + Sources  │     │   LLM       │     │  Relevant   │
└─────────────┘     └─────────────┘     └─────────────┘
```

1. **Upload**: User uploads PDF/TXT document
2. **Chunk**: Document split into smaller chunks (1000 chars)
3. **Embed**: Each chunk converted to vector embedding
4. **Store**: Vectors stored in ChromaDB
5. **Query**: User question converted to embedding
6. **Retrieve**: Most relevant chunks found via similarity search
7. **Generate**: Gemini LLM generates answer using retrieved context

---

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GOOGLE_API_KEY` | Google AI Studio API key | Yes |

### Customization

Edit `rag_engine.py` to customize:

```python
# Change LLM model
self.llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",  # or "gemini-2.5-pro" for better quality
    temperature=0.3            # 0.0 = focused, 1.0 = creative
)

# Change chunk size
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,     # Larger = more context, slower
    chunk_overlap=200    # Overlap between chunks
)
```

---

## 📊 Performance

| Metric | Value |
|--------|-------|
| Document Processing | ~2-3 seconds per page |
| Query Response Time | ~1-2 seconds |
| Max Document Size | 50MB (PDF), 10MB (TXT) |
| Supported Languages | English (primary), Multi-lingual support |

---

## 🤝 Use Cases

- **Customer Support**: Automate FAQ responses
- **Documentation**: Query technical docs instantly
- **Legal**: Search through contracts and policies
- **Education**: Create study assistants from textbooks
- **HR**: Answer employee policy questions

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Your Name**

- GitHub: [@your_username](https://github.com/your_username)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/your_profile)
- Upwork: [Your Upwork Profile](https://upwork.com/freelancers/your_profile)

---

## ⭐ Show Your Support

If this project helped you, please give it a ⭐ on GitHub!

---

## 🔮 Future Improvements

- [ ] Add support for more file formats (DOCX, CSV)
- [ ] Implement streaming responses
- [ ] Add authentication system
- [ ] Deploy to cloud (AWS/GCP)
- [ ] Add analytics dashboard