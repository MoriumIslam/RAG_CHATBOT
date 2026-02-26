import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Application Configuration"""
    
    # API Configuration
    API_HOST = os.getenv("API_HOST", "0.0.0.0")
    API_PORT = int(os.getenv("API_PORT", "8000"))
    API_TITLE = "Mysoft Heaven (BD) Ltd. - AI Chatbot API"
    API_VERSION = "1.0.0"
    
    # RAG Configuration
    DATA_DIR = os.getenv("DATA_DIR", "data")
    MODELS_DIR = os.getenv("MODELS_DIR", "models")
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
    
    # LLM Configuration
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "openai")  # openai, huggingface
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
    HUGGINGFACE_MODEL = os.getenv("HUGGINGFACE_MODEL", "mistral-7b")
    
    # Safety Configuration
    ENABLE_SAFETY_FILTER = os.getenv("ENABLE_SAFETY_FILTER", "true").lower() == "true"
    OUT_OF_SCOPE_THRESHOLD = float(os.getenv("OUT_OF_SCOPE_THRESHOLD", "0.3"))
    MIN_RELEVANCE_SCORE = float(os.getenv("MIN_RELEVANCE_SCORE", "0.2"))
    
    # RAG Configuration
    TOP_K_RETRIEVAL = int(os.getenv("TOP_K_RETRIEVAL", "5"))
    
    # Frontend Configuration
    FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:3000")
    
    # CORS Configuration
    CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*").split(",")
    
    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
