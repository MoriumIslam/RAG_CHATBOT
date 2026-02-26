# 📚 Complete File Structure & Reference Guide

## 📁 Directory Hierarchy

```
c:\Users\USER\Desktop\Assesment\mysoft-heaven-rag-chatbot/
│
├── 📄 README.md
│   └─ Project overview, features, architecture
│   └─ Start here for general understanding
│
├── 📄 QUICKSTART.md
│   └─ 5-minute setup and running guide
│   └─ Installation, running, API endpoints
│
├── 📄 ARCHITECTURE.md
│   └─ System design and deployment options
│   └─ Technical deep dive, integration examples
│
├── 📄 DEMO.md
│   └─ Testing guide and demo queries
│   └─ Example questions and expected responses
│
├── 📄 SUBMISSION.md
│   └─ Project completion summary
│   └─ Status, features, metrics
│
├── 📄 FILES.md
│   └─ This file - Complete reference
│
├── requirements.txt
│   └─ All Python dependencies
│   └─ pip install -r requirements.txt
│
├── setup.py
│   └─ Automatic setup and initialization
│   └─ python setup.py
│
├── test_cli.py
│   └─ Interactive CLI testing tool
│   └─ python test_cli.py [test|demo]
│
├── .env.example
│   └─ Environment variable template
│   └─ Copy to .env to customize
│
├── 📁 data/ (Company Knowledge Base)
│   │
│   ├── company_profile.json
│   │   └─ 15 years, mission, vision, team, certifications, awards
│   │   └─ Size: ~2 KB
│   │
│   ├── services.json
│   │   └─ All 15+ services organized by category
│   │   └─ Software/digital, data/IT, 4IR technologies
│   │   └─ Size: ~1.5 KB
│   │
│   ├── products.json
│   │   └─ Financial systems (CMS, LMS, RMS, FA, Real-time monitoring)
│   │   └─ Enterprise systems (DMS, AMS, LRMS, CCMS, EMS)
│   │   └─ Revenue collection statistics
│   │   └─ Size: ~2 KB
│   │
│   ├── major_projects.json
│   │   └─ 9 national projects: Land Tax, Case Management, UBID, etc.
│   │   └─ Document digitization (100M+ records)
│   │   └─ Size: ~3 KB
│   │
│   ├── client_reach.json
│   │   └─ 100+ government, 300+ private, 500+ offshore clients
│   │   └─ 80,000+ offices served, 400,000+ users
│   │   └─ 500+ digital services, 1,100M+ citizens served
│   │   └─ Size: ~1 KB
│   │
│   ├── integrations.json
│   │   └─ 100+ 3rd-party system integrations
│   │   └─ NID, Passport, BRN, BTRC, BTCL, Banking, MFS, etc.
│   │   └─ Size: ~1 KB
│   │
│   └── partners.json
│       └─ International development partners
│       └─ World Bank, UNDP, JICA, etc.
│       └─ Size: ~0.5 KB
│
│   📊 Total data size: ~12 KB → 100+ document chunks
│
├── 📁 src/
│   │
│   ├── 📁 backend/
│   │   │
│   │   ├── main.py (450+ lines)
│   │   │   └─ FastAPI application
│   │   │   └─ Endpoints:
│   │   │      • GET / (health check)
│   │   │      • GET /api/company-info
│   │   │      • POST /api/chat (main endpoint)
│   │   │      • GET /api/stats
│   │   │      • GET /api/suggestions
│   │   │      • GET /docs (Swagger UI)
│   │   │   └─ Startup initialization
│   │   │   └─ CORS middleware
│   │   │
│   │   └── __init__.py (empty)
│   │
│   ├── 📁 frontend/
│   │   │
│   │   ├── index.html (400+ lines)
│   │   │   └─ Responsive web UI
│   │   │   └─ Features:
│   │   │      • Beautiful gradient design
│   │   │      • Real-time chat messaging
│   │   │      • Suggestion pills
│   │   │      • Mobile responsive
│   │   │      • Source attribution
│   │   │   └─ Client-side JavaScript
│   │   │   └─ Connects to backend API
│   │   │
│   │   └── __init__.py (empty)
│   │
│   ├── 📁 rag/
│   │   │
│   │   ├── rag_pipeline.py (250+ lines)
│   │   │   └─ RAG Pipeline Implementation
│   │   │   └─ Classes:
│   │   │      • RAGPipeline - main class
│   │   │   └─ Methods:
│   │   │      • load_company_data() - loads JSON
│   │   │      • create_vector_index() - FAISS indexing
│   │   │      • retrieve_relevant_docs() - search
│   │   │      • save_index() - persistence
│   │   │      • load_index() - recovery
│   │   │      • _flatten_json() - preprocessing
│   │   │   └─ Dependencies: faiss, sentence_transformers
│   │   │
│   │   ├── safety_filter.py (200+ lines)
│   │   │   └─ Safety Mechanisms
│   │   │   └─ Classes:
│   │   │      • SafetyFilter - validation & filtering
│   │   │   └─ Methods:
│   │   │      • is_out_of_scope() - detect off-topic
│   │   │      • validate_response_relevance() - check quality
│   │   │      • get_out_of_scope_response() - friendly reply
│   │   │      • get_low_relevance_response() - fallback
│   │   │   └─ Out-of-scope patterns:
│   │   │      • Personal info requests
│   │   │      • General knowledge questions
│   │   │      • Harmful/illegal content
│   │   │      • Competitor information
│   │   │
│   │   └── __init__.py (empty)
│   │
│   ├── utils.py (50+ lines)
│   │   └─ Utility Functions
│   │   └─ Functions:
│   │      • create_conversation_log() - save history
│   │      • load_json_data() - read JSON
│   │      • save_json_data() - write JSON
│   │      • format_response() - markdown formatting
│   │
│   └── __init__.py (empty)
│
├── 📁 config/
│   │
│   ├── settings.py (60+ lines)
│   │   └─ Configuration Management
│   │   └─ Class: Config
│   │   └─ Settings:
│   │      • API_HOST, API_PORT
│   │      • DATA_DIR, MODELS_DIR
│   │      • EMBEDDING_MODEL
│   │      • LLM_PROVIDER, OPENAI_API_KEY
│   │      • MIN_RELEVANCE_SCORE, OUT_OF_SCOPE_THRESHOLD
│   │      • TOP_K_RETRIEVAL
│   │      • CORS_ORIGINS
│   │      • LOG_LEVEL
│   │   └─ Uses environment variables (.env)
│   │   └─ Fallback to defaults if not set
│   │
│   └── __init__.py (empty)
│
├── 📁 models/
│   │   Generated on first run (setup.py)
│   │   ~200 MB total
│   │
│   ├── faiss_index.bin
│   │   └─ FAISS vector database dump
│   │   └─ 384-dimensional vectors
│   │   └─ 100+ document chunks
│   │
│   └── documents.json
│       └─ Array of original documents
│       └─ Parallel to FAISS index
│
└── .env.example
    └─ Template for environment configuration
    └─ Copy to .env to configure
    └─ Never commit .env to version control
```

---

## 📊 File Statistics

| Category | Files | Lines | Size |
|----------|-------|-------|------|
| Configuration | 1 | 60 | ~2 KB |
| Backend API | 1 | 450 | ~15 KB |
| RAG Pipeline | 2 | 450 | ~15 KB |
| Frontend | 1 | 400 | ~18 KB |
| Data | 7 | - | ~12 KB |
| Documentation | 5 | 1000+ | ~80 KB |
| Setup/Tools | 3 | 200+ | ~8 KB |
| **Total** | **21** | **2700+** | **~150 KB** |

---

## 🚀 File Dependencies

```
index.html (Frontend)
    ↓
    └─→ Calls http://localhost:8000/api/*
        
main.py (Backend API)
    ↓
    ├─→ imports config.settings (Configuration)
    ├─→ imports src.rag.rag_pipeline (RAG)
    └─→ imports src.rag.safety_filter (Safety)

rag_pipeline.py (RAG Pipeline)
    ↓
    ├─→ loads data/*.json (Company Data)
    ├─→ uses sentence_transformers (Embeddings)
    └─→ uses faiss (Vector Database)

safety_filter.py (Safety)
    ↓
    └─→ uses re (Pattern Matching)

setup.py (Initialization)
    ↓
    ├─→ imports config.settings
    └─→ imports src.rag.rag_pipeline

test_cli.py (Testing)
    ↓
    ├─→ imports src.rag.rag_pipeline
    └─→ imports src.rag.safety_filter
```

---

## 🔄 File Generation Flow

```
SETUP PHASE (python setup.py)
│
├─→ Load config/settings.py
├─→ Create directories (data/, models/)
├─→ Load data/*.json files
├─→ Initialize sentence_transformers model
├─→ Generate embeddings for all documents
├─→ Create FAISS index
├─→ Save models/faiss_index.bin
├─→ Save models/documents.json
└─→ ✅ Ready to run!

RUNTIME PHASE (python -m uvicorn ...)
│
├─→ Load config/settings.py
├─→ Initialize FastAPI app
├─→ On startup:
│   ├─→ Load models/faiss_index.bin
│   ├─→ Load models/documents.json
│   └─→ Ready to handle requests
├─→ Per request:
│   ├─→ src/frontend/index.html sends query
│   ├─→ src/backend/main.py receives request
│   ├─→ src/rag/rag_pipeline.py searches
│   ├─→ src/rag/safety_filter.py validates
│   ├─→ src/backend/main.py returns response
│   └─→ index.html displays result
```

---

## 📝 Configuration Files

### .env (Template: .env.example)
```
API_HOST=0.0.0.0
API_PORT=8000
DATA_DIR=data
MODELS_DIR=models
EMBEDDING_MODEL=all-MiniLM-L6-v2
LLM_PROVIDER=openai
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-3.5-turbo
ENABLE_SAFETY_FILTER=true
MIN_RELEVANCE_SCORE=0.2
TOP_K_RETRIEVAL=5
CORS_ORIGINS=*
LOG_LEVEL=INFO
```

### requirements.txt
```
python-dotenv==1.0.0
pydantic==2.0.0
openai==1.0.0
langchain==0.1.0
faiss-cpu==1.7.4
fastapi==0.104.0
uvicorn==0.24.0
pandas==2.0.0
numpy==1.24.0
requests==2.31.0
sentence-transformers>=2.2.0
```

---

## 🔍 Code Entry Points

### Starting the Application
```
setup.py                 ← Run once to initialize
test_cli.py             ← Run for testing
src/backend/main.py     ← Run for API server
src/frontend/index.html ← Open in browser
```

### Key Classes & Functions
```
src/rag/rag_pipeline.py
  ├─ class RAGPipeline
  │   ├─ __init__(data_dir, model_name)
  │   ├─ load_company_data()
  │   ├─ create_vector_index()
  │   ├─ retrieve_relevant_docs(query, top_k)
  │   └─ save_index() / load_index()
  │
src/rag/safety_filter.py
  ├─ class SafetyFilter
  │   ├─ __init__(relevance_threshold)
  │   ├─ is_out_of_scope(query)
  │   ├─ validate_response_relevance(query, docs)
  │   └─ get_out_of_scope_response()
  │
config/settings.py
  ├─ class Config
  │   ├─ API_HOST, API_PORT
  │   ├─ DATA_DIR, MODELS_DIR
  │   └─ ... (50+ configuration properties)
  │
src/backend/main.py
  ├─ app (FastAPI instance)
  ├─ @app.on_event("startup")
  ├─ @app.get("/")
  ├─ @app.post("/api/chat")
  ├─ @app.get("/docs")
  └─ ... (6+ endpoints)
```

---

## 📚 Documentation Map

| File | Purpose | Read Time |
|------|---------|-----------|
| README.md | Overview & features | 5 min |
| QUICKSTART.md | Installation & running | 5 min |
| ARCHITECTURE.md | Technical details | 15 min |
| DEMO.md | Testing & examples | 10 min |
| SUBMISSION.md | Project status | 5 min |
| FILES.md | This file | 10 min |
| /src/**/*.py | Source code | 60 min |

---

## 🎯 How to Use Each File

### For Getting Started
1. Read README.md (overview)
2. Follow QUICKSTART.md (setup)
3. Run setup.py
4. Open index.html in browser

### For Testing
1. Run test_cli.py
2. Try demo queries
3. Read DEMO.md for more examples

### For Development
1. Read ARCHITECTURE.md
2. Study src/rag/rag_pipeline.py
3. Modify config/settings.py
4. Extend src/backend/main.py

### For Deployment
1. Review ARCHITECTURE.md deployment section
2. Use Dockerfile (if Docker is your choice)
3. Configure .env for production
4. Run setup.py then start backend

---

## 💾 Data Files Details

### company_profile.json
```json
{
  "company_name": "Mysoft Heaven (BD) Ltd.",
  "years_experience": "15+",
  "mission": "...",
  "vision": "...",
  "headquarters": {...},
  "team": {...},
  "certifications": [...]
}
```

### services.json
```json
{
  "software_digital_solutions": {...},
  "data_it_services": {...},
  "4ir_advanced_technologies": {...},
  "end_to_end_delivery": {...}
}
```

### Similar structure for:
- products.json
- major_projects.json
- client_reach.json
- integrations.json
- partners.json

---

## 🔌 API Endpoints

### Health & Info
- GET / → HealthResponse
- GET /api/company-info → CompanyInfo
- GET /api/stats → System statistics
- GET /api/suggestions → Suggested questions
- GET /docs → Swagger documentation

### Main Endpoints
- POST /api/chat → ChatResponse
  - Request: ChatMessage
  - Response: ChatResponse with answer + sources

---

## 📦 External Dependencies

### Python Packages (18 total)
- **ML Stack:** faiss-cpu, sentence-transformers, numpy
- **API:** fastapi, uvicorn, pydantic
- **Data:** pandas, requests
- **Config:** python-dotenv
- **LLM:** openai, langchain (optional)

---

## ✅ Verification Checklist

- [ ] All 21 files exist
- [ ] requirements.txt installed
- [ ] setup.py runs successfully
- [ ] models/ directory created with faiss_index.bin
- [ ] Backend starts on port 8000
- [ ] Web interface loads in browser
- [ ] Test queries work
- [ ] Documentation is readable

---

## 📞 File Locations & Quick Links

**Main Documentation:**
- README.md - Start here!
- QUICKSTART.md - 5-minute setup

**Technical Details:**
- ARCHITECTURE.md - System design
- DEMO.md - Testing guide
- FILES.md - This reference

**Source Code:**
- src/backend/main.py - API server
- src/rag/rag_pipeline.py - Search engine
- src/rag/safety_filter.py - Safety system
- src/frontend/index.html - Web UI

**Data & Config:**
- data/*.json - Company information
- config/settings.py - Configuration
- .env.example - Environment template

**Tools:**
- setup.py - Initialization
- test_cli.py - CLI testing
- requirements.txt - Dependencies

---

**Last Updated:** February 25, 2026

**Total Project Size:** ~150 KB (grows to ~200+ MB with FAISS index)

**Ready for deployment! 🚀**