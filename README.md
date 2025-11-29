# 🏢 HR Assistant — Corporate IT

An intelligent HR chatbot that answers policy questions and manages leave requests using Groq API for fast responses and Ollama for local embeddings.

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-121212?style=for-the-badge&logo=chainlink&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-F55036?style=for-the-badge&logo=groq&logoColor=white)

## ✨ Features

- **📋 Policy Q&A**: Ask questions about company policies and get instant answers from the HR manual
- **🗓️ Leave Management**: Check leave balance and apply for different types of leave
- **💬 Chat Interface**: Modern, intuitive chat-based UI
- **⚡ Fast Responses**: Uses Groq API for lightning-fast (~1-2 sec) LLM responses
- **🔒 Local Embeddings**: Document embeddings stored locally using Ollama

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Frontend | Streamlit |
| LLM | Groq API (llama-3.1-8b-instant) |
| Embeddings | Ollama (nomic-embed-text) |
| Vector Store | ChromaDB |
| Framework | LangChain |
| PDF Processing | pypdf |

## 📁 Project Structure

```
hr-assistant/
├── app.py                 # Streamlit web application
├── requirements.txt       # Python dependencies
├── .env                   # Environment configuration
├── README.md              # This file
├── agent/
│   ├── classifier.py      # Intent classification
│   ├── policy_agent.py    # RAG-based policy Q&A
│   ├── workflow_agent.py  # Leave request handling
│   └── leave_rules.py     # Leave balance management
├── data/
│   └── Corporate_IT_HR_Manual.pdf  # HR policy document
└── vectorstore/
    └── hr/                # ChromaDB vector storage
```

## 🚀 Quick Start

### Prerequisites

1. **Python 3.9+** installed
2. **Ollama** installed and running (for embeddings)
3. **Groq API Key** (free) from https://console.groq.com

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Pankajkumar510/hr-assistant.git
   cd hr-assistant
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # or
   source .venv/bin/activate  # Linux/Mac
   ```

3. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Ollama** (for embeddings)
   - Download from: https://ollama.com/download
   - Or use winget: `winget install Ollama.Ollama`

5. **Pull embedding model**
   ```bash
   ollama pull nomic-embed-text
   ```

6. **Configure environment**
   - Create a `.env` file with your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

7. **Add your HR policy PDF**
   - Place your PDF file in the `data/` folder
   - Name it `Corporate_IT_HR_Manual.pdf` (or update the path in `app.py`)

8. **Run the application**
   ```bash
   streamlit run app.py
   ```

9. **Open in browser**
   - Navigate to: http://localhost:8501

## 💡 Usage Examples

### Policy Questions
- "What is the leave policy?"
- "What are the working hours?"
- "What is the dress code?"
- "What is the overtime policy?"

### Leave Management
- "What is my leave balance?"
- "Apply leave from 2025-12-01 to 2025-12-03"
- "I need sick leave from 2025-12-10 to 2025-12-12"
- "Apply privilege leave for next week"

## ⚙️ Configuration

### Using Different LLM Models

To use a different Groq model, update `agent/policy_agent.py`:

```python
# Available Groq models (all free):
llm = ChatGroq(model="llama-3.1-8b-instant")  # Fast, recommended
llm = ChatGroq(model="llama-3.1-70b-versatile")  # More capable
llm = ChatGroq(model="mixtral-8x7b-32768")  # Good for long context
```

### Switching to Local Ollama (No API needed)

If you prefer fully local operation, update `agent/policy_agent.py`:

```python
from langchain_ollama import ChatOllama
llm = ChatOllama(model="tinyllama")  # or llama3.2, mistral
```

## 📊 Leave Types Supported

| Leave Type | Code | Default Balance |
|------------|------|-----------------|
| Casual Leave | CL | 12 days |
| Sick Leave | SL | 10 days |
| Privilege Leave | PL | 15 days |

## 🔧 Troubleshooting

### "Policy document not available"
- Ensure the PDF file exists in `data/` folder
- Check that the filename matches in `app.py`

### Groq API errors
- Verify your `GROQ_API_KEY` is set correctly in `.env`
- Check your API quota at https://console.groq.com

### ChromaDB errors
- Delete `vectorstore/hr` folder and restart the app to rebuild

### Ollama connection errors (for embeddings)
- Verify Ollama is running: `ollama list`
- Start Ollama service: `ollama serve`

## 📝 License

This project is for educational and demonstration purposes.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

<p align="center">
  Built with ❤️ using Streamlit & Ollama
</p>
