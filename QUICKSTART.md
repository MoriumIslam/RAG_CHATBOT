# Mysoft Heaven (BD) Ltd. - AI Chatbot (RAG)
# Quick Start Guide

## Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

## Installation

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Setup System
```bash
python setup.py
```

This will:
- Create necessary directories
- Load company data
- Build vector index
- Test the system

## Running the Chatbot

### Option 1: Backend + Web UI

**Terminal 1 - Start Backend API:**
```bash
python -m uvicorn src.backend.main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Open Web Interface:**
- Open `src/frontend/index.html` in your web browser
- Or navigate to a local server hosting it

### Option 2: API Only
```bash
python -m uvicorn src.backend.main:app --reload
```

Then access:
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/

## API Endpoints

### Chat Endpoint
```
POST /api/chat
Content-Type: application/json

{
  "message": "What services do you offer?",
  "conversation_id": "optional-id"
}
```

**Response:**
```json
{
  "query": "What services do you offer?",
  "response": "Based on Mysoft Heaven (BD) Ltd. information...",
  "sources": [
    {
      "text": "...",
      "relevance": 0.85
    }
  ],
  "relevance_score": 0.82,
  "is_out_of_scope": false,
  "conversation_id": "optional-id"
}
```

### Other Endpoints
- `GET /` - Health check
- `GET /api/company-info` - Company information
- `GET /api/stats` - System statistics
- `GET /api/suggestions` - Suggested questions

## Features

✅ **RAG Pipeline**
- Retrieves company information using vector similarity
- FAISS vector database for fast similarity search
- Sentence Transformers for embeddings

✅ **Safety Filter**
- Detects out-of-scope questions
- Validates response relevance
- Prevents hallucinations

✅ **Web Interface**
- User-friendly chat UI
- Real-time messaging
- Source attribution
- Responsive design

✅ **Question Suggestions**
- Predefined questions to guide users
- Click to auto-fill input

## Configuration

Edit `.env` file to customize:
```
API_PORT=8000
EMBEDDING_MODEL=all-MiniLM-L6-v2
MIN_RELEVANCE_SCORE=0.2
TOP_K_RETRIEVAL=5
```

## Project Structure

```
mysoft-heaven-rag-chatbot/
├── data/                        # Company information (JSON)
│   ├── company_profile.json
│   ├── services.json
│   ├── products.json
│   ├── major_projects.json
│   ├── client_reach.json
│   ├── integrations.json
│   └── partners.json
├── src/
│   ├── backend/
│   │   └── main.py             # FastAPI backend
│   ├── frontend/
│   │   └── index.html          # Web UI
│   ├── rag/
│   │   ├── rag_pipeline.py     # RAG implementation
│   │   └── safety_filter.py    # Safety mechanisms
│   └── utils.py                 # Utility functions
├── config/
│   └── settings.py              # Configuration
├── models/                      # Saved FAISS index
├── setup.py                     # Setup script
├── requirements.txt             # Dependencies
└── README.md                    # This file
```

## Testing

### Test RAG Pipeline
```bash
python src/rag/rag_pipeline.py
```

### Test Safety Filter
```bash
python src/rag/safety_filter.py
```

### Test Backend
```bash
# In another terminal while backend is running
curl http://localhost:8000/
curl http://localhost:8000/api/stats
```

## Troubleshooting

### Issue: Module not found errors
**Solution:** Make sure you're running from project root and dependencies are installed
```bash
cd mysoft-heaven-rag-chatbot
pip install -r requirements.txt
```

### Issue: CORS errors on web interface
**Solution:** Update `.env` config:
```
CORS_ORIGINS=http://localhost:8000,http://localhost:3000
```

### Issue: Slow response time
**Solution:** Increase `TOP_K_RETRIEVAL` or reduce number of documents

## Advanced Usage

### Custom Embeddings Model
```python
# In .env
EMBEDDING_MODEL=sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
```

### Using Different Vector Database
Edit `src/rag/rag_pipeline.py` to use:
- Pinecone
- Weaviate
- Milvus
- Chroma

### Extending Company Data
Add new JSON files to `data/` directory and re-run:
```bash
python setup.py
```

## Performance Metrics

- **Retrieval Speed:** ~50-100ms per query
- **Embedding Model:** 384-dimensional vectors
- **Memory:** ~200MB (with FAISS index)
- **Support:** 100+ company documents

## Contact & Support

**Mysoft Heaven (BD) Ltd.**
- 📧 Email: info@mysoftheaven.com
- 🌐 Website: www.mysoftheaven.com
- 📞 Phone: 0241001094

## License
Internal Use Only

---
**Last Updated:** February 2026
