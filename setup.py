"""
Setup and initialization script for Mysoft Heaven Chatbot
"""

import os
import sys
import json
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from config.settings import Config
from src.rag.rag_pipeline import RAGPipeline

def setup():
    """Initialize the chatbot system"""
    
    print("\n" + "="*70)
    print("🚀 MYSOFT HEAVEN (BD) LTD. - AI CHATBOT SETUP")
    print("="*70)
    
    # Create necessary directories
    print("\n📁 Creating directories...")
    os.makedirs(Config.DATA_DIR, exist_ok=True)
    os.makedirs(Config.MODELS_DIR, exist_ok=True)
    print("✓ Directories created")
    
    # Initialize RAG pipeline
    print("\n🔄 Initializing RAG Pipeline...")
    rag = RAGPipeline(
        data_dir=Config.DATA_DIR,
        model_name=Config.EMBEDDING_MODEL
    )
    
    # Load company data
    print("\n📚 Loading company data...")
    rag.load_company_data()
    print(f"✓ Loaded {len(rag.documents)} document chunks")
    
    # Create vector index
    print("\n🔍 Creating vector index...")
    rag.create_vector_index()
    
    # Save index
    print("\n💾 Saving index...")
    rag.save_index(Config.MODELS_DIR)
    print("✓ Index saved")
    
    # Print statistics
    print("\n" + "="*70)
    print("📊 SYSTEM STATISTICS")
    print("="*70)
    print(f"Total documents indexed: {len(rag.documents)}")
    print(f"Embedding model: {Config.EMBEDDING_MODEL}")
    print(f"Vector database: FAISS")
    print(f"Data directory: {Config.DATA_DIR}")
    print(f"Models directory: {Config.MODELS_DIR}")
    
    # Test retrieval
    print("\n" + "="*70)
    print("🧪 TESTING RETRIEVAL")
    print("="*70)
    
    test_queries = [
        "What does Mysoft Heaven do?",
        "Tell me about your services"
    ]
    
    for query in test_queries:
        print(f"\n📝 Query: {query}")
        results = rag.retrieve_relevant_docs(query, top_k=2)
        for i, (doc, score) in enumerate(results, 1):
            print(f"   {i}. {doc[:70]}... (Score: {score:.3f})")
    
    # Final message
    print("\n" + "="*70)
    print("✅ SETUP COMPLETE!")
    print("="*70)
    print("\n🎯 Next steps:")
    print("   1. Start the backend: python -m uvicorn src.backend.main:app --reload")
    print("   2. Open frontend: Open src/frontend/index.html in your browser")
    print("   3. (Optional) Configure .env file for advanced settings")
    print("\n" + "="*70 + "\n")


if __name__ == "__main__":
    try:
        setup()
    except Exception as e:
        print(f"\n❌ Setup failed: {str(e)}")
        sys.exit(1)
