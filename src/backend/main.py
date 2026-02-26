"""
Mysoft Heaven (BD) Ltd. - AI Chatbot Backend API
FastAPI application for RAG-based chatbot
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sys
import os
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from config.settings import Config
from src.rag.rag_pipeline import RAGPipeline
from src.rag.safety_filter import SafetyFilter

# Initialize FastAPI app
app = FastAPI(
    title=Config.API_TITLE,
    version=Config.API_VERSION,
    description="AI Chatbot for Mysoft Heaven (BD) Ltd. using RAG"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=Config.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables for RAG pipeline
rag_pipeline = None
safety_filter = SafetyFilter(relevance_threshold=Config.MIN_RELEVANCE_SCORE)

# Pydantic models
class ChatMessage(BaseModel):
    message: str
    conversation_id: str = "default"

class ChatResponse(BaseModel):
    query: str
    response: str
    sources: list
    relevance_score: float
    is_out_of_scope: bool
    conversation_id: str

class HealthResponse(BaseModel):
    status: str
    rag_loaded: bool
    version: str

class CompanyInfo(BaseModel):
    name: str
    description: str
    website: str
    email: str
    phone: str


@app.on_event("startup")
async def startup_event():
    """Initialize RAG pipeline on startup"""
    global rag_pipeline
    print("🚀 Starting Mysoft Heaven (BD) Ltd. Chatbot Backend...")
    
    try:
        # Initialize RAG pipeline
        rag_pipeline = RAGPipeline(
            data_dir=Config.DATA_DIR,
            model_name=Config.EMBEDDING_MODEL
        )
        
        # Try to load existing index
        try:
            rag_pipeline.load_index(Config.MODELS_DIR)
            print("✓ Loaded existing FAISS index")
        except:
            # Create new index if doesn't exist
            print("Creating new FAISS index...")
            rag_pipeline.load_company_data()
            rag_pipeline.create_vector_index()
            rag_pipeline.save_index(Config.MODELS_DIR)
            print("✓ Created and saved new FAISS index")
        
        print("✅ Backend initialized successfully!")
        
    except Exception as e:
        print(f"❌ Failed to initialize backend: {str(e)}")
        raise


@app.get("/", response_model=HealthResponse)
async def health():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        rag_loaded=rag_pipeline is not None,
        version=Config.API_VERSION
    )


@app.get("/api/company-info", response_model=CompanyInfo)
async def get_company_info():
    """Get company contact information"""
    return CompanyInfo(
        name="Mysoft Heaven (BD) Ltd.",
        description="Leading software and digital transformation company in Bangladesh with 15+ years of experience",
        website="www.mysoftheaven.com",
        email="info@mysoftheaven.com",
        phone="0241001094"
    )


@app.post("/api/chat", response_model=ChatResponse)
async def chat(message: ChatMessage):
    """
    Chat endpoint for processing user queries
    
    Args:
        message: ChatMessage object containing user query
        
    Returns:
        ChatResponse with bot response and sources
    """
    if rag_pipeline is None:
        raise HTTPException(status_code=503, detail="RAG pipeline not initialized")
    
    query = message.message.strip()
    
    if not query:
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    
    if len(query) > 1000:
        raise HTTPException(status_code=400, detail="Message too long (max 1000 characters)")
    
    try:
        # Check if query is out-of-scope
        is_oos, oos_reason = safety_filter.is_out_of_scope(query)
        
        if is_oos and Config.ENABLE_SAFETY_FILTER:
            return ChatResponse(
                query=query,
                response=safety_filter.get_out_of_scope_response(oos_reason),
                sources=[],
                relevance_score=0.0,
                is_out_of_scope=True,
                conversation_id=message.conversation_id
            )
        
        # Retrieve relevant documents
        retrieved_docs = rag_pipeline.retrieve_relevant_docs(
            query,
            top_k=Config.TOP_K_RETRIEVAL
        )
        
        # Validate relevance
        is_relevant, relevance_reason = safety_filter.validate_response_relevance(query, retrieved_docs)
        
        if not is_relevant:
            return ChatResponse(
                query=query,
                response=safety_filter.get_low_relevance_response(),
                sources=[],
                relevance_score=0.0,
                is_out_of_scope=False,
                conversation_id=message.conversation_id
            )
        
        # Generate response based on retrieved documents
        response_text = generate_response(query, retrieved_docs)
        
        # Calculate average relevance score
        avg_relevance = sum(score for _, score in retrieved_docs) / len(retrieved_docs)
        
        # Extract source information
        sources = [
            {"text": doc[:100] + "...", "relevance": float(score)}
            for doc, score in retrieved_docs[:3]
        ]
        
        return ChatResponse(
            query=query,
            response=response_text,
            sources=sources,
            relevance_score=avg_relevance,
            is_out_of_scope=False,
            conversation_id=message.conversation_id
        )
        
    except Exception as e:
        print(f"Error processing query: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")


@app.get("/api/stats")
async def get_stats():
    """Get chatbot statistics"""
    if rag_pipeline is None:
        raise HTTPException(status_code=503, detail="RAG pipeline not initialized")
    
    return {
        "total_documents": len(rag_pipeline.documents),
        "embedding_model": Config.EMBEDDING_MODEL,
        "retrieval_top_k": Config.TOP_K_RETRIEVAL,
        "safety_filter_enabled": Config.ENABLE_SAFETY_FILTER,
        "relevance_threshold": Config.MIN_RELEVANCE_SCORE
    }


def generate_response(query: str, retrieved_docs: list) -> str:
    """
    Generate response based on retrieved documents
    
    Args:
        query: User query
        retrieved_docs: List of (document, relevance_score) tuples
        
    Returns:
        Generated response
    """
    if not retrieved_docs:
        return "I don't have enough information to answer this question."
    
    # Create response from top documents
    response = f"Based on Mysoft Heaven (BD) Ltd. information:\n\n"
    
    unique_docs = []
    seen = set()
    
    for doc, score in retrieved_docs:
        # Remove duplicates and short docs
        if doc not in seen and len(doc) > 10:
            seen.add(doc)
            unique_docs.append(f"• {doc}")
        
        if len(unique_docs) >= 3:
            break
    
    if unique_docs:
        response += "\n".join(unique_docs[:3])
    else:
        response += "Information about this topic is available in our company knowledge base. "
        response += "Please contact us for more details."
    
    response += "\n\n📧 For more information, contact: info@mysoftheaven.com"
    response += "\n🌐 Visit: www.mysoftheaven.com"
    
    return response


@app.get("/api/suggestions")
async def get_suggestions():
    """Get suggested questions for the chatbot"""
    suggestions = [
        "What is Mysoft Heaven (BD) Ltd.?",
        "What services do you offer?",
        "Tell me about your major projects",
        "What products and systems do you develop?",
        "Who are your clients?",
        "What certifications do you have?",
        "How can I contact Mysoft Heaven?",
        "Tell me about the Land Development Tax System",
        "What is the E-Court System?",
        "How many people does your team have?"
    ]
    return {"suggestions": suggestions}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=Config.API_HOST,
        port=Config.API_PORT,
        log_level=Config.LOG_LEVEL.lower()
    )
