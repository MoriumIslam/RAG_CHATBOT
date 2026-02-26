# System Architecture & Deployment Guide

## 🏗 System Architecture

### High-Level Overview
```
┌─────────────────────────────────────────────────────────────┐
│                   USER INTERACTION LAYER                     │
│                                                              │
│  ┌────────────────────────────────────────────────────────┐│
│  │  Web Browser (HTML/CSS/JavaScript)                     ││
│  │  - Real-time chat interface                            ││
│  │  - Responsive design (mobile/desktop)                  ││
│  │  - Suggestion pills for quick access                   ││
│  └────────────────────────────────────────────────────────┘│
└──────────────────────────┬──────────────────────────────────┘
                           │ REST API (JSON)
┌──────────────────────────▼──────────────────────────────────┐
│                    API LAYER (FastAPI)                       │
│                                                              │
│  ┌────────────────────────────────────────────────────────┐│
│  │ Endpoints:                                              ││
│  │ - POST /api/chat (Main query endpoint)                 ││
│  │ - GET /api/company-info (Company details)              ││
│  │ - GET /api/stats (System statistics)                   ││
│  │ - GET /api/suggestions (Question suggestions)           ││
│  │ - GET /docs (API documentation)                        ││
│  └────────────────────────────────────────────────────────┘│
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│               PROCESSING & BUSINESS LOGIC                    │
│                                                              │
│  ┌──────────────┐      ┌──────────────────┐               │
│  │ Safety Filter│      │ RAG Pipeline     │               │
│  │              │      │                  │               │
│  │- Out-of-scope│      │- Query encoding  │               │
│  │  detection   │      │- Document search │               │
│  │- Relevance   │      │- Result ranking  │               │
│  │  validation  │      │- Response gen    │               │
│  └──────────────┘      └──────────────────┘               │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│              DATA & KNOWLEDGE BASE LAYER                     │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐ │
│  │  Company Data (JSON Files)                           │ │
│  │  ├─ company_profile.json (Overview, certifications)  │ │
│  │  ├─ services.json (15+ services)                     │ │
│  │  ├─ products.json (10+ products/systems)             │ │
│  │  ├─ major_projects.json (9 national projects)        │ │
│  │  ├─ client_reach.json (Client statistics)            │ │
│  │  ├─ integrations.json (100+ 3rd-party systems)       │ │
│  │  └─ partners.json (International partners)           │ │
│  └──────────────────────────────────────────────────────┘ │
│                           │                                │
│                           ▼                                │
│  ┌──────────────────────────────────────────────────────┐ │
│  │  Vector Database (FAISS)                             │ │
│  │  ├─ 100+ document chunks                             │ │
│  │  ├─ 384-dimensional embeddings                       │ │
│  │  └─ L2 distance similarity search                    │ │
│  └──────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

### Data Flow Diagram
```
User Query
    ↓
[Input Validation]
    ↓
[Safety Filter] → OUT-OF-SCOPE? ─→ Safety Response
    ↓ NO
[Embedding Generation]
    ↓
[FAISS Search] → Retrieve Top-K Documents
    ↓
[Relevance Check] → LOW RELEVANCE? ─→ "Not found" Response
    ↓ PASS
[Response Generation]
    ↓
[Format Output with Sources]
    ↓
User Response
```

## 🚀 Deployment Options

### Option 1: Local Development
**Best for:** Testing, development, demos

**Setup:**
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Initialize system
python setup.py

# 3. Start backend
python -m uvicorn src.backend.main:app --reload

# 4. Open frontend
# In browser: file:///path/to/src/frontend/index.html
```

**Pros:** Simple, no external dependencies
**Cons:** Not suitable for production

---

### Option 2: Docker Containerization
**Best for:** Consistent environments, easy distribution

**Dockerfile:**
```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN python setup.py

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "src.backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Build & Run:**
```bash
docker build -t mysoft-chatbot .
docker run -p 8000:8000 mysoft-chatbot
```

---

### Option 3: Cloud Deployment (Azure)
**Best for:** Production, scalability

### Azure App Service
```
Frontend: Azure Static Web Apps (free tier available)
Backend: Azure App Service (Python runtime)
Database: Azure Storage (JSON blobs)
```

### Azure Container Instances
```
Container Image: Docker image
Expose: Port 8000
CPU: 1
Memory: 1 GB
```

---

## 📊 Performance Characteristics

### Speed
| Operation | Time |
|-----------|------|
| Query embedding | 10-20ms |
| FAISS search | 5-10ms |
| Safety filter | 1-5ms |
| Response generation | 10-20ms |
| **Total** | **~50-100ms** |

### Memory Usage
| Component | Size |
|-----------|------|
| FAISS index | ~50MB |
| Embedding model | ~100MB |
| Backend process | ~50MB |
| Total per instance | **~200MB** |

### Scalability
- **Stateless API:** Horizontal scaling unlimited
- **FAISS index:** Single-threaded, no contention
- **Concurrent users:** Theoretically unlimited
- **QPS:** ~100-200 queries/sec per instance

## 🔒 Security Considerations

### Data Protection
- ✓ All company data remains local
- ✓ No external API calls (unless configured)
- ✓ No personal information collection
- ✓ Conversation history not persisted

### API Security
```python
# Recommended: Add authentication
from fastapi.security import HTTPBearer

security = HTTPBearer()

@app.post("/api/chat")
async def chat(message: ChatMessage, credentials = Depends(security)):
    # Authentication check
    return response
```

### CORS Configuration
```
CORS_ORIGINS=https://yourdomain.com
# Restrict to specific domains in production
```

## 🔄 Integration Options

### Slack Integration
```python
from slack_bolt import App
app = App(token=token, signing_secret=signing_secret)

@app.message(".*")
def handle_message(message, say):
    response = query_chatbot(message["text"])
    say(response)
```

### WhatsApp Integration
```python
from twilio.rest import Client

client = Client(account_sid, auth_token)
```

### Telegram Bot
```python
import telebot

bot = telebot.TeleBot("TOKEN")

@bot.message_handler(func=lambda m: True)
def handle_message(message):
    response = query_chatbot(message.text)
    bot.send_message(message.chat.id, response)
```

## 📈 Monitoring & Analytics

### Health Check Endpoint
```
GET /
Response: {"status": "healthy", "rag_loaded": true}
```

### Metrics to Track
- Average response time
- Questions per day
- Out-of-scope questions %
- Average relevance score
- Error rate

## 🛠 Maintenance

### Regular Tasks
1. **Weekly:** Monitor API logs for errors
2. **Monthly:** Update company data if needed
3. **Quarterly:** Review performance metrics
4. **Annually:** Update dependencies

### Updating Company Data
```bash
# 1. Update JSON files in data/
# 2. Rebuild index
python setup.py
# 3. Restart backend
```

## ✅ Quality Assurance

### Test Cases
1. **Functional Tests**
   - Valid company-related questions
   - Out-of-scope question rejection
   - API error handling

2. **Performance Tests**
   - Response time < 200ms
   - Concurrent user handling
   - Memory stability

3. **Security Tests**
   - Input sanitization
   - CORS policy verification
   - API authentication

## 📞 Support & Troubleshooting

### Common Issues

**Issue 1: API won't start**
```bash
# Check Python version
python --version  # Should be 3.8+

# Check dependencies
pip install -r requirements.txt

# Run setup
python setup.py
```

**Issue 2: CORS errors**
```
# Update .env
CORS_ORIGINS=*  # Development only
# Production: CORS_ORIGINS=https://yourdomain.com
```

**Issue 3: Slow responses**
```
# Reduce retrieval
TOP_K_RETRIEVAL=3  # Instead of 5

# Or increase relevance threshold
MIN_RELEVANCE_SCORE=0.3  # Instead of 0.2
```

## 📚 References

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Sentence Transformers](https://www.sbert.net/)
- [FAISS Documentation](https://github.com/facebookresearch/faiss)
- [RAG Concepts](https://en.wikipedia.org/wiki/Retrieval-augmented_generation)

---

**Maintained by:** Development Team
**Last Updated:** February 2026