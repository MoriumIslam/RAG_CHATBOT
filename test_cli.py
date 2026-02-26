#!/usr/bin/env python
"""
CLI Testing Tool for Mysoft Heaven Chatbot
Interactive command-line interface for testing the RAG system
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from src.rag.rag_pipeline import RAGPipeline
from src.rag.safety_filter import SafetyFilter
from config.settings import Config

class ChatbotTester:
    def __init__(self):
        self.rag = None
        self.safety_filter = SafetyFilter()
        self.initialize()
    
    def initialize(self):
        """Initialize RAG pipeline"""
        print("\n" + "="*70)
        print("🤖 MYSOFT HEAVEN CHATBOT - CLI TESTING TOOL")
        print("="*70)
        
        print("\n⏳ Loading RAG pipeline...")
        try:
            self.rag = RAGPipeline()
            self.rag.load_index(Config.MODELS_DIR)
            print("✓ RAG pipeline loaded successfully")
        except Exception as e:
            print(f"❌ Failed to load RAG pipeline: {e}")
            print("Run 'python setup.py' first")
            sys.exit(1)
    
    def process_query(self, query: str):
        """Process a user query"""
        print(f"\n{'─'*70}")
        print(f"Query: {query}")
        print('─'*70)
        
        # Check if out-of-scope
        is_oos, reason = self.safety_filter.is_out_of_scope(query)
        if is_oos:
            print(f"\n🔴 OUT-OF-SCOPE")
            print(f"Reason: {reason}")
            return
        
        # Retrieve documents
        print("\n🔍 Retrieving relevant documents...")
        results = self.rag.retrieve_relevant_docs(query, top_k=Config.TOP_K_RETRIEVAL)
        
        # Check relevance
        is_relevant, msg = self.safety_filter.validate_response_relevance(query, results)
        if not is_relevant:
            print(f"\n⚠️  LOW RELEVANCE")
            print(f"Message: {msg}")
            return
        
        # Display results
        print(f"\n✅ RELEVANT ({len(results)} sources found)\n")
        
        avg_score = sum(score for _, score in results) / len(results) if results else 0
        print(f"Average Relevance Score: {avg_score:.3f}\n")
        
        for i, (doc, score) in enumerate(results, 1):
            print(f"[{i}] Relevance: {score:.3f}")
            print(f"    {doc}")
            print()
    
    def run_interactive(self):
        """Run interactive mode"""
        print("\n" + "="*70)
        print("📝 INTERACTIVE MODE")
        print("="*70)
        print("\nType 'quit' to exit, 'help' for suggestions, 'demo' for demo queries")
        
        while True:
            try:
                query = input("\n📌 Enter query: ").strip()
                
                if not query:
                    continue
                
                if query.lower() == 'quit':
                    print("\n👋 Goodbye!")
                    break
                
                if query.lower() == 'help':
                    self.show_suggestions()
                    continue
                
                if query.lower() == 'demo':
                    self.run_demo()
                    continue
                
                self.process_query(query)
                
            except KeyboardInterrupt:
                print("\n\n👋 Interrupted!")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}")
    
    def run_demo(self):
        """Run demo queries"""
        demo_queries = [
            "What is Mysoft Heaven?",
            "What services do you offer?",
            "Tell me about the Land Development Tax System",
            "What certifications do you have?",
            "How many government clients do you have?",
        ]
        
        print("\n" + "="*70)
        print("🎬 DEMO MODE - Running 5 sample queries")
        print("="*70)
        
        for i, query in enumerate(demo_queries, 1):
            print(f"\n[Demo {i}/5]")
            self.process_query(query)
    
    def show_suggestions(self):
        """Show suggested questions"""
        suggestions = [
            "What is Mysoft Heaven?",
            "What services do you offer?",
            "Tell me about your major projects",
            "What products and systems do you develop?",
            "How many government clients do you have?",
            "What certifications do you have?",
            "Tell me about the Land Development Tax System",
            "What is the E-Court System?",
            "Who are your international partners?",
            "How can I contact Mysoft Heaven?",
        ]
        
        print("\n" + "="*70)
        print("💡 SUGGESTED QUESTIONS")
        print("="*70)
        
        for i, suggestion in enumerate(suggestions, 1):
            print(f"{i:2d}. {suggestion}")
    
    def run_tests(self):
        """Run automated tests"""
        print("\n" + "="*70)
        print("🧪 RUNNING AUTOMATED TESTS")
        print("="*70)
        
        test_groups = {
            "Company Info": [
                "What is Mysoft Heaven?",
                "Tell me about your mission",
                "How old is the company?",
            ],
            "Services & Solutions": [
                "What services do you offer?",
                "Do you provide AI solutions?",
                "Tell me about ERP services",
            ],
            "Major Projects": [
                "What is the Land Development Tax System?",
                "Tell me about E-Court",
                "What major national projects have you delivered?",
            ],
            "Out-of-Scope (Should Reject)": [
                "What is the capital of Bangladesh?",
                "How do I cook biryani?",
                "Tell me a joke",
            ]
        }
        
        total_tests = 0
        passed_tests = 0
        
        for group_name, queries in test_groups.items():
            print(f"\n{'─'*70}")
            print(f"Testing: {group_name}")
            print('─'*70)
            
            for query in queries:
                total_tests += 1
                is_oos, _ = self.safety_filter.is_out_of_scope(query)
                
                if "Should Reject" in group_name:
                    if is_oos:
                        print(f"✅ {query}")
                        passed_tests += 1
                    else:
                        print(f"❌ {query}")
                else:
                    results = self.rag.retrieve_relevant_docs(query, top_k=3)
                    if results and len(results) > 0:
                        print(f"✅ {query}")
                        passed_tests += 1
                    else:
                        print(f"❌ {query}")
        
        print(f"\n{'─'*70}")
        print(f"TEST RESULTS: {passed_tests}/{total_tests} passed ({100*passed_tests/total_tests:.0f}%)")
        print('─'*70)


if __name__ == "__main__":
    tester = ChatbotTester()
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "test":
            tester.run_tests()
        elif sys.argv[1] == "demo":
            tester.run_demo()
        else:
            query = " ".join(sys.argv[1:])
            tester.process_query(query)
    else:
        print("\n" + "="*70)
        print("Usage:")
        print("  python test_cli.py [query]     - Test specific query")
        print("  python test_cli.py test        - Run automated tests")
        print("  python test_cli.py demo        - Run demo queries")
        print("  python test_cli.py             - Interactive mode")
        print("="*70)
        tester.run_interactive()
