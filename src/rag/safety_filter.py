"""
Safety Filter for Out-of-Scope Questions
Ensures the chatbot only responds to Mysoft Heaven (BD) Ltd. related queries
"""

from typing import Tuple, List
import re

class SafetyFilter:
    """Filter to identify and handle out-of-scope questions"""
    
    # Out-of-scope question patterns
    OUT_OF_SCOPE_KEYWORDS = {
        # Personal information requests
        "personal": [
            r"what.*name", r"who are you", r"your name", r"what.* call",
            r"personal information", r"age", r"where.*live", r"family"
        ],
        # Non-company related topics
        "general_knowledge": [
            r"what.*weather", r"capital of", r"who is", r"famous",
            r"recipe", r"sports", r"movie", r"music", r"game"
        ],
        # Harmful content
        "harmful": [
            r"how.*hack", r"how.*attack", r"malware", r"exploit",
            r"illegal", r"crime", r"drug", r"weapon"
        ],
        # Competitor information
        "competitor": [
            r"competitor.*company", r"rival.*software", r"other.*company"
        ]
    }
    
    # In-scope keywords for validation
    IN_SCOPE_KEYWORDS = [
        "mysoft", "heaven", "company", "service", "project", "system",
        "product", "client", "government", "software", "development",
        "solution", "platform", "technology", "team", "experience",
        "certification", "award", "bangladesh", "contact", "office"
    ]
    
    def __init__(self, relevance_threshold: float = 0.3):
        """
        Initialize Safety Filter
        
        Args:
            relevance_threshold: Minimum relevance score to consider as in-scope
        """
        self.relevance_threshold = relevance_threshold
    
    def is_out_of_scope(self, query: str) -> Tuple[bool, str]:
        """
        Check if query is out-of-scope
        
        Args:
            query: User question
            
        Returns:
            (is_out_of_scope: bool, reason: str)
        """
        query_lower = query.lower()
        
        # Check for out-of-scope patterns
        for category, patterns in self.OUT_OF_SCOPE_KEYWORDS.items():
            for pattern in patterns:
                if re.search(pattern, query_lower):
                    return True, f"Question appears to be about '{category}' which is outside Mysoft Heaven (BD) Ltd. scope"
        
        # Check if contains in-scope keywords
        has_in_scope = any(keyword in query_lower for keyword in self.IN_SCOPE_KEYWORDS)
        
        if not has_in_scope:
            return True, "Question does not appear to be related to Mysoft Heaven (BD) Ltd."
        
        return False, ""
    
    def validate_response_relevance(self, query: str, retrieved_docs: List[Tuple[str, float]]) -> Tuple[bool, str]:
        """
        Validate if retrieved documents are sufficiently relevant
        
        Args:
            query: User question
            retrieved_docs: List of (document, relevance_score) tuples
            
        Returns:
            (is_relevant: bool, reason: str)
        """
        if not retrieved_docs:
            return False, "No relevant documents found in company knowledge base"
        
        # Check average relevance score
        avg_relevance = sum(score for _, score in retrieved_docs) / len(retrieved_docs)
        
        if avg_relevance < self.relevance_threshold:
            return False, f"Retrieved documents have low relevance (score: {avg_relevance:.2f})"
        
        # Check if top result has minimum relevance
        top_relevance = retrieved_docs[0][1] if retrieved_docs else 0
        if top_relevance < self.relevance_threshold * 0.5:
            return False, f"Best matching document has insufficient relevance (score: {top_relevance:.2f})"
        
        return True, ""
    
    def get_out_of_scope_response(self, reason: str = "") -> str:
        """Get appropriate out-of-scope response"""
        base_response = """I appreciate your question, but I can only provide information about Mysoft Heaven (BD) Ltd. 
        
This chatbot is specifically designed to answer questions about our company, services, projects, and products. 
        
For information outside of Mysoft Heaven (BD) Ltd., please contact other appropriate resources.

**How can I help you with Mysoft Heaven (BD) Ltd. information?**
- Company overview and mission
- Our services and solutions
- Major projects we've delivered
- Products and systems
- Team and certifications
- Contact information"""
        
        if reason:
            return f"{reason}\n\n{base_response}"
        return base_response
    
    def get_low_relevance_response(self) -> str:
        """Get response when no relevant information is found"""
        return """I apologize, but I couldn't find relevant information in the company knowledge base about your question.

**Could you clarify what you'd like to know about Mysoft Heaven (BD) Ltd.?**

I can help you with:
- ✓ Company overview, mission, and vision
- ✓ Services and solutions offered
- ✓ Major projects and achievements
- ✓ Products and systems
- ✓ Certifications and awards
- ✓ Team expertise and experience
- ✓ Contact and office locations
- ✓ Government and private clients
- ✓ International partnerships

Please rephrase your question to get better results."""


if __name__ == "__main__":
    # Test safety filter
    safety_filter = SafetyFilter()
    
    test_questions = [
        "What services does Mysoft Heaven offer?",
        "What is your personal name?",
        "Tell me about the Land Development Tax System",
        "How to cook biryani?",
        "What is your company mission?",
        "How to hack a system?"
    ]
    
    print("SAFETY FILTER TEST")
    print("="*60)
    
    for question in test_questions:
        is_oos, reason = safety_filter.is_out_of_scope(question)
        status = "🔴 OUT-OF-SCOPE" if is_oos else "✅ IN-SCOPE"
        print(f"\n{status}: {question}")
        if reason:
            print(f"Reason: {reason}")
