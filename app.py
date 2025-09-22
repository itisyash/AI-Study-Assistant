import streamlit as st
import os
from pathlib import Path
import tempfile
from streamlit_option_menu import option_menu
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Import our custom modules
from src.text_processor import TextProcessor
from src.summarizer import TextSummarizer
from src.quiz_generator import QuizGenerator
from src.concept_explainer import ConceptExplainer
from src.utils import setup_page_config, create_sidebar

def main():
    # Setup page configuration
    setup_page_config()
    
    # Initialize session state
    if 'uploaded_file' not in st.session_state:
        st.session_state.uploaded_file = None
    if 'processed_text' not in st.session_state:
        st.session_state.processed_text = None
    if 'summary' not in st.session_state:
        st.session_state.summary = None
    if 'quiz_questions' not in st.session_state:
        st.session_state.quiz_questions = []
    if 'user_answers' not in st.session_state:
        st.session_state.user_answers = {}
    if 'quiz_score' not in st.session_state:
        st.session_state.quiz_score = None
    if 'concept_explainer' not in st.session_state:
        st.session_state.concept_explainer = None
    
    # Create sidebar
    create_sidebar()
    
    # Enhanced main header with modern design
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem 2rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        box-shadow: 0 20px 40px rgba(102, 126, 234, 0.15);
        position: relative;
        overflow: hidden;
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grain" width="100" height="100" patternUnits="userSpaceOnUse"><circle cx="50" cy="50" r="1" fill="white" opacity="0.1"/></pattern></defs><rect width="100" height="100" fill="url(%23grain)"/></svg>');
        opacity: 0.3;
    }
    
    .header-content {
        position: relative;
        z-index: 2;
        text-align: center;
        color: white;
    }
    
    .header-title {
        font-family: 'Inter', sans-serif;
        font-size: 3.5rem;
        font-weight: 700;
        margin-bottom: 1rem;
        text-shadow: 0 2px 4px rgba(0,0,0,0.1);
        letter-spacing: -0.02em;
    }
    
    .header-subtitle {
        font-family: 'Inter', sans-serif;
        font-size: 1.3rem;
        font-weight: 400;
        opacity: 0.9;
        margin-bottom: 0;
        line-height: 1.6;
    }
    
    .floating-icons {
        position: absolute;
        top: 20px;
        right: 20px;
        font-size: 2rem;
        opacity: 0.3;
        animation: float 6s ease-in-out infinite;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
    }
    
    .feature-highlight {
        background: rgba(255, 255, 255, 0.1);
        padding: 0.5rem 1rem;
        border-radius: 25px;
        display: inline-block;
        margin-top: 1rem;
        font-size: 0.9rem;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    </style>
    
    <div class="main-header">
        <div class="floating-icons">✨</div>
        <div class="header-content">
            <h1 class="header-title">🤖 AI Study Assistant</h1>
            <p class="header-subtitle">
                Transform your learning with AI-powered summarization, interactive quizzes, and intelligent explanations
            </p>
               <div class="feature-highlight">
                   🚀 Powered by Google Gemini • 📊 Real-time Analytics • 🎯 Smart Assessment
               </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Enhanced navigation menu
    selected = option_menu(
        menu_title=None,
        options=["📚 Upload & Summarize", "🎯 Generate Quiz", "💡 Concept Explainer", "📊 Progress Dashboard"],
        icons=["book", "target", "lightbulb", "chart"],
        menu_icon="cast",
        default_index=0,
        orientation="horizontal",
        styles={
            "container": {
                "padding": "0.5rem 0",
                "background-color": "rgba(255, 255, 255, 0.05)",
                "border-radius": "15px",
                "backdrop-filter": "blur(10px)",
                "border": "1px solid rgba(255, 255, 255, 0.1)",
                "box-shadow": "0 8px 32px rgba(0, 0, 0, 0.1)"
            },
            "icon": {"color": "#667eea", "font-size": "20px"},
            "nav-link": {
                "font-family": "'Inter', sans-serif",
                "font-size": "16px",
                "font-weight": "500",
                "text-align": "center",
                "margin": "0.2rem",
                "padding": "0.8rem 1.5rem",
                "--hover-color": "rgba(102, 126, 234, 0.1)",
                "border-radius": "10px",
                "transition": "all 0.3s ease"
            },
            "nav-link-selected": {
                "background": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
                "color": "white",
                "box-shadow": "0 4px 15px rgba(102, 126, 234, 0.3)"
            }
        }
    )
    
    # Initialize components
    text_processor = TextProcessor()
    summarizer = TextSummarizer()
    quiz_generator = QuizGenerator()
    
    # Page routing
    if selected == "📚 Upload & Summarize":
        show_upload_summarize_page(text_processor, summarizer)
    elif selected == "🎯 Generate Quiz":
        show_quiz_page(quiz_generator)
    elif selected == "💡 Concept Explainer":
        show_concept_explainer_page()
    elif selected == "📊 Progress Dashboard":
        show_dashboard_page()

def show_upload_summarize_page(text_processor, summarizer):
    """Display the upload and summarization page"""
    
    # Enhanced page header
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #f8f9ff 0%, #e8f2ff 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        border-left: 5px solid #667eea;
        box-shadow: 0 4px 20px rgba(102, 126, 234, 0.1);
    ">
        <h2 style="
            color: #2d3748;
            margin: 0 0 0.5rem 0;
            font-family: 'Inter', sans-serif;
            font-weight: 600;
            font-size: 2rem;
        ">📚 Upload & Summarize</h2>
        <p style="
            color: #718096;
            margin: 0;
            font-size: 1.1rem;
            line-height: 1.6;
        ">Transform your study materials into concise, AI-powered summaries</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Enhanced file upload section
    st.markdown("""
    <style>
    .upload-section {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
        border: 1px solid rgba(102, 126, 234, 0.1);
        margin-bottom: 2rem;
    }
    
    .upload-header {
        display: flex;
        align-items: center;
        margin-bottom: 1.5rem;
    }
    
    .upload-icon {
        font-size: 2rem;
        margin-right: 1rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .upload-title {
        font-family: 'Inter', sans-serif;
        font-size: 1.5rem;
        font-weight: 600;
        color: #2d3748;
        margin: 0;
    }
    
    .file-info-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1rem;
        margin-top: 1.5rem;
    }
    
    .file-info-card {
        background: linear-gradient(135deg, #f8f9ff 0%, #e8f2ff 100%);
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        border: 1px solid rgba(102, 126, 234, 0.1);
        transition: transform 0.3s ease;
    }
    
    .file-info-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.15);
    }
    
    .file-info-value {
        font-size: 1.8rem;
        font-weight: 700;
        color: #667eea;
        margin-bottom: 0.5rem;
    }
    
    .file-info-label {
        font-size: 0.9rem;
        color: #718096;
        font-weight: 500;
    }
    
    .success-message {
        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
        border: 1px solid #c3e6cb;
        border-radius: 12px;
        padding: 1rem 1.5rem;
        margin-top: 1rem;
        display: flex;
        align-items: center;
        box-shadow: 0 4px 15px rgba(40, 167, 69, 0.1);
    }
    
    .success-icon {
        font-size: 1.5rem;
        margin-right: 0.75rem;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="upload-section">
        <div class="upload-header">
            <div class="upload-icon">📄</div>
            <h3 class="upload-title">Upload Your Study Material</h3>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Choose a file",
        type=['txt', 'pdf', 'docx'],
        help="Supported formats: PDF, DOCX, TXT",
        label_visibility="collapsed"
    )
    
    if uploaded_file is not None:
        st.session_state.uploaded_file = uploaded_file
        
        # Process the uploaded file
        with st.spinner("🔄 Processing your document..."):
            try:
                processed_text = text_processor.process_file(uploaded_file)
                st.session_state.processed_text = processed_text
                
                # Enhanced file info display
                st.markdown(f"""
                <div class="file-info-grid">
                    <div class="file-info-card">
                        <div class="file-info-value">{len(uploaded_file.getvalue()) / 1024:.1f} KB</div>
                        <div class="file-info-label">File Size</div>
                    </div>
                    <div class="file-info-card">
                        <div class="file-info-value">{len(processed_text.split()):,}</div>
                        <div class="file-info-label">Word Count</div>
                    </div>
                    <div class="file-info-card">
                        <div class="file-info-value">{len(processed_text):,}</div>
                        <div class="file-info-label">Characters</div>
                    </div>
                    <div class="file-info-card">
                        <div class="file-info-value">{len(processed_text.split('.')) - 1}</div>
                        <div class="file-info-label">Sentences</div>
                    </div>
                </div>
                
                <div class="success-message">
                    <div class="success-icon">✅</div>
                    <div>
                        <strong>Document processed successfully!</strong><br>
                        Your file has been analyzed and is ready for summarization.
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"❌ Error processing file: {str(e)}")
                return
    
    # Enhanced text input section
    st.markdown("""
    <div style="
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
        border: 1px solid rgba(102, 126, 234, 0.1);
        margin-bottom: 2rem;
    ">
        <div style="display: flex; align-items: center; margin-bottom: 1.5rem;">
            <div style="font-size: 2rem; margin-right: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">📝</div>
            <h3 style="font-family: 'Inter', sans-serif; font-size: 1.5rem; font-weight: 600; color: #2d3748; margin: 0;">Or Paste Your Text</h3>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    text_input = st.text_area(
        "Paste your text here",
        height=200,
        placeholder="Enter your study material here...",
        label_visibility="collapsed"
    )
    
    if text_input:
        st.session_state.processed_text = text_input
        st.success("✅ Text input received!")
    
    # Enhanced summarization section
    if st.session_state.processed_text:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, #f8f9ff 0%, #e8f2ff 100%);
            padding: 2rem;
            border-radius: 15px;
            margin: 2rem 0;
            border-left: 5px solid #667eea;
            box-shadow: 0 4px 20px rgba(102, 126, 234, 0.1);
        ">
            <div style="display: flex; align-items: center; margin-bottom: 1.5rem;">
                <div style="font-size: 2rem; margin-right: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">📋</div>
                <h3 style="font-family: 'Inter', sans-serif; font-size: 1.5rem; font-weight: 600; color: #2d3748; margin: 0;">Generate Summary</h3>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Enhanced configuration section
        st.markdown("""
        <div style="
            background: white;
            padding: 2rem;
            border-radius: 15px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
            border: 1px solid rgba(102, 126, 234, 0.1);
            margin-bottom: 2rem;
        ">
            <h4 style="font-family: 'Inter', sans-serif; color: #2d3748; margin-bottom: 1rem;">⚙️ Summary Configuration</h4>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            summary_length = st.selectbox(
                "Summary Length",
                ["Short (2-3 sentences)", "Medium (4-6 sentences)", "Long (7-10 sentences)"],
                help="Choose the desired length of your summary"
            )
        
        with col2:
            summary_style = st.selectbox(
                "Summary Style",
                ["Academic", "Simple", "Bullet Points"],
                help="Choose the style of your summary"
            )
        
        # Enhanced generate button
        if st.button("🚀 Generate Summary", type="primary", use_container_width=True):
            with st.spinner("🤖 AI is generating your summary..."):
                try:
                    summary = summarizer.generate_summary(
                        st.session_state.processed_text,
                        length=summary_length,
                        style=summary_style
                    )
                    st.session_state.summary = summary
                    
                    # Enhanced summary display
                    st.markdown("""
                    <div style="
                        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
                        border: 1px solid #c3e6cb;
                        border-radius: 15px;
                        padding: 1.5rem;
                        margin: 2rem 0;
                        box-shadow: 0 8px 32px rgba(40, 167, 69, 0.1);
                    ">
                        <div style="display: flex; align-items: center; margin-bottom: 1rem;">
                            <div style="font-size: 1.5rem; margin-right: 0.75rem;">✅</div>
                            <h3 style="font-family: 'Inter', sans-serif; color: #2d3748; margin: 0;">Summary Generated Successfully!</h3>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown("""
                    <div style="
                        background: white;
                        padding: 2rem;
                        border-radius: 15px;
                        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
                        border: 1px solid rgba(102, 126, 234, 0.1);
                        margin-bottom: 2rem;
                    ">
                        <div style="display: flex; align-items: center; margin-bottom: 1.5rem;">
                            <div style="font-size: 2rem; margin-right: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">📖</div>
                            <h3 style="font-family: 'Inter', sans-serif; font-size: 1.5rem; font-weight: 600; color: #2d3748; margin: 0;">Your Summary</h3>
                        </div>
                        <div style="
                            background: #f8f9fa;
                            padding: 1.5rem;
                            border-radius: 10px;
                            border-left: 4px solid #667eea;
                            font-family: 'Inter', sans-serif;
                            line-height: 1.6;
                            color: #2d3748;
                        ">
                    """, unsafe_allow_html=True)
                    
                    st.markdown(summary)
                    
                    st.markdown("</div></div>", unsafe_allow_html=True)
                    
                    # Enhanced download section
                    col1, col2, col3 = st.columns([1, 2, 1])
                    with col2:
                        st.download_button(
                            label="📥 Download Summary",
                            data=summary,
                            file_name=f"summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                    
                except Exception as e:
                    st.error(f"❌ Error generating summary: {str(e)}")

def show_quiz_page(quiz_generator):
    """Display the quiz generation page"""
    
    # Enhanced quiz page header
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #fff5f5 0%, #ffe8e8 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        border-left: 5px solid #e53e3e;
        box-shadow: 0 4px 20px rgba(229, 62, 62, 0.1);
    ">
        <h2 style="
            color: #2d3748;
            margin: 0 0 0.5rem 0;
            font-family: 'Inter', sans-serif;
            font-weight: 600;
            font-size: 2rem;
        ">🎯 Generate Quiz</h2>
        <p style="
            color: #718096;
            margin: 0;
            font-size: 1.1rem;
            line-height: 1.6;
        ">Create interactive quizzes from your study material to test your knowledge</p>
    </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.processed_text and not st.session_state.summary:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
            border: 1px solid #ffeaa7;
            border-radius: 15px;
            padding: 2rem;
            text-align: center;
            box-shadow: 0 8px 32px rgba(255, 193, 7, 0.1);
        ">
            <div style="font-size: 3rem; margin-bottom: 1rem;">⚠️</div>
            <h3 style="font-family: 'Inter', sans-serif; color: #856404; margin-bottom: 1rem;">No Study Material Found</h3>
            <p style="color: #856404; margin: 0; font-size: 1.1rem;">
                Please upload a file or paste text in the <strong>Upload & Summarize</strong> section first.
            </p>
        </div>
        """, unsafe_allow_html=True)
        return
    
    # Enhanced quiz configuration
    st.markdown("""
    <div style="
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
        border: 1px solid rgba(229, 62, 62, 0.1);
        margin-bottom: 2rem;
    ">
        <div style="display: flex; align-items: center; margin-bottom: 1.5rem;">
            <div style="font-size: 2rem; margin-right: 1rem; background: linear-gradient(135deg, #e53e3e 0%, #c53030 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">⚙️</div>
            <h3 style="font-family: 'Inter', sans-serif; font-size: 1.5rem; font-weight: 600; color: #2d3748; margin: 0;">Quiz Configuration</h3>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Enhanced configuration grid
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, #f8f9ff 0%, #e8f2ff 100%);
            padding: 1.5rem;
            border-radius: 12px;
            text-align: center;
            border: 1px solid rgba(102, 126, 234, 0.1);
            margin-bottom: 1rem;
        ">
            <div style="font-size: 1.5rem; margin-bottom: 0.5rem;">📊</div>
            <div style="font-weight: 600; color: #2d3748; margin-bottom: 1rem;">Number of Questions</div>
        </div>
        """, unsafe_allow_html=True)
        num_questions = st.slider("Number of Questions", 3, 15, 5, label_visibility="collapsed")
    
    with col2:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, #f8f9ff 0%, #e8f2ff 100%);
            padding: 1.5rem;
            border-radius: 12px;
            text-align: center;
            border: 1px solid rgba(102, 126, 234, 0.1);
            margin-bottom: 1rem;
        ">
            <div style="font-size: 1.5rem; margin-bottom: 0.5rem;">🎲</div>
            <div style="font-weight: 600; color: #2d3748; margin-bottom: 1rem;">Question Type</div>
        </div>
        """, unsafe_allow_html=True)
        question_type = st.selectbox(
            "Question Type",
            ["Multiple Choice", "True/False", "Mixed"],
            label_visibility="collapsed"
        )
    
    with col3:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, #f8f9ff 0%, #e8f2ff 100%);
            padding: 1.5rem;
            border-radius: 12px;
            text-align: center;
            border: 1px solid rgba(102, 126, 234, 0.1);
            margin-bottom: 1rem;
        ">
            <div style="font-size: 1.5rem; margin-bottom: 0.5rem;">⚡</div>
            <div style="font-weight: 600; color: #2d3748; margin-bottom: 1rem;">Difficulty Level</div>
        </div>
        """, unsafe_allow_html=True)
        difficulty = st.selectbox(
            "Difficulty Level",
            ["Easy", "Medium", "Hard"],
            label_visibility="collapsed"
        )
    
    # Source text selection
    source_text = st.selectbox(
        "Source for Quiz Generation",
        ["Original Text", "Summary (if available)"],
        help="Choose whether to generate questions from the original text or the summary"
    )
    
    if source_text == "Summary (if available)" and not st.session_state.summary:
        st.warning("No summary available. Using original text.")
        source_text = "Original Text"
    
    text_for_quiz = st.session_state.summary if source_text == "Summary (if available)" else st.session_state.processed_text
    
    if st.button("🎲 Generate Quiz", type="primary", use_container_width=True):
        with st.spinner("🤖 AI is generating your quiz questions..."):
            try:
                questions = quiz_generator.generate_quiz(
                    text_for_quiz,
                    num_questions=num_questions,
                    question_type=question_type,
                    difficulty=difficulty
                )
                
                # Validate questions before storing
                valid_questions = []
                for i, q in enumerate(questions):
                    if isinstance(q, dict) and 'question' in q:
                        valid_questions.append(q)
                    elif isinstance(q, dict) and 'error' in q:
                        st.warning(f"Question {i+1}: {q['error']}")
                    else:
                        st.warning(f"Question {i+1}: Invalid format, skipping...")
                
                if valid_questions:
                    st.session_state.quiz_questions = valid_questions
                    st.success(f"✅ Quiz generated successfully! Created {len(valid_questions)} questions.")
                else:
                    st.error("❌ No valid questions could be generated. Please check your text and try again.")
                
            except Exception as e:
                st.error(f"❌ Error generating quiz: {str(e)}")
    
    # Display quiz
    if st.session_state.quiz_questions:
        st.markdown("""
        <div style="
            background: white;
            padding: 2rem;
            border-radius: 15px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
            border: 1px solid rgba(229, 62, 62, 0.1);
            margin-top: 2rem;
        ">
            <div style="display: flex; align-items: center; margin-bottom: 1.5rem;">
                <div style="font-size: 2rem; margin-right: 1rem; background: linear-gradient(135deg, #e53e3e 0%, #c53030 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">📝</div>
                <h3 style="font-family: 'Inter', sans-serif; font-size: 1.5rem; font-weight: 600; color: #2d3748; margin: 0;">Your Quiz</h3>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Reset answers when new quiz is generated
        if 'current_quiz' not in st.session_state:
            st.session_state.current_quiz = None
        
        if st.session_state.current_quiz != st.session_state.quiz_questions:
            st.session_state.user_answers = {}
            st.session_state.current_quiz = st.session_state.quiz_questions
        
        # Display questions with error handling
        for i, question in enumerate(st.session_state.quiz_questions):
            # Check if question has required fields
            if isinstance(question, dict) and 'question' in question:
                st.markdown(f"""
                <div style="
                    background: linear-gradient(135deg, #fff5f5 0%, #ffe8e8 100%);
                    padding: 1.5rem;
                    border-radius: 12px;
                    border: 1px solid rgba(229, 62, 62, 0.1);
                    margin-bottom: 1.5rem;
                ">
                    <h4 style="font-family: 'Inter', sans-serif; color: #2d3748; margin-bottom: 1rem;">
                        Question {i+1}: {question['question']}
                    </h4>
                </div>
                """, unsafe_allow_html=True)
                
                if question.get('type') == 'multiple_choice':
                    answer = st.radio(
                        f"Select your answer for question {i+1}:",
                        question.get('options', ['Option A', 'Option B', 'Option C', 'Option D']),
                        key=f"q{i}",
                        label_visibility="collapsed"
                    )
                    st.session_state.user_answers[i] = answer
                    
                elif question.get('type') == 'true_false':
                    answer = st.radio(
                        f"Select your answer for question {i+1}:",
                        ["True", "False"],
                        key=f"q{i}",
                        label_visibility="collapsed"
                    )
                    st.session_state.user_answers[i] = answer
                else:
                    # Default to multiple choice if type is not specified
                    answer = st.radio(
                        f"Select your answer for question {i+1}:",
                        question.get('options', ['Option A', 'Option B', 'Option C', 'Option D']),
                        key=f"q{i}",
                        label_visibility="collapsed"
                    )
                    st.session_state.user_answers[i] = answer
                
                st.markdown("---")
            else:
                # Handle malformed questions
                st.error(f"Question {i+1} has an invalid format. Skipping...")
                continue
        
        # Submit and grade
        if st.button("📊 Grade Quiz", type="primary", use_container_width=True):
            if len(st.session_state.user_answers) == len(st.session_state.quiz_questions):
                score = quiz_generator.grade_quiz(
                    st.session_state.quiz_questions,
                    st.session_state.user_answers
                )
                st.session_state.quiz_score = score
                
                # Display results
                st.markdown("### 📊 Quiz Results")
                
                # Score visualization
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    fig = go.Figure(go.Indicator(
                        mode="gauge+number+delta",
                        value=score['percentage'],
                        domain={'x': [0, 1], 'y': [0, 1]},
                        title={'text': "Score"},
                        delta={'reference': 80},
                        gauge={
                            'axis': {'range': [None, 100]},
                            'bar': {'color': "darkblue"},
                            'steps': [
                                {'range': [0, 50], 'color': "lightgray"},
                                {'range': [50, 80], 'color': "yellow"},
                                {'range': [80, 100], 'color': "green"}
                            ],
                            'threshold': {
                                'line': {'color': "red", 'width': 4},
                                'thickness': 0.75,
                                'value': 90
                            }
                        }
                    ))
                    fig.update_layout(height=300)
                    st.plotly_chart(fig, use_container_width=True)
                
                # Detailed results
                st.markdown(f"**Correct Answers:** {score['correct']}/{score['total']}")
                st.markdown(f"**Percentage:** {score['percentage']:.1f}%")
                
                # Performance feedback
                if score['percentage'] >= 90:
                    st.success("🎉 Excellent! You have a strong understanding of the material.")
                elif score['percentage'] >= 70:
                    st.info("👍 Good job! You understand most of the concepts.")
                else:
                    st.warning("📚 Keep studying! Review the material and try again.")
                
                # Show correct answers
                with st.expander("📖 View Correct Answers"):
                    for i, question in enumerate(st.session_state.quiz_questions):
                        user_answer = st.session_state.user_answers.get(i, "No answer")
                        correct_answer = question['correct_answer']
                        is_correct = user_answer == correct_answer
                        
                        status = "✅" if is_correct else "❌"
                        st.markdown(f"{status} **Question {i+1}:** {question['question']}")
                        st.markdown(f"   Your answer: {user_answer}")
                        st.markdown(f"   Correct answer: {correct_answer}")
                        if not is_correct:
                            st.markdown(f"   **Explanation:** {question.get('explanation', 'No explanation available')}")
                        st.markdown("---")
            else:
                st.warning("Please answer all questions before grading.")

def show_concept_explainer_page():
    """Display the concept explanation page"""
    
    # Enhanced concept explainer header
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        border-left: 5px solid #22c55e;
        box-shadow: 0 4px 20px rgba(34, 197, 94, 0.1);
    ">
        <h2 style="
            color: #2d3748;
            margin: 0 0 0.5rem 0;
            font-family: 'Inter', sans-serif;
            font-weight: 600;
            font-size: 2rem;
        ">💡 Concept Explainer</h2>
        <p style="
            color: #718096;
            margin: 0;
            font-size: 1.1rem;
            line-height: 1.6;
        ">Ask questions about your study material and get detailed AI-powered explanations</p>
    </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.processed_text:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
            border: 1px solid #ffeaa7;
            border-radius: 15px;
            padding: 2rem;
            text-align: center;
            box-shadow: 0 8px 32px rgba(255, 193, 7, 0.1);
        ">
            <div style="font-size: 3rem; margin-bottom: 1rem;">⚠️</div>
            <h3 style="font-family: 'Inter', sans-serif; color: #856404; margin-bottom: 1rem;">No Study Material Found</h3>
            <p style="color: #856404; margin: 0; font-size: 1.1rem;">
                Please upload a file or paste text in the <strong>Upload & Summarize</strong> section first.
            </p>
        </div>
        """, unsafe_allow_html=True)
        return
    
    # Initialize concept explainer if not already done
    if st.session_state.concept_explainer is None:
        with st.spinner("🤖 Setting up AI-powered concept explainer..."):
            try:
                st.session_state.concept_explainer = ConceptExplainer(st.session_state.processed_text)
                st.success("✅ Concept explainer ready! Ask me anything about your study material.")
            except Exception as e:
                st.error(f"❌ Error setting up concept explainer: {str(e)}")
                return
    
    # Question input
    st.markdown("### 🤔 Ask a Question")
    
    # Pre-defined questions
    st.markdown("**Quick Questions:**")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("What are the main concepts?"):
            st.session_state.current_question = "What are the main concepts discussed in this material?"
    
    with col2:
        if st.button("Explain key terms"):
            st.session_state.current_question = "Can you explain the key terms and definitions mentioned?"
    
    with col3:
        if st.button("Summarize main points"):
            st.session_state.current_question = "What are the main points and takeaways from this material?"
    
    # Custom question input
    question = st.text_input(
        "Or ask your own question:",
        value=st.session_state.get('current_question', ''),
        placeholder="e.g., What is the difference between X and Y?"
    )
    
    if st.button("🔍 Get Explanation", type="primary", use_container_width=True) and question:
        with st.spinner("Generating explanation..."):
            try:
                explanation = st.session_state.concept_explainer.explain_concept(question)
                
                st.markdown("### 💡 Explanation")
                st.markdown(explanation)
                
                # Save to session state for history
                if 'explanation_history' not in st.session_state:
                    st.session_state.explanation_history = []
                
                st.session_state.explanation_history.append({
                    'question': question,
                    'explanation': explanation,
                    'timestamp': datetime.now()
                })
                
            except Exception as e:
                st.error(f"Error generating explanation: {str(e)}")
    
    # Show explanation history
    if 'explanation_history' in st.session_state and st.session_state.explanation_history:
        st.markdown("### 📚 Recent Questions")
        
        for i, item in enumerate(reversed(st.session_state.explanation_history[-5:])):
            with st.expander(f"Q: {item['question'][:50]}..."):
                st.markdown(f"**Question:** {item['question']}")
                st.markdown(f"**Answer:** {item['explanation']}")
                st.caption(f"Asked on {item['timestamp'].strftime('%Y-%m-%d %H:%M')}")

def show_dashboard_page():
    """Display the enhanced progress dashboard page"""
    
    # Enhanced dashboard header
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        border-left: 5px solid #3b82f6;
        box-shadow: 0 4px 20px rgba(59, 130, 246, 0.1);
    ">
        <h2 style="
            color: #2d3748;
            margin: 0 0 0.5rem 0;
            font-family: 'Inter', sans-serif;
            font-weight: 600;
            font-size: 2rem;
        ">📊 Progress Dashboard</h2>
        <p style="
            color: #718096;
            margin: 0;
            font-size: 1.1rem;
            line-height: 1.6;
        ">Track your learning progress and gain insights into your study patterns</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Check if we have any data
    has_data = (st.session_state.processed_text is not None or 
                st.session_state.summary is not None or 
                st.session_state.quiz_questions or 
                st.session_state.quiz_score is not None)
    
    if not has_data:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
            border: 1px solid #dee2e6;
            border-radius: 15px;
            padding: 3rem 2rem;
            text-align: center;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.05);
        ">
            <div style="font-size: 4rem; margin-bottom: 1.5rem;">📈</div>
            <h3 style="font-family: 'Inter', sans-serif; color: #495057; margin-bottom: 1rem; font-size: 1.5rem;">Start Your Learning Journey</h3>
            <p style="color: #6c757d; margin: 0; font-size: 1.1rem; line-height: 1.6;">
                Upload study materials, generate summaries, and take quizzes to see your progress dashboard come to life!
            </p>
        </div>
        """, unsafe_allow_html=True)
        return
    
    # Enhanced dashboard metrics
    st.markdown("""
    <div style="
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
        border: 1px solid rgba(59, 130, 246, 0.1);
        margin-bottom: 2rem;
    ">
        <div style="display: flex; align-items: center; margin-bottom: 1.5rem;">
            <div style="font-size: 2rem; margin-right: 1rem; background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">📊</div>
            <h3 style="font-family: 'Inter', sans-serif; font-size: 1.5rem; font-weight: 600; color: #2d3748; margin: 0;">Learning Metrics</h3>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Enhanced metrics grid
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.session_state.processed_text:
            word_count = len(st.session_state.processed_text.split())
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, #f8f9ff 0%, #e8f2ff 100%);
                padding: 1.5rem;
                border-radius: 12px;
                text-align: center;
                border: 1px solid rgba(102, 126, 234, 0.1);
                box-shadow: 0 4px 15px rgba(102, 126, 234, 0.1);
            ">
                <div style="font-size: 2rem; margin-bottom: 0.5rem;">📚</div>
                <div style="font-size: 2rem; font-weight: 700; color: #667eea; margin-bottom: 0.5rem;">{word_count:,}</div>
                <div style="color: #718096; font-weight: 500;">Words Studied</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="
                background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
                padding: 1.5rem;
                border-radius: 12px;
                text-align: center;
                border: 1px solid #dee2e6;
            ">
                <div style="font-size: 2rem; margin-bottom: 0.5rem;">📚</div>
                <div style="font-size: 2rem; font-weight: 700; color: #6c757d; margin-bottom: 0.5rem;">0</div>
                <div style="color: #6c757d; font-weight: 500;">Words Studied</div>
            </div>
            """, unsafe_allow_html=True)
    
    with col2:
        if st.session_state.summary:
            summary_words = len(st.session_state.summary.split())
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
                padding: 1.5rem;
                border-radius: 12px;
                text-align: center;
                border: 1px solid rgba(59, 130, 246, 0.1);
                box-shadow: 0 4px 15px rgba(59, 130, 246, 0.1);
            ">
                <div style="font-size: 2rem; margin-bottom: 0.5rem;">📝</div>
                <div style="font-size: 2rem; font-weight: 700; color: #3b82f6; margin-bottom: 0.5rem;">{summary_words}</div>
                <div style="color: #718096; font-weight: 500;">Summary Words</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="
                background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
                padding: 1.5rem;
                border-radius: 12px;
                text-align: center;
                border: 1px solid #dee2e6;
            ">
                <div style="font-size: 2rem; margin-bottom: 0.5rem;">📝</div>
                <div style="font-size: 1.2rem; font-weight: 500; color: #6c757d; margin-bottom: 0.5rem;">Not Created</div>
                <div style="color: #6c757d; font-weight: 500;">Summary Length</div>
            </div>
            """, unsafe_allow_html=True)
    
    with col3:
        if st.session_state.quiz_questions:
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, #fff5f5 0%, #ffe8e8 100%);
                padding: 1.5rem;
                border-radius: 12px;
                text-align: center;
                border: 1px solid rgba(229, 62, 62, 0.1);
                box-shadow: 0 4px 15px rgba(229, 62, 62, 0.1);
            ">
                <div style="font-size: 2rem; margin-bottom: 0.5rem;">🎯</div>
                <div style="font-size: 2rem; font-weight: 700; color: #e53e3e; margin-bottom: 0.5rem;">{len(st.session_state.quiz_questions)}</div>
                <div style="color: #718096; font-weight: 500;">Questions Generated</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="
                background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
                padding: 1.5rem;
                border-radius: 12px;
                text-align: center;
                border: 1px solid #dee2e6;
            ">
                <div style="font-size: 2rem; margin-bottom: 0.5rem;">🎯</div>
                <div style="font-size: 2rem; font-weight: 700; color: #6c757d; margin-bottom: 0.5rem;">0</div>
                <div style="color: #6c757d; font-weight: 500;">Questions Generated</div>
            </div>
            """, unsafe_allow_html=True)
    
    with col4:
        if st.session_state.quiz_score:
            score = st.session_state.quiz_score['percentage']
            color = "#22c55e" if score >= 80 else "#f59e0b" if score >= 60 else "#ef4444"
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%);
                padding: 1.5rem;
                border-radius: 12px;
                text-align: center;
                border: 1px solid rgba(34, 197, 94, 0.1);
                box-shadow: 0 4px 15px rgba(34, 197, 94, 0.1);
            ">
                <div style="font-size: 2rem; margin-bottom: 0.5rem;">🏆</div>
                <div style="font-size: 2rem; font-weight: 700; color: {color}; margin-bottom: 0.5rem;">{score:.1f}%</div>
                <div style="color: #718096; font-weight: 500;">Best Score</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="
                background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
                padding: 1.5rem;
                border-radius: 12px;
                text-align: center;
                border: 1px solid #dee2e6;
            ">
                <div style="font-size: 2rem; margin-bottom: 0.5rem;">🏆</div>
                <div style="font-size: 1.2rem; font-weight: 500; color: #6c757d; margin-bottom: 0.5rem;">N/A</div>
                <div style="color: #6c757d; font-weight: 500;">Best Score</div>
            </div>
            """, unsafe_allow_html=True)
    
    # Learning insights
    st.markdown("### 📈 Learning Insights")
    
    if st.session_state.processed_text:
        # Text analysis
        words = st.session_state.processed_text.split()
        unique_words = len(set(words))
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Word frequency analysis
            from collections import Counter
            word_freq = Counter(words)
            top_words = word_freq.most_common(10)
            
            fig = px.bar(
                x=[word for word, freq in top_words],
                y=[freq for word, freq in top_words],
                title="Most Common Words",
                labels={'x': 'Words', 'y': 'Frequency'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Text statistics
            st.markdown("**Text Statistics:**")
            st.markdown(f"- Total words: {len(words)}")
            st.markdown(f"- Unique words: {unique_words}")
            st.markdown(f"- Average word length: {sum(len(word) for word in words) / len(words):.1f}")
            st.markdown(f"- Vocabulary diversity: {unique_words / len(words) * 100:.1f}%")
    
    # Quiz performance over time (if we had multiple quizzes)
    if st.session_state.quiz_score:
        st.markdown("### 🎯 Quiz Performance")
        
        # Create a simple performance chart
        fig = go.Figure()
        fig.add_trace(go.Indicator(
            mode="gauge+number",
            value=st.session_state.quiz_score['percentage'],
            title={'text': "Quiz Performance"},
            gauge={
                'axis': {'range': [None, 100]},
                'bar': {'color': "darkblue"},
                'steps': [
                    {'range': [0, 60], 'color': "lightgray"},
                    {'range': [60, 80], 'color': "yellow"},
                    {'range': [80, 100], 'color': "green"}
                ]
            }
        ))
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)

if __name__ == "__main__":
    main()
