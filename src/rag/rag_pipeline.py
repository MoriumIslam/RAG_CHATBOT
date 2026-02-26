import os
import json
import numpy as np
from pathlib import Path
from typing import List, Tuple
import faiss
from sentence_transformers import SentenceTransformer

class RAGPipeline:
    """Retrieval-Augmented Generation Pipeline for Mysoft Heaven (BD) Ltd. Chatbot"""
    
    def __init__(self, data_dir: str = "data", model_name: str = "all-MiniLM-L6-v2"):
        """
        Initialize RAG Pipeline
        
        Args:
            data_dir: Directory containing company JSON files
            model_name: Sentence transformer model for embeddings
        """
        self.data_dir = Path(data_dir)
        self.model = SentenceTransformer(model_name)
        self.documents = []
        self.embeddings = None
        self.index = None
        self.company_knowledge_base = {}
        
    def load_company_data(self) -> None:
        """Load all company information from JSON files"""
        json_files = self.data_dir.glob("*.json")
        
        for json_file in json_files:
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    
                # Flatten JSON and create documents
                docs = self._flatten_json(data, json_file.stem)
                self.documents.extend(docs)
                
                # Store in knowledge base
                self.company_knowledge_base[json_file.stem] = data
                print(f"✓ Loaded {json_file.name} ({len(docs)} chunks)")
                
            except Exception as e:
                print(f"✗ Error loading {json_file.name}: {str(e)}")
    
    def _flatten_json(self, obj, prefix: str = "", chunks: List[str] = None) -> List[str]:
        """Convert nested JSON to text chunks for indexing"""
        if chunks is None:
            chunks = []
        
        if isinstance(obj, dict):
            for key, value in obj.items():
                new_key = f"{prefix}_{key}" if prefix else key
                if isinstance(value, (dict, list)):
                    self._flatten_json(value, new_key, chunks)
                else:
                    chunk = f"{new_key}: {str(value)}"
                    chunks.append(chunk)
        
        elif isinstance(obj, list):
            for i, item in enumerate(obj):
                new_key = f"{prefix}_{i}"
                if isinstance(item, (dict, list)):
                    self._flatten_json(item, new_key, chunks)
                else:
                    chunk = f"{prefix}: {str(item)}"
                    chunks.append(chunk)
        
        return chunks
    
    def create_vector_index(self) -> None:
        """Create FAISS vector index from documents"""
        if not self.documents:
            raise ValueError("No documents loaded. Call load_company_data() first.")
        
        print(f"\nCreating embeddings for {len(self.documents)} document chunks...")
        
        # Generate embeddings
        self.embeddings = self.model.encode(self.documents, convert_to_numpy=True)
        
        # Create FAISS index
        dimension = self.embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(self.embeddings)
        
        print(f"✓ Vector index created with {len(self.documents)} embeddings")
    
    def retrieve_relevant_docs(self, query: str, top_k: int = 5) -> List[Tuple[str, float]]:
        """
        Retrieve most relevant documents for a query
        
        Args:
            query: User query
            top_k: Number of top results to return
            
        Returns:
            List of (document, similarity_score) tuples
        """
        if self.index is None:
            raise ValueError("Vector index not created. Call create_vector_index() first.")
        
        # Encode query
        query_embedding = self.model.encode([query], convert_to_numpy=True)
        
        # Search
        distances, indices = self.index.search(query_embedding, top_k)
        
        # Return results
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx < len(self.documents):
                # Convert L2 distance to similarity score (0-1)
                similarity = 1 / (1 + distance)
                results.append((self.documents[idx], similarity))
        
        return results
    
    def save_index(self, save_dir: str = "models") -> None:
        """Save FAISS index and documents"""
        os.makedirs(save_dir, exist_ok=True)
        
        if self.index is None:
            raise ValueError("No index to save. Call create_vector_index() first.")
        
        # Save index
        faiss.write_index(self.index, os.path.join(save_dir, "faiss_index.bin"))
        
        # Save documents
        with open(os.path.join(save_dir, "documents.json"), 'w') as f:
            json.dump(self.documents, f)
        
        print(f"✓ Index saved to {save_dir}")
    
    def load_index(self, save_dir: str = "models") -> None:
        """Load FAISS index and documents"""
        index_path = os.path.join(save_dir, "faiss_index.bin")
        docs_path = os.path.join(save_dir, "documents.json")
        
        if not os.path.exists(index_path) or not os.path.exists(docs_path):
            raise ValueError(f"Index files not found in {save_dir}")
        
        self.index = faiss.read_index(index_path)
        with open(docs_path, 'r') as f:
            self.documents = json.load(f)
        
        print(f"✓ Index loaded from {save_dir}")


if __name__ == "__main__":
    # Example usage
    rag = RAGPipeline()
    rag.load_company_data()
    rag.create_vector_index()
    rag.save_index()
    
    # Test retrieval
    test_queries = [
        "What does Mysoft Heaven do?",
        "Tell me about your financial systems",
        "What major projects have you delivered?"
    ]
    
    print("\n" + "="*60)
    print("RAG PIPELINE TEST")
    print("="*60)
    
    for query in test_queries:
        print(f"\nQuery: {query}")
        results = rag.retrieve_relevant_docs(query, top_k=3)
        print("Results:")
        for doc, score in results:
            print(f"  - {doc[:80]}... (Relevance: {score:.2f})")
