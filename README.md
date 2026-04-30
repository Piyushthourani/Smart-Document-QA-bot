# 📄 Smart Document QA Bot

An intelligent document question-answering system built with **Streamlit**, **LangChain**, and **Google Gemini AI**. Upload a PDF and ask questions about its content. The bot retrieves relevant sections and generates accurate answers using RAG (Retrieval-Augmented Generation) technology.

## ✨ Features

- 📤 **Upload PDFs** - Simple drag-and-drop interface
- 🔍 **Semantic Search** - Finds relevant content using embeddings
- 🤖 **AI-Powered Answers** - Uses Google Gemini for intelligent responses
- 📚 **Source Attribution** - Shows which document sections were used
- ⚡ **Fast Processing** - FAISS vector database for instant retrieval
- 🎯 **Context-Aware** - Only answers based on document content

---

## 🏗️ How It Works

This project uses a **RAG (Retrieval-Augmented Generation)** pipeline:

### Architecture Flow

```
PDF Upload
    ↓
1. Load & Extract Text (PyPDFLoader)
    ↓
2. Split into Chunks (RecursiveCharacterTextSplitter)
    ↓
3. Generate Embeddings (all-MiniLM-L6-v2)
    ↓
4. Store in Vector Database (FAISS)
    ↓
User Question
    ↓
5. Semantic Search → Find Top 3 Relevant Chunks
    ↓
6. Format Context
    ↓
7. Send to Gemini AI + Context + Question
    ↓
8. Generate Answer from Context
    ↓
Display Answer + Sources
```

### Key Components

| Component | Purpose |
|-----------|---------|
| **PyPDFLoader** | Extracts text from PDF files |
| **RecursiveCharacterTextSplitter** | Splits documents into manageable chunks (600 chars, 150 overlap) |
| **HuggingFaceEmbeddings** | Converts text to 384-dimensional vectors (all-MiniLM-L6-v2) |
| **FAISS** | Fast similarity search to find relevant chunks |
| **ChatGoogleGenerativeAI** | Google Gemini LLM for answer generation |
| **Streamlit** | Web UI for easy interaction |

### Why This Approach?

✅ **Accurate** - Answers from your document, not hallucinations  
✅ **Fast** - FAISS finds relevant sections in milliseconds  
✅ **Efficient** - Only sends relevant text to LLM (saves API costs)  
✅ **Scalable** - Handles large documents (thousands of pages)  

---

## 📋 Requirements

- Python 3.8+
- Google Gemini API Key
- 2GB RAM (minimum)

---

## 🚀 Installation

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/Smart-Document-QA-bot.git
cd Smart-Document-QA-bot
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables
Create a `.env` file in the project root:
```bash
GOOGLE_API_KEY=your_google_gemini_api_key_here
```

**How to get Google Gemini API Key:**
1. Go to [Google AI Studio](https://aistudio.google.com)
2. Click "Get API Key"
3. Create a new API key
4. Copy and paste it in `.env`

### Step 5: Run the Application
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 📖 How to Use

1. **Upload a PDF**
   - Click the upload button
   - Select a PDF file (text-based PDFs only)
   - Wait for processing to complete

2. **Ask Questions**
   - Type your question in the search box
   - Press Enter or click submit
   - Read the answer and view sources

3. **View Sources**
   - Click "Sources" to expand
   - See which pages/sections were used
   - Check document metadata

### Example Questions
- "What is the main topic of this document?"
- "Summarize the key points"
- "How many pages are in this document?"
- "What does chapter 2 discuss?"

---

## ⚙️ Configuration

Edit `env.py` to customize behavior:

```python
CHUNK_SIZE = 600          # Size of text chunks (characters)
CHUNK_OVERLAP = 150       # Overlap between chunks
TOP_K = 3                 # Number of relevant chunks to retrieve
```

---

## 📁 Project Structure

```
Smart-Document-QA-bot/
├── app.py                 # Main Streamlit application
├── env.py                 # Configuration & environment variables
├── requirements.txt       # Python dependencies
├── README.md              # This file
└── rag/
    ├── __init__.py
    ├── components.py      # Core RAG functions
    └── pipeline.py        # Pipeline orchestration
```

### File Descriptions

- **app.py** - Streamlit UI, file upload handling, caching
- **rag/components.py** - PDF loading, embeddings, vector store, LLM setup
- **rag/pipeline.py** - Build pipeline, answer generation, context formatting
- **env.py** - Configuration constants and API keys

---

## 🔧 Troubleshooting

### Issue: "Missing GOOGLE_API_KEY"
**Solution:** Create `.env` file with your API key:
```
GOOGLE_API_KEY=your_key_here
```

### Issue: "No text found in the PDF"
**Solution:** The PDF must be text-based (not scanned images). Use OCR tools first for image-based PDFs.

### Issue: Slow processing on first run
**Solution:** Normal - downloading embedding model (~100MB) on first use. Subsequent runs are cached.

### Issue: "Accessing `__path__` from transformers" warnings
**Solution:** These are deprecation warnings (not errors). App works normally. They're suppressed in startup messages.

### Issue: Low answer quality
**Solution:**
- Adjust `CHUNK_SIZE` in `env.py` (larger = more context)
- Increase `TOP_K` to retrieve more chunks
- Try rephrasing your question more clearly

---

## 📦 Dependencies

| Package | Purpose |
|---------|---------|
| `streamlit` | Web framework for UI |
| `langchain` | LLM orchestration |
| `langchain-community` | Community integrations |
| `langchain-google-genai` | Google Gemini integration |
| `faiss-cpu` | Vector similarity search |
| `sentence-transformers` | Embedding generation |
| `pypdf` | PDF text extraction |
| `python-dotenv` | Environment variable loading |

---

## 🔐 Security Notes

- Never commit `.env` file with API keys to GitHub
- Add `.env` to `.gitignore`
- Keep API keys confidential
- Monitor API usage in Google Cloud Console

---

## 🎯 Use Cases

- 📚 Academic research paper analysis
- 📝 Contract review and summarization
- 📖 Book/manual Q&A
- 🏢 Company document search
- 📋 Report analysis
- 🎓 Student homework helper

---

## 🤝 Contributing

Feel free to fork, improve, and submit pull requests!

---

## 📄 License

This project is open source and available under the MIT License.

---

## 🆘 Support

For issues and questions:
1. Check [Troubleshooting](#-troubleshooting) section
2. Check [Google Gemini Docs](https://ai.google.dev/)
3. Check [LangChain Docs](https://python.langchain.com/)

---

## 📊 Performance Tips

- **Faster Processing:** Reduce `CHUNK_SIZE` (e.g., 400)
- **Better Accuracy:** Increase `CHUNK_SIZE` (e.g., 800)
- **More Results:** Increase `TOP_K` (e.g., 5)
- **Cost Savings:** Decrease `TOP_K` (e.g., 2)

---

