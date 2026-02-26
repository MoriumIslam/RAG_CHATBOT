"""
Utility functions for Mysoft Heaven Chatbot
"""

import json
import os
from pathlib import Path
from datetime import datetime


def create_conversation_log(messages, filename=None):
    """Save conversation to file"""
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"conversations/chat_{timestamp}.json"
    
    os.makedirs(os.path.dirname(filename) or ".", exist_ok=True)
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(messages, f, indent=2, ensure_ascii=False)
    
    return filename


def load_json_data(filepath):
    """Load JSON data from file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_json_data(data, filepath):
    """Save JSON data to file"""
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def format_response(response, include_sources=False, sources=None):
    """Format response with markdown styling"""
    formatted = response
    
    if include_sources and sources:
        formatted += "\n\n**Sources:**\n"
        for i, source in enumerate(sources, 1):
            formatted += f"{i}. {source}\n"
    
    return formatted
