import streamlit as st
import os

def setup_page_config():
    """Setup Streamlit page configuration"""
    st.set_page_config(
        page_title="AI Study Assistant",
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Enhanced global CSS for modern styling
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    /* Global Styles */
    .stApp {
        font-family: 'Inter', sans-serif;
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
    }
    
    /* Enhanced Button Styles */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.75rem 1.5rem !important;
        font-weight: 600 !important;
        font-family: 'Inter', sans-serif !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.2) !important;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #5a6fd8 0%, #6a4190 100%) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3) !important;
    }
    
    /* Enhanced Input Styles */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > select {
        border-radius: 10px !important;
        border: 2px solid rgba(102, 126, 234, 0.1) !important;
        transition: all 0.3s ease !important;
        font-family: 'Inter', sans-serif !important;
    }
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus,
    .stSelectbox > div > div > select:focus {
        border-color: #667eea !important;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1) !important;
    }
    
    /* Enhanced File Uploader */
    .stFileUploader > div {
        border: 2px dashed rgba(102, 126, 234, 0.3) !important;
        border-radius: 15px !important;
        background: rgba(102, 126, 234, 0.05) !important;
        transition: all 0.3s ease !important;
    }
    
    .stFileUploader > div:hover {
        border-color: #667eea !important;
        background: rgba(102, 126, 234, 0.1) !important;
    }
    
    /* Enhanced Slider */
    .stSlider > div > div > div > div {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    }
    
    /* Enhanced Metrics */
    .metric-container {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
        border: 1px solid rgba(102, 126, 234, 0.1);
        transition: transform 0.3s ease;
    }
    
    .metric-container:hover {
        transform: translateY(-2px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.12);
    }
    
    /* Enhanced Success/Error Messages */
    .stSuccess {
        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%) !important;
        border: 1px solid #c3e6cb !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 15px rgba(40, 167, 69, 0.1) !important;
    }
    
    .stError {
        background: linear-gradient(135deg, #f8d7da 0%, #f5c6cb 100%) !important;
        border: 1px solid #f5c6cb !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 15px rgba(220, 53, 69, 0.1) !important;
    }
    
    .stWarning {
        background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%) !important;
        border: 1px solid #ffeaa7 !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 15px rgba(255, 193, 7, 0.1) !important;
    }
    
    /* Enhanced Progress Bars */
    .stProgress > div > div > div > div {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        border-radius: 10px !important;
    }
    
    /* Smooth Animations */
    * {
        transition: all 0.3s ease;
    }
    
    /* Enhanced Spinner */
    .stSpinner {
        border: 4px solid rgba(102, 126, 234, 0.1) !important;
        border-top: 4px solid #667eea !important;
        border-radius: 50% !important;
        width: 40px !important;
        height: 40px !important;
        animation: spin 1s linear infinite !important;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .main-header h1 {
            font-size: 2rem !important;
        }
        
        .metric-container {
            margin-bottom: 1rem;
        }
        
        .stButton > button {
            width: 100% !important;
            margin-bottom: 0.5rem;
        }
    }
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #5a6fd8 0%, #6a4190 100%);
    }
    
    /* Enhanced Expander */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #f8f9ff 0%, #e8f2ff 100%) !important;
        border-radius: 10px !important;
        border: 1px solid rgba(102, 126, 234, 0.1) !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 600 !important;
    }
    
    .streamlit-expanderContent {
        background: white !important;
        border-radius: 0 0 10px 10px !important;
        border: 1px solid rgba(102, 126, 234, 0.1) !important;
        border-top: none !important;
    }
    </style>
    """, unsafe_allow_html=True)

def create_sidebar():
    """Create the enhanced sidebar with app information and settings"""
    with st.sidebar:
        # Enhanced sidebar header
        st.markdown("""
        <style>
        .sidebar-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 2rem 1rem;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 2rem;
            box-shadow: 0 8px 32px rgba(102, 126, 234, 0.2);
            position: relative;
            overflow: hidden;
        }
        
        .sidebar-header::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grain" width="100" height="100" patternUnits="userSpaceOnUse"><circle cx="50" cy="50" r="1" fill="white" opacity="0.1"/></pattern></defs><rect width="100" height="100" fill="url(%23grain)"/></svg>');
            opacity: 0.3;
        }
        
        .sidebar-title {
            font-family: 'Inter', sans-serif;
            color: white;
            font-size: 1.5rem;
            font-weight: 700;
            margin: 0 0 0.5rem 0;
            text-shadow: 0 2px 4px rgba(0,0,0,0.1);
            position: relative;
            z-index: 2;
        }
        
        .sidebar-subtitle {
            color: rgba(255, 255, 255, 0.9);
            font-size: 0.9rem;
            margin: 0;
            position: relative;
            z-index: 2;
        }
        
        .feature-card {
            background: linear-gradient(135deg, #f8f9ff 0%, #e8f2ff 100%);
            border: 1px solid rgba(102, 126, 234, 0.1);
            border-radius: 12px;
            padding: 1rem;
            margin-bottom: 1rem;
            transition: transform 0.3s ease;
        }
        
        .feature-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.15);
        }
        
        .feature-title {
            font-family: 'Inter', sans-serif;
            font-weight: 600;
            color: #2d3748;
            margin-bottom: 0.5rem;
            font-size: 1rem;
        }
        
        .feature-description {
            color: #718096;
            font-size: 0.85rem;
            line-height: 1.4;
            margin: 0;
        }
        
        .settings-card {
            background: white;
            border: 1px solid rgba(102, 126, 234, 0.1);
            border-radius: 12px;
            padding: 1.5rem;
            margin-bottom: 1.5rem;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
        }
        
        .settings-title {
            font-family: 'Inter', sans-serif;
            font-weight: 600;
            color: #2d3748;
            margin-bottom: 1rem;
            font-size: 1.1rem;
            display: flex;
            align-items: center;
        }
        
        .settings-icon {
            margin-right: 0.5rem;
            font-size: 1.2rem;
        }
        
        .about-card {
            background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
            border: 1px solid rgba(59, 130, 246, 0.1);
            border-radius: 12px;
            padding: 1.5rem;
            margin-bottom: 1.5rem;
        }
        
        .quick-actions {
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
        }
        
        .action-button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 10px;
            padding: 0.75rem 1rem;
            font-weight: 500;
            transition: all 0.3s ease;
            cursor: pointer;
            text-align: center;
            text-decoration: none;
            display: block;
        }
        
        .action-button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
        }
        </style>
        
        <div class="sidebar-header">
            <h2 class="sidebar-title">🤖 AI Study Assistant</h2>
            <p class="sidebar-subtitle">Your AI-powered learning companion</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Enhanced features section
        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">📚 Text Summarization</div>
            <div class="feature-description">Condense long texts into concise summaries</div>
        </div>
        <div class="feature-card">
            <div class="feature-title">🎯 Quiz Generation</div>
            <div class="feature-description">Create interactive quizzes from your material</div>
        </div>
        <div class="feature-card">
            <div class="feature-title">💡 Concept Explanation</div>
            <div class="feature-description">Get detailed explanations of concepts</div>
        </div>
        <div class="feature-card">
            <div class="feature-title">📊 Progress Tracking</div>
            <div class="feature-description">Monitor your learning progress</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Enhanced settings section
        st.markdown("""
        <div class="settings-card">
            <div class="settings-title">
                <span class="settings-icon">⚙️</span>
                Settings
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # API Key configuration
        api_key = st.text_input(
            "Google API Key",
            type="password",
            help="Enter your Google API key to use the AI features",
            placeholder="AIza..."
        )
        
        if api_key:
            os.environ["GOOGLE_API_KEY"] = api_key
            st.success("✅ API key configured")
        else:
            st.warning("⚠️ API key required for AI features")
        
        # Model selection
        model_choice = st.selectbox(
            "AI Model",
            ["gemini-1.5-flash", "gemini-1.5-pro", "gemini-1.0-pro"],
            help="Choose the AI model for processing"
        )
        
        if model_choice:
            st.session_state.selected_model = model_choice
        
        # Enhanced about section
        st.markdown("""
        <div class="about-card">
            <div class="settings-title">
                <span class="settings-icon">ℹ️</span>
                About
            </div>
            <div style="color: #718096; font-size: 0.9rem; line-height: 1.5;">
                <strong>Version:</strong> 2.0.0<br>
                <strong>Built with:</strong> Streamlit, OpenAI, LangChain<br>
                <strong>Features:</strong> Text processing, AI summarization, quiz generation, concept explanation
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Enhanced quick actions
        st.markdown("""
        <div class="settings-card">
            <div class="settings-title">
                <span class="settings-icon">🚀</span>
                Quick Actions
            </div>
            <div class="quick-actions">
        """, unsafe_allow_html=True)
        
        if st.button("🔄 Reset Session", use_container_width=True):
            st.session_state.clear()
            st.rerun()
        
        if st.button("📖 View Help", use_container_width=True):
            st.info("""
            **How to use:**
            1. Upload or paste your study material
            2. Generate summaries to understand key points
            3. Create quizzes to test your knowledge
            4. Ask questions for detailed explanations
            5. Track your progress in the dashboard
            """)
        
        st.markdown("</div></div>", unsafe_allow_html=True)

def display_file_info(file):
    """Display information about uploaded file"""
    file_size = len(file.getvalue()) / 1024  # KB
    file_type = file.type
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("File Size", f"{file_size:.1f} KB")
    
    with col2:
        st.metric("File Type", file_type)
    
    with col3:
        st.metric("File Name", file.name)
    
    return file_size, file_type

def create_progress_bar(current, total, label="Progress"):
    """Create a custom progress bar"""
    progress = current / total if total > 0 else 0
    
    st.markdown(f"**{label}:** {current}/{total}")
    st.progress(progress)
    
    return progress

def display_metrics(metrics_dict):
    """Display metrics in a nice format"""
    cols = st.columns(len(metrics_dict))
    
    for i, (label, value) in enumerate(metrics_dict.items()):
        with cols[i]:
            st.metric(label, value)
