import os
import google.generativeai as genai
import json
import random
import streamlit as st
from typing import List, Dict, Any

class QuizGenerator:
    """Handles quiz generation using Google Gemini API"""
    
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
    
    def generate_quiz(self, text: str, num_questions: int = 5, question_type: str = "Multiple Choice", difficulty: str = "Medium") -> List[Dict[str, Any]]:
        """
        Generate quiz questions from text
        
        Args:
            text: Source text for quiz generation
            num_questions: Number of questions to generate
            question_type: Type of questions ("Multiple Choice", "True/False", "Mixed")
            difficulty: Difficulty level ("Easy", "Medium", "Hard")
            
        Returns:
            List[Dict]: List of quiz questions
        """
        if not self.model:
            return [{"error": "Gemini client not initialized. Please check your API key."}]
        
        # Determine question types to generate
        if question_type == "Mixed":
            # Mix of multiple choice and true/false
            mc_count = num_questions // 2
            tf_count = num_questions - mc_count
            questions = []
            
            # Generate multiple choice questions
            if mc_count > 0:
                mc_questions = self._generate_multiple_choice_questions(text, mc_count, difficulty)
                questions.extend(mc_questions)
            
            # Generate true/false questions
            if tf_count > 0:
                tf_questions = self._generate_true_false_questions(text, tf_count, difficulty)
                questions.extend(tf_questions)
            
            # Shuffle questions
            random.shuffle(questions)
            return questions
            
        elif question_type == "Multiple Choice":
            return self._generate_multiple_choice_questions(text, num_questions, difficulty)
        elif question_type == "True/False":
            return self._generate_true_false_questions(text, num_questions, difficulty)
        else:
            return self._generate_multiple_choice_questions(text, num_questions, difficulty)
    
    def _generate_multiple_choice_questions(self, text: str, num_questions: int, difficulty: str) -> List[Dict[str, Any]]:
        """Generate multiple choice questions"""
        
        prompt = f"""You are an expert educator who creates high-quality multiple choice questions. Always respond with valid JSON.

Generate {num_questions} multiple choice questions based on the following text. 
Difficulty level: {difficulty}

For each question, provide:
1. A clear question
2. 4 answer options (A, B, C, D)
3. The correct answer
4. A brief explanation of why the answer is correct

Format the response as a JSON array with the following structure:
[
    {{
        "question": "Question text here?",
        "options": ["Option A", "Option B", "Option C", "Option D"],
        "correct_answer": "Option A",
        "explanation": "Explanation of why this is correct",
        "type": "multiple_choice"
    }}
]

Text to base questions on:
{text[:3000]}

Make sure the questions test understanding of key concepts and are appropriate for {difficulty.lower()} difficulty."""
        
        try:
            # Update model if changed in session state
            model_name = st.session_state.get('selected_model', 'gemini-1.5-flash')
            if not self.model or str(self.model.model_name) != model_name:
                self.model = genai.GenerativeModel(model_name)
            
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    max_output_tokens=1500,
                    temperature=0.7
                )
            )
            
            response_text = response.text.strip()
            
            # Try to parse JSON response
            try:
                questions = json.loads(response_text)
                return questions
            except json.JSONDecodeError:
                # Fallback: generate questions manually
                return self._generate_fallback_questions(text, num_questions, "multiple_choice")
                
        except Exception as e:
            return [{"error": f"Error generating multiple choice questions: {str(e)}"}]
    
    def _generate_true_false_questions(self, text: str, num_questions: int, difficulty: str) -> List[Dict[str, Any]]:
        """Generate true/false questions"""
        
        prompt = f"""You are an expert educator who creates high-quality true/false questions. Always respond with valid JSON.

Generate {num_questions} true/false questions based on the following text.
Difficulty level: {difficulty}

For each question, provide:
1. A clear statement that can be evaluated as true or false
2. The correct answer (True or False)
3. A brief explanation of why the answer is correct

Format the response as a JSON array with the following structure:
[
    {{
        "question": "Statement that can be true or false.",
        "options": ["True", "False"],
        "correct_answer": "True",
        "explanation": "Explanation of why this is correct",
        "type": "true_false"
    }}
]

Text to base questions on:
{text[:3000]}

Make sure the statements are clear and test understanding of key concepts."""
        
        try:
            # Update model if changed in session state
            model_name = st.session_state.get('selected_model', 'gemini-1.5-flash')
            if not self.model or str(self.model.model_name) != model_name:
                self.model = genai.GenerativeModel(model_name)
            
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    max_output_tokens=1000,
                    temperature=0.7
                )
            )
            
            response_text = response.text.strip()
            
            # Try to parse JSON response
            try:
                questions = json.loads(response_text)
                return questions
            except json.JSONDecodeError:
                # Fallback: generate questions manually
                return self._generate_fallback_questions(text, num_questions, "true_false")
                
        except Exception as e:
            return [{"error": f"Error generating true/false questions: {str(e)}"}]
    
    def _generate_fallback_questions(self, text: str, num_questions: int, question_type: str) -> List[Dict[str, Any]]:
        """Generate fallback questions when JSON parsing fails"""
        questions = []
        
        # Simple fallback questions based on text content
        sentences = text.split('.')
        key_sentences = [s.strip() for s in sentences if len(s.strip()) > 20][:num_questions]
        
        for i, sentence in enumerate(key_sentences):
            if question_type == "multiple_choice":
                question = {
                    "question": f"What is the main topic discussed in: '{sentence[:100]}...'?",
                    "options": [
                        "Topic A",
                        "Topic B", 
                        "Topic C",
                        "Topic D"
                    ],
                    "correct_answer": "Topic A",
                    "explanation": "This is a fallback question. Please review the material for accurate answers.",
                    "type": "multiple_choice"
                }
            else:  # true_false
                question = {
                    "question": f"The text discusses {sentence[:50]}...",
                    "options": ["True", "False"],
                    "correct_answer": "True",
                    "explanation": "This is a fallback question. Please review the material for accurate answers.",
                    "type": "true_false"
                }
            
            questions.append(question)
        
        return questions
    
    def grade_quiz(self, questions: List[Dict[str, Any]], user_answers: Dict[int, str]) -> Dict[str, Any]:
        """
        Grade a quiz based on user answers
        
        Args:
            questions: List of quiz questions
            user_answers: Dictionary mapping question index to user's answer
            
        Returns:
            Dict: Grading results
        """
        correct = 0
        total = len(questions)
        
        for i, question in enumerate(questions):
            if i in user_answers:
                user_answer = user_answers[i]
                correct_answer = question.get('correct_answer', '')
                
                if user_answer == correct_answer:
                    correct += 1
        
        percentage = (correct / total) * 100 if total > 0 else 0
        
        return {
            'correct': correct,
            'total': total,
            'percentage': percentage,
            'grade': self._get_letter_grade(percentage)
        }
    
    def _get_letter_grade(self, percentage: float) -> str:
        """Convert percentage to letter grade"""
        if percentage >= 90:
            return 'A'
        elif percentage >= 80:
            return 'B'
        elif percentage >= 70:
            return 'C'
        elif percentage >= 60:
            return 'D'
        else:
            return 'F'
    
    def generate_study_guide(self, text: str, num_topics: int = 5) -> Dict[str, Any]:
        """
        Generate a study guide from text
        
        Args:
            text: Source text
            num_topics: Number of topics to cover
            
        Returns:
            Dict: Study guide with topics and key points
        """
        if not self.client:
            return {"error": "OpenAI client not initialized."}
        
        prompt = f"""
        Create a study guide with {num_topics} main topics based on the following text.
        For each topic, provide:
        1. Topic name
        2. Key points (3-5 bullet points)
        3. Important concepts to remember
        
        Format as JSON:
        {{
            "topics": [
                {{
                    "name": "Topic Name",
                    "key_points": ["Point 1", "Point 2", "Point 3"],
                    "concepts": ["Concept 1", "Concept 2"]
                }}
            ]
        }}
        
        Text:
        {text[:3000]}
        """
        
        try:
            model = st.session_state.get('selected_model', 'gpt-3.5-turbo')
            
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert educator who creates comprehensive study guides."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=1000,
                temperature=0.5
            )
            
            response_text = response.choices[0].message.content.strip()
            
            try:
                study_guide = json.loads(response_text)
                return study_guide
            except json.JSONDecodeError:
                return {"error": "Failed to parse study guide response"}
                
        except Exception as e:
            return {"error": f"Error generating study guide: {str(e)}"}
