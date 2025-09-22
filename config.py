"""
Configuration file for AI Study Assistant
"""

import os
from typing import Dict, Any

# Google Gemini Configuration
GEMINI_MODELS = {
    "gemini-1.5-flash": {
        "name": "Gemini 1.5 Flash",
        "description": "Fast and efficient for most tasks",
        "max_tokens": 8192,
        "temperature_range": (0.0, 1.0)
    },
    "gemini-1.5-pro": {
        "name": "Gemini 1.5 Pro",
        "description": "More accurate and capable for complex tasks",
        "max_tokens": 8192,
        "temperature_range": (0.0, 1.0)
    },
    "gemini-1.0-pro": {
        "name": "Gemini 1.0 Pro",
        "description": "Reliable and well-tested model",
        "max_tokens": 30720,
        "temperature_range": (0.0, 1.0)
    }
}

# Default model settings
DEFAULT_MODEL = "gemini-1.5-flash"
DEFAULT_TEMPERATURE = 0.3
DEFAULT_MAX_TOKENS = 500

# Text Processing Configuration
TEXT_CHUNK_SIZE = 1000
TEXT_OVERLAP = 200
MAX_TEXT_LENGTH = 4000  # For API calls

# Quiz Configuration
DEFAULT_QUIZ_QUESTIONS = 5
MAX_QUIZ_QUESTIONS = 15
QUIZ_TYPES = ["Multiple Choice", "True/False", "Mixed"]
DIFFICULTY_LEVELS = ["Easy", "Medium", "Hard"]

# Summary Configuration
SUMMARY_LENGTHS = [
    "Short (2-3 sentences)",
    "Medium (4-6 sentences)", 
    "Long (7-10 sentences)"
]

SUMMARY_STYLES = ["Academic", "Simple", "Bullet Points"]

# RAG Configuration
RAG_CHUNK_SIZE = 500
RAG_OVERLAP = 100
RAG_CONTEXT_CHUNKS = 3

# File Upload Configuration
SUPPORTED_FORMATS = ['txt', 'pdf', 'docx']
MAX_FILE_SIZE_MB = 50

# UI Configuration
PAGE_TITLE = "AI Study Assistant"
PAGE_ICON = "🤖"
LAYOUT = "wide"

# Dashboard Configuration
DASHBOARD_METRICS = [
    "Words Studied",
    "Summary Length", 
    "Quizzes Taken",
    "Best Score"
]

# Grading Configuration
GRADE_THRESHOLDS = {
    'A': 90,
    'B': 80,
    'C': 70,
    'D': 60,
    'F': 0
}

# Performance Feedback
PERFORMANCE_MESSAGES = {
    'excellent': "🎉 Excellent! You have a strong understanding of the material.",
    'good': "👍 Good job! You understand most of the concepts.",
    'needs_improvement': "📚 Keep studying! Review the material and try again."
}

def get_config() -> Dict[str, Any]:
    """Get the complete configuration dictionary"""
    return {
        'gemini_models': GEMINI_MODELS,
        'default_model': DEFAULT_MODEL,
        'default_temperature': DEFAULT_TEMPERATURE,
        'default_max_tokens': DEFAULT_MAX_TOKENS,
        'text_chunk_size': TEXT_CHUNK_SIZE,
        'text_overlap': TEXT_OVERLAP,
        'max_text_length': MAX_TEXT_LENGTH,
        'default_quiz_questions': DEFAULT_QUIZ_QUESTIONS,
        'max_quiz_questions': MAX_QUIZ_QUESTIONS,
        'quiz_types': QUIZ_TYPES,
        'difficulty_levels': DIFFICULTY_LEVELS,
        'summary_lengths': SUMMARY_LENGTHS,
        'summary_styles': SUMMARY_STYLES,
        'rag_chunk_size': RAG_CHUNK_SIZE,
        'rag_overlap': RAG_OVERLAP,
        'rag_context_chunks': RAG_CONTEXT_CHUNKS,
        'supported_formats': SUPPORTED_FORMATS,
        'max_file_size_mb': MAX_FILE_SIZE_MB,
        'page_title': PAGE_TITLE,
        'page_icon': PAGE_ICON,
        'layout': LAYOUT,
        'dashboard_metrics': DASHBOARD_METRICS,
        'grade_thresholds': GRADE_THRESHOLDS,
        'performance_messages': PERFORMANCE_MESSAGES
    }

def get_api_key() -> str:
    """Get Google Gemini API key from environment or return empty string"""
    return os.getenv("GOOGLE_API_KEY", "")

def is_api_key_configured() -> bool:
    """Check if Google Gemini API key is configured"""
    return bool(get_api_key())
