"""Configuration settings for the Interview Prep Chatbot"""

import os
from typing import Dict, Any

# Default configuration
DEFAULT_CONFIG: Dict[str, Any] = {
    "model_name": "gpt-3.5-turbo",
    "temperature": 0.7,
    "max_questions": 10,
    "question_types": [
        "Technical/role-specific questions",
        "Behavioral questions", 
        "Situational questions",
        "Experience and skills questions"
    ]
}

# Streamlit page configuration
PAGE_CONFIG: Dict[str, Any] = {
    "page_title": "Interview Prep Chatbot",
    "page_icon": "🎯",
    "layout": "wide",
    "initial_sidebar_state": "collapsed"
}

def get_openai_api_key() -> str:
    """Get OpenAI API key from environment variables"""
    return os.getenv("OPENAI_API_KEY", "")

def validate_api_key(api_key: str) -> bool:
    """Validate if API key is present and properly formatted"""
    return bool(api_key and api_key.startswith("sk-") and len(api_key) > 20)
