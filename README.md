# 🏢 HR Assistant — Corporate IT

An intelligent HR chatbot that answers policy questions and manages leave requests using local LLMs powered by Ollama.

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-121212?style=for-the-badge&logo=chainlink&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white)

## ✨ Features

- **📋 Policy Q&A**: Ask questions about company policies and get instant answers from the HR manual
- **🗓️ Leave Management**: Check leave balance and apply for different types of leave
- **💬 Chat Interface**: Modern, intuitive chat-based UI
- **🔒 Privacy-First**: Runs entirely locally using Ollama - no data sent to external APIs
- **⚡ Fast Setup**: Simple installation with minimal configuration

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Frontend | Streamlit |
| LLM | Ollama (tinyllama) |
| Embeddings | nomic-embed-text |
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
2. **Ollama** installed and running

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd hr-assistant
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Ollama** (if not already installed)
   - Download from: https://ollama.com/download
   - Or use winget: `winget install Ollama.Ollama`

4. **Pull required Ollama models**
   ```bash
   ollama pull tinyllama
   ollama pull nomic-embed-text
   ```

5. **Add your HR policy PDF**
   - Place your PDF file in the `data/` folder
   - Name it `Corporate_IT_HR_Manual.pdf` (or update the path in `app.py`)

6. **Run the application**
   ```bash
   streamlit run app.py
   ```

7. **Open in browser**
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

### Using Different Models

To use a different Ollama model, update `agent/policy_agent.py`:

```python
# Change the model name
self.llm = ChatOllama(model="llama3.2")  # or any other model
self.embeddings = OllamaEmbeddings(model="nomic-embed-text")
```

### Recommended Models by Hardware

| VRAM | Recommended Model |
|------|-------------------|
| 2GB | tinyllama |
| 4GB | llama3.2, phi3 |
| 8GB+ | llama3.1, mistral |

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

### Slow responses
- Use `tinyllama` for faster responses on low-end hardware
- Ensure Ollama is running: `ollama serve`

### ChromaDB errors
- Delete `vectorstore/hr` folder and restart the app to rebuild

### Ollama connection errors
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
