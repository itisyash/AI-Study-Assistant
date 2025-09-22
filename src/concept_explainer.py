import os
import google.generativeai as genai
import numpy as np
from sentence_transformers import SentenceTransformer
from typing import List, Dict, Any
import streamlit as st
from sklearn.metrics.pairwise import cosine_similarity

class ConceptExplainer:
    """Handles concept explanation using RAG (Retrieval-Augmented Generation)"""
    
    def __init__(self, text: str, chunk_size: int = 500, overlap: int = 100):
        """
        Initialize the concept explainer with text
        
        Args:
            text: Source text for explanations
            chunk_size: Size of text chunks
            overlap: Overlap between chunks
        """
        self.model = None
        self.text = text
        self.chunk_size = chunk_size
        self.overlap = overlap
        self.chunks = []
        self.embeddings = []
        self.embedding_model = None
        
        self._initialize_client()
        self._setup_rag()
    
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
    
    def _setup_rag(self):
        """Setup RAG components"""
        try:
            # Split text into chunks
            self.chunks = self._split_text_into_chunks()
            
            # Initialize embedding model
            self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
            
            # Generate embeddings for chunks
            self.embeddings = self.embedding_model.encode(self.chunks)
            
        except Exception as e:
            st.error(f"Error setting up RAG: {str(e)}")
    
    def _split_text_into_chunks(self) -> List[str]:
        """Split text into overlapping chunks"""
        words = self.text.split()
        chunks = []
        
        for i in range(0, len(words), self.chunk_size - self.overlap):
            chunk = ' '.join(words[i:i + self.chunk_size])
            if chunk.strip():
                chunks.append(chunk)
        
        return chunks
    
    def explain_concept(self, question: str, num_context_chunks: int = 3) -> str:
        """
        Explain a concept by answering a question using RAG
        
        Args:
            question: User's question
            num_context_chunks: Number of relevant chunks to retrieve
            
        Returns:
            str: Detailed explanation
        """
        if not self.model:
            return "Error: Gemini client not initialized. Please check your API key."
        
        try:
            # Retrieve relevant context
            relevant_chunks = self._retrieve_relevant_chunks(question, num_context_chunks)
            
            # Generate explanation using retrieved context
            explanation = self._generate_explanation(question, relevant_chunks)
            
            return explanation
            
        except Exception as e:
            return f"Error generating explanation: {str(e)}"
    
    def _retrieve_relevant_chunks(self, question: str, num_chunks: int) -> List[str]:
        """Retrieve most relevant text chunks for the question"""
        if not self.embedding_model or len(self.embeddings) == 0:
            return self.chunks[:num_chunks]  # Fallback
        
        try:
            # Encode the question
            question_embedding = self.embedding_model.encode([question])
            
            # Calculate similarities
            similarities = cosine_similarity(question_embedding, self.embeddings)[0]
            
            # Get indices of top similar chunks
            top_indices = np.argsort(similarities)[::-1][:num_chunks]
            
            # Return relevant chunks
            relevant_chunks = [self.chunks[i] for i in top_indices]
            
            return relevant_chunks
            
        except Exception as e:
            st.error(f"Error retrieving relevant chunks: {str(e)}")
            return self.chunks[:num_chunks]  # Fallback
    
    def _generate_explanation(self, question: str, context_chunks: List[str]) -> str:
        """Generate explanation using retrieved context"""
        
        # Combine context chunks
        context = "\n\n".join(context_chunks)
        
        prompt = f"""You are an expert educator who provides clear, accurate explanations based on the given context.

Based on the following context, provide a detailed and accurate answer to the user's question.
If the context doesn't contain enough information to answer the question, say so clearly.

Context:
{context}

Question: {question}

Please provide a comprehensive answer that:
1. Directly addresses the question
2. Uses information from the provided context
3. Is clear and easy to understand
4. Includes relevant examples or details when available"""
        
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
            return f"Error generating explanation: {str(e)}"
    
    def find_similar_concepts(self, concept: str, num_results: int = 5) -> List[Dict[str, Any]]:
        """
        Find concepts similar to the given concept
        
        Args:
            concept: Concept to find similarities for
            num_results: Number of similar concepts to return
            
        Returns:
            List[Dict]: List of similar concepts with relevance scores
        """
        if not self.embedding_model:
            return []
        
        try:
            # Encode the concept
            concept_embedding = self.embedding_model.encode([concept])
            
            # Calculate similarities with all chunks
            similarities = cosine_similarity(concept_embedding, self.embeddings)[0]
            
            # Get top similar chunks
            top_indices = np.argsort(similarities)[::-1][:num_results]
            
            similar_concepts = []
            for i in top_indices:
                similar_concepts.append({
                    'text': self.chunks[i][:200] + "...",  # Truncate for display
                    'relevance_score': float(similarities[i]),
                    'full_text': self.chunks[i]
                })
            
            return similar_concepts
            
        except Exception as e:
            st.error(f"Error finding similar concepts: {str(e)}")
            return []
    
    def generate_concept_map(self, main_concept: str, num_related: int = 5) -> Dict[str, Any]:
        """
        Generate a concept map for a given concept
        
        Args:
            main_concept: Main concept to map
            num_related: Number of related concepts to include
            
        Returns:
            Dict: Concept map structure
        """
        if not self.client:
            return {"error": "OpenAI client not initialized."}
        
        # Find similar concepts
        similar_concepts = self.find_similar_concepts(main_concept, num_related)
        
        # Generate relationships using AI
        prompt = f"""
        Create a concept map for "{main_concept}" based on the following related concepts.
        For each concept, identify the relationship to the main concept.
        
        Main Concept: {main_concept}
        
        Related Concepts:
        {chr(10).join([f"- {concept['text'][:100]}..." for concept in similar_concepts])}
        
        Format the response as JSON:
        {{
            "main_concept": "{main_concept}",
            "related_concepts": [
                {{
                    "concept": "Related concept name",
                    "relationship": "How it relates to main concept",
                    "description": "Brief description"
                }}
            ]
        }}
        """
        
        try:
            model = st.session_state.get('selected_model', 'gpt-3.5-turbo')
            
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert at creating concept maps and identifying relationships between concepts."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=600,
                temperature=0.5
            )
            
            response_text = response.choices[0].message.content.strip()
            
            try:
                import json
                concept_map = json.loads(response_text)
                return concept_map
            except json.JSONDecodeError:
                return {"error": "Failed to parse concept map response"}
                
        except Exception as e:
            return {"error": f"Error generating concept map: {str(e)}"}
    
    def get_key_terms(self, num_terms: int = 10) -> List[str]:
        """
        Extract key terms from the text
        
        Args:
            num_terms: Number of key terms to extract
            
        Returns:
            List[str]: List of key terms
        """
        if not self.client:
            return []
        
        prompt = f"""
        Extract the {num_terms} most important key terms or concepts from the following text.
        Return them as a simple list, one term per line.
        
        Text:
        {self.text[:2000]}
        
        Key Terms:
        """
        
        try:
            model = st.session_state.get('selected_model', 'gpt-3.5-turbo')
            
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert at identifying key terms and concepts from text."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=300,
                temperature=0.3
            )
            
            response_text = response.choices[0].message.content.strip()
            
            # Parse response into list
            terms = []
            for line in response_text.split('\n'):
                line = line.strip()
                if line and not line.startswith('Key Terms:'):
                    # Remove numbering if present
                    line = line.lstrip('0123456789.- ')
                    if line:
                        terms.append(line)
            
            return terms[:num_terms]
            
        except Exception as e:
            return []
    
    def explain_relationship(self, concept1: str, concept2: str) -> str:
        """
        Explain the relationship between two concepts
        
        Args:
            concept1: First concept
            concept2: Second concept
            
        Returns:
            str: Explanation of the relationship
        """
        if not self.client:
            return "Error: OpenAI client not initialized."
        
        # Find relevant chunks for both concepts
        chunks1 = self._retrieve_relevant_chunks(concept1, 2)
        chunks2 = self._retrieve_relevant_chunks(concept2, 2)
        
        # Combine context
        context = "\n\n".join(chunks1 + chunks2)
        
        prompt = f"""
        Based on the following context, explain the relationship between "{concept1}" and "{concept2}".
        
        Context:
        {context}
        
        Please explain:
        1. How these concepts are related
        2. Any similarities or differences
        3. How they work together or complement each other
        4. Any cause-and-effect relationships
        """
        
        try:
            model = st.session_state.get('selected_model', 'gpt-3.5-turbo')
            
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert at explaining relationships between concepts."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=600,
                temperature=0.4
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            return f"Error explaining relationship: {str(e)}"
