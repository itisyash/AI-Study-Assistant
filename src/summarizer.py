import os
import google.generativeai as genai
from typing import Optional
import streamlit as st

class TextSummarizer:
    """Handles text summarization using Google Gemini API"""
    
    def __init__(self):
        self.model = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize Gemini client"""
        api_key = os.getenv("GOOGLE_API_KEY")
        if api_key:
            try:
                genai.configure(api_key=api_key)
                # Get default model from session state or use default
                model_name = st.session_state.get('selected_model', 'gemini-1.5-flash')
                self.model = genai.GenerativeModel(model_name)
            except Exception as e:
                st.error(f"Error initializing Gemini client: {str(e)}")
        else:
            st.warning("Google API key not found. Please set it in the sidebar.")
    
    def generate_summary(self, text: str, length: str = "Medium", style: str = "Academic") -> str:
        """
        Generate a summary of the given text
        
        Args:
            text: Input text to summarize
            length: Desired length of summary
            style: Style of the summary
            
        Returns:
            str: Generated summary
        """
        if not self.model:
            return "Error: Gemini client not initialized. Please check your API key."
        
        # Determine target length based on input
        length_mapping = {
            "Short (2-3 sentences)": "2-3 sentences",
            "Medium (4-6 sentences)": "4-6 sentences", 
            "Long (7-10 sentences)": "7-10 sentences"
        }
        
        style_mapping = {
            "Academic": "academic and formal",
            "Simple": "simple and easy to understand",
            "Bullet Points": "bullet points format"
        }
        
        target_length = length_mapping.get(length, "4-6 sentences")
        target_style = style_mapping.get(style, "academic")
        
        # Create prompt for summarization
        prompt = f"""You are an expert at creating {target_style} summaries. Focus on the main points and key concepts.

Please create a {target_style} summary of the following text in {target_length}.

Text to summarize:
{text[:4000]}

Summary:"""
        
        try:
            # Update model if changed in session state
            model_name = st.session_state.get('selected_model', 'gemini-1.5-flash')
            if not self.model or str(self.model.model_name) != model_name:
                self.model = genai.GenerativeModel(model_name)
            
            # Generate content using Gemini
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    max_output_tokens=500,
                    temperature=0.3
                )
            )
            
            summary = response.text.strip()
            
            # Format bullet points if requested
            if style == "Bullet Points":
                summary = self._format_bullet_points(summary)
            
            return summary
            
        except Exception as e:
            return f"Error generating summary: {str(e)}"
    
    def _format_bullet_points(self, text: str) -> str:
        """Convert text to bullet point format"""
        sentences = text.split('. ')
        bullet_points = []
        
        for sentence in sentences:
            if sentence.strip():
                # Remove leading numbers or bullets if present
                sentence = sentence.lstrip('0123456789.- ')
                bullet_points.append(f"• {sentence}")
        
        return '\n'.join(bullet_points)
    
    def generate_chapter_summary(self, text: str, chapter_title: str = "") -> str:
        """
        Generate a chapter-specific summary
        
        Args:
            text: Chapter text
            chapter_title: Title of the chapter
            
        Returns:
            str: Chapter summary
        """
        if not self.model:
            return "Error: Gemini client not initialized."
        
        prompt = f"""You are an expert educator who creates clear, structured chapter summaries.

Create a comprehensive chapter summary for "{chapter_title}" that includes:
1. Main topics covered
2. Key concepts and definitions
3. Important examples or case studies
4. Main takeaways

Chapter content:
{text[:4000]}

Chapter Summary:"""
        
        try:
            # Update model if changed in session state
            model_name = st.session_state.get('selected_model', 'gemini-1.5-flash')
            if not self.model or str(self.model.model_name) != model_name:
                self.model = genai.GenerativeModel(model_name)
            
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    max_output_tokens=800,
                    temperature=0.3
                )
            )
            
            return response.text.strip()
            
        except Exception as e:
            return f"Error generating chapter summary: {str(e)}"
    
    def generate_executive_summary(self, text: str) -> str:
        """
        Generate an executive summary (high-level overview)
        
        Args:
            text: Input text
            
        Returns:
            str: Executive summary
        """
        if not self.model:
            return "Error: Gemini client not initialized."
        
        prompt = f"""You are an expert at creating concise executive summaries.

Create an executive summary of the following text. This should be a high-level overview that captures the essence of the content in 2-3 sentences.

Text:
{text[:3000]}

Executive Summary:"""
        
        try:
            # Update model if changed in session state
            model_name = st.session_state.get('selected_model', 'gemini-1.5-flash')
            if not self.model or str(self.model.model_name) != model_name:
                self.model = genai.GenerativeModel(model_name)
            
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    max_output_tokens=200,
                    temperature=0.2
                )
            )
            
            return response.text.strip()
            
        except Exception as e:
            return f"Error generating executive summary: {str(e)}"
    
    def extract_key_points(self, text: str, num_points: int = 5) -> list:
        """
        Extract key points from text
        
        Args:
            text: Input text
            num_points: Number of key points to extract
            
        Returns:
            list: List of key points
        """
        if not self.model:
            return ["Error: Gemini client not initialized."]
        
        prompt = f"""You are an expert at identifying and extracting key points from text.

Extract the {num_points} most important key points from the following text. Present each point as a concise statement.

Text:
{text[:3000]}

Key Points:"""
        
        try:
            # Update model if changed in session state
            model_name = st.session_state.get('selected_model', 'gemini-1.5-flash')
            if not self.model or str(self.model.model_name) != model_name:
                self.model = genai.GenerativeModel(model_name)
            
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    max_output_tokens=400,
                    temperature=0.3
                )
            )
            
            key_points_text = response.text.strip()
            
            # Parse the response into a list
            points = []
            for line in key_points_text.split('\n'):
                line = line.strip()
                if line and not line.startswith('Key Points:'):
                    # Remove numbering if present
                    line = line.lstrip('0123456789.- ')
                    if line:
                        points.append(line)
            
            return points[:num_points]
            
        except Exception as e:
            return [f"Error extracting key points: {str(e)}"]
