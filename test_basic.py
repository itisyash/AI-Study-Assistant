#!/usr/bin/env python3
"""
Basic test script to verify the core functionality of the AI Study Assistant
"""

import sys
import os

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.text_processor import TextProcessor
from src.utils import setup_page_config

def test_text_processor():
    """Test the text processor functionality"""
    print("Testing TextProcessor...")
    processor = TextProcessor()
    
    # Test with a simple text file
    with open('sample_texts/sample_article.txt', 'r', encoding='utf-8') as f:
        content = f.read()
    
    print(f"✓ Successfully read sample text file ({len(content)} characters)")
    
    # Test text cleaning
    cleaned_text = processor.clean_text(content)
    print(f"✓ Text cleaning successful ({len(cleaned_text)} characters after cleaning)")
    
    # Test text chunking
    chunks = processor.chunk_text(cleaned_text)
    print(f"✓ Text chunking successful ({len(chunks)} chunks created)")
    
    return True

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    
    try:
        import streamlit
        print("✓ Streamlit imported successfully")
    except ImportError as e:
        print(f"✗ Streamlit import failed: {e}")
        return False
    
    try:
        from streamlit_option_menu import option_menu
        print("✓ Streamlit Option Menu imported successfully")
    except ImportError as e:
        print(f"✗ Streamlit Option Menu import failed: {e}")
        return False
    
    try:
        import plotly.express as px
        print("✓ Plotly imported successfully")
    except ImportError as e:
        print(f"✗ Plotly import failed: {e}")
        return False
    
    try:
        import pandas as pd
        print("✓ Pandas imported successfully")
    except ImportError as e:
        print(f"✗ Pandas import failed: {e}")
        return False
    
    return True

def main():
    """Main test function"""
    print("AI Study Assistant - Basic Functionality Test")
    print("=" * 50)
    
    # Test imports
    if not test_imports():
        print("\n❌ Import tests failed!")
        return False
    
    print()
    
    # Test text processor
    if not test_text_processor():
        print("\n❌ Text processor tests failed!")
        return False
    
    print("\n✅ All basic tests passed!")
    print("\nNote: To use AI features (summarization, quiz generation, concept explanation),")
    print("you'll need to set up an OpenAI API key in the Streamlit interface.")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
