import PyPDF2
import docx
import io
import re
from typing import Union

class TextProcessor:
    """Handles text extraction from various file formats"""
    
    def __init__(self):
        self.supported_formats = ['txt', 'pdf', 'docx']
    
    def process_file(self, uploaded_file) -> str:
        """
        Process uploaded file and extract text
        
        Args:
            uploaded_file: Streamlit uploaded file object
            
        Returns:
            str: Extracted and cleaned text
        """
        file_extension = uploaded_file.name.split('.')[-1].lower()
        
        if file_extension not in self.supported_formats:
            raise ValueError(f"Unsupported file format: {file_extension}")
        
        if file_extension == 'pdf':
            return self._extract_pdf_text(uploaded_file)
        elif file_extension == 'docx':
            return self._extract_docx_text(uploaded_file)
        elif file_extension == 'txt':
            return self._extract_txt_text(uploaded_file)
        else:
            raise ValueError(f"Unsupported file format: {file_extension}")
    
    def _extract_pdf_text(self, uploaded_file) -> str:
        """Extract text from PDF file"""
        try:
            pdf_reader = PyPDF2.PdfReader(io.BytesIO(uploaded_file.getvalue()))
            text = ""
            
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            
            return self._clean_text(text)
            
        except Exception as e:
            raise Exception(f"Error extracting text from PDF: {str(e)}")
    
    def _extract_docx_text(self, uploaded_file) -> str:
        """Extract text from DOCX file"""
        try:
            doc = docx.Document(io.BytesIO(uploaded_file.getvalue()))
            text = ""
            
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            
            return self._clean_text(text)
            
        except Exception as e:
            raise Exception(f"Error extracting text from DOCX: {str(e)}")
    
    def _extract_txt_text(self, uploaded_file) -> str:
        """Extract text from TXT file"""
        try:
            text = uploaded_file.getvalue().decode('utf-8')
            return self._clean_text(text)
            
        except Exception as e:
            raise Exception(f"Error extracting text from TXT: {str(e)}")
    
    def _clean_text(self, text: str) -> str:
        """
        Clean and preprocess extracted text
        
        Args:
            text: Raw extracted text
            
        Returns:
            str: Cleaned text
        """
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep punctuation
        text = re.sub(r'[^\w\s\.\,\!\?\;\:\-\(\)\[\]\{\}]', '', text)
        
        # Remove multiple newlines
        text = re.sub(r'\n\s*\n', '\n\n', text)
        
        # Remove leading/trailing whitespace
        text = text.strip()
        
        return text
    
    def split_text_into_chunks(self, text: str, chunk_size: int = 1000, overlap: int = 200) -> list:
        """
        Split text into overlapping chunks for processing
        
        Args:
            text: Input text
            chunk_size: Size of each chunk
            overlap: Overlap between chunks
            
        Returns:
            list: List of text chunks
        """
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), chunk_size - overlap):
            chunk = ' '.join(words[i:i + chunk_size])
            if chunk.strip():
                chunks.append(chunk)
        
        return chunks
    
    def extract_key_phrases(self, text: str, max_phrases: int = 10) -> list:
        """
        Extract key phrases from text using simple heuristics
        
        Args:
            text: Input text
            max_phrases: Maximum number of phrases to extract
            
        Returns:
            list: List of key phrases
        """
        # Simple key phrase extraction based on capitalization and frequency
        sentences = text.split('.')
        phrases = []
        
        for sentence in sentences:
            # Look for capitalized phrases (potential key terms)
            words = sentence.split()
            for i, word in enumerate(words):
                if (word[0].isupper() and len(word) > 3 and 
                    not word.lower() in ['the', 'and', 'for', 'with', 'this', 'that', 'have', 'from']):
                    
                    # Try to get a phrase around this word
                    start = max(0, i - 2)
                    end = min(len(words), i + 3)
                    phrase = ' '.join(words[start:end])
                    
                    if len(phrase) > 5 and phrase not in phrases:
                        phrases.append(phrase)
        
        # Return top phrases by length (simple heuristic)
        phrases.sort(key=len, reverse=True)
        return phrases[:max_phrases]
    
    def get_text_statistics(self, text: str) -> dict:
        """
        Get statistics about the text
        
        Args:
            text: Input text
            
        Returns:
            dict: Text statistics
        """
        words = text.split()
        sentences = text.split('.')
        paragraphs = text.split('\n\n')
        
        return {
            'word_count': len(words),
            'sentence_count': len([s for s in sentences if s.strip()]),
            'paragraph_count': len([p for p in paragraphs if p.strip()]),
            'character_count': len(text),
            'average_word_length': sum(len(word) for word in words) / len(words) if words else 0,
            'unique_words': len(set(words)),
            'vocabulary_diversity': len(set(words)) / len(words) if words else 0
        }
