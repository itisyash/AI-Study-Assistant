# 🤖 AI Study Assistant

A comprehensive AI-powered study assistant that helps students learn more effectively through text summarization, quiz generation, and concept explanation using advanced AI models.

## ✨ Features

### 📚 Text Summarization
- **Multi-format Support**: Upload PDF, DOCX, or TXT files
- **Flexible Summaries**: Choose from short, medium, or long summaries
- **Multiple Styles**: Academic, simple, or bullet-point formats
- **Smart Processing**: Automatic text cleaning and formatting

### 🎯 Quiz Generation
- **Multiple Question Types**: Multiple choice, true/false, or mixed
- **Difficulty Levels**: Easy, medium, or hard questions
- **Interactive Grading**: Automatic scoring with detailed feedback
- **Performance Tracking**: Visual score displays and progress metrics

### 💡 Concept Explanation (RAG)
- **Retrieval-Augmented Generation**: Grounded answers based on your study material
- **Smart Context Retrieval**: Finds most relevant information for your questions
- **Concept Mapping**: Visualize relationships between concepts
- **Key Term Extraction**: Identify important terms and definitions

### 📊 Progress Dashboard
- **Learning Analytics**: Track your study progress and performance
- **Text Statistics**: Word count, vocabulary diversity, and more
- **Quiz Performance**: Visual score tracking and improvement metrics
- **Study Insights**: Identify patterns in your learning

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd AI-Study-Assistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key**
   - Get an API key from [OpenAI](https://platform.openai.com/api-keys)
   - Add it to the sidebar when running the app

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   - Navigate to `http://localhost:8501`
   - Start using your AI Study Assistant!

## 📖 How to Use

### 1. Upload & Summarize
1. Upload your study material (PDF, DOCX, or TXT)
2. Or paste text directly into the text area
3. Choose summary length and style
4. Generate your AI-powered summary
5. Download the summary for offline use

### 2. Generate Quiz
1. Use your uploaded text or generated summary
2. Configure quiz settings (number of questions, type, difficulty)
3. Generate interactive quiz questions
4. Answer the questions and get instant feedback
5. Review correct answers and explanations

### 3. Concept Explainer
1. Ask questions about your study material
2. Get detailed explanations using RAG technology
3. Explore concept relationships and key terms
4. Build understanding through interactive Q&A

### 4. Track Progress
1. Monitor your learning metrics
2. View quiz performance over time
3. Analyze text complexity and vocabulary
4. Identify areas for improvement

## 🛠️ Technology Stack

- **Frontend**: Streamlit (Python web framework)
- **AI Models**: OpenAI GPT-3.5/GPT-4
- **Text Processing**: PyPDF2, python-docx, sentence-transformers
- **Vector Search**: FAISS, scikit-learn
- **Data Visualization**: Plotly
- **UI Components**: streamlit-option-menu

## 🔧 Configuration

### API Keys
- **OpenAI API Key**: Required for AI features
  - Set in the sidebar when running the app
  - Or set as environment variable: `export OPENAI_API_KEY="your-key"`

### Model Selection
- Choose between GPT-3.5-turbo (faster, cheaper) or GPT-4 (more accurate)
- Configure in the sidebar settings

### Customization
- Adjust chunk sizes for RAG in `src/concept_explainer.py`
- Modify quiz generation parameters in `src/quiz_generator.py`
- Customize summary styles in `src/summarizer.py`

## 📁 Project Structure

```
AI-Study-Assistant/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── src/                  # Source code modules
│   ├── __init__.py
│   ├── utils.py          # Utility functions and UI helpers
│   ├── text_processor.py # File processing and text extraction
│   ├── summarizer.py     # AI-powered text summarization
│   ├── quiz_generator.py # Quiz generation and grading
│   └── concept_explainer.py # RAG-based concept explanation
└── sample_texts/         # Sample study materials for testing
    └── sample_article.txt
```

## 🎯 Use Cases

### For Students
- **Exam Preparation**: Generate quizzes from lecture notes
- **Research Papers**: Summarize complex academic texts
- **Study Groups**: Create study guides and concept maps
- **Self-Assessment**: Test understanding with interactive quizzes

### For Educators
- **Content Creation**: Generate quiz questions from course materials
- **Student Support**: Provide AI-powered tutoring assistance
- **Assessment Tools**: Create diverse question types automatically
- **Learning Analytics**: Track student progress and engagement

### For Researchers
- **Literature Review**: Summarize research papers efficiently
- **Knowledge Discovery**: Explore relationships between concepts
- **Document Analysis**: Extract key insights from large texts
- **Research Planning**: Organize and structure research materials

## 🔒 Privacy & Security

- **Local Processing**: Text processing happens locally
- **API Security**: OpenAI API calls are secure and encrypted
- **No Data Storage**: Your study materials are not stored permanently
- **Session-Based**: All data is cleared when you close the app

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Commit your changes**: `git commit -m 'Add amazing feature'`
4. **Push to the branch**: `git push origin feature/amazing-feature`
5. **Open a Pull Request**

### Areas for Improvement
- Add support for more file formats (EPUB, HTML)
- Implement spaced repetition algorithms
- Add collaborative study features
- Integrate with learning management systems
- Support for multiple languages

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenAI for providing the GPT models
- Streamlit for the amazing web framework
- The open-source community for the supporting libraries
- All contributors and users of this project

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/your-repo/issues) page
2. Create a new issue with detailed information
3. Include error messages and steps to reproduce

---

**Happy Learning! 🎓**

*Transform your study habits with AI-powered assistance.*
