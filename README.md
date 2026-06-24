# 🧠 Resume Analyzer

> An AI-powered resume analysis tool built with Streamlit, PyMuPDF, and Ollama — runs entirely on your local machine with no API costs.

---

## ✨ Features

- ✅ **PDF, TXT, and Markdown Resume Support**
- ✅ **Local AI Processing** — No API costs, no cloud, no data leaks
- ✅ **Recruiter-Style Candidate Evaluation**
- ✅ **Signal Score (1–10)**
- ✅ **Skills Extraction**
- ✅ **Achievement Detection**
- ✅ **Red Flag Identification**
- ✅ **Education Analysis**
- ✅ **Interactive Resume Q&A Chat**
- ✅ **Beautiful Modern Dark UI**

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.10+ | Core language |
| Streamlit | Web UI |
| Ollama | Local LLM runtime |
| Llama 3 | AI model for analysis |
| PyMuPDF (fitz) | PDF text extraction |
| Requests | HTTP communication with Ollama |

---

## 📁 Project Structure

```
resume-analyzer/
│
├── resume_analyzer.py   # Main application
├── requirements.txt     # Python dependencies
└── README.md            # This file
```

---

## ⚙️ Prerequisites

### 1. Python 3.10+

Download from [python.org](https://www.python.org/downloads/) and verify:

```bash
python --version
```

### 2. Ollama

Download from [ollama.com](https://ollama.com) and verify:

```bash
ollama --version
```

### 3. Llama 3 Model

```bash
ollama pull llama3
```

Verify it's installed:

```bash
ollama list
# Expected output:
# NAME
# llama3
```

---

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/resume-analyzer.git
cd resume-analyzer
```

### Create a Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install streamlit pymupdf requests
```

**requirements.txt:**
```
streamlit
pymupdf
requests
```

---

## ▶️ Running the App

### Step 1 — Start Ollama

```bash
ollama serve
```

You should see:
```
Listening on 127.0.0.1:11434
```

### Step 2 — Launch the App

```bash
streamlit run resume_analyzer.py
```

Open in your browser:
```
http://localhost:8501
```

---

## 📖 Usage

1. **Upload a resume** — supported formats: `.pdf`, `.txt`, `.md`
2. **Enter a target job title** *(optional)* — e.g. `Senior Python Developer`, `Data Scientist`
3. **Click "Analyze Resume"**
4. **Review the full report:**
   - Candidate Name & Current Role
   - Years of Experience
   - Skills & Achievements
   - Red Flags
   - Education Summary
   - Signal Score (1–10)
   - Honest Recruiter Assessment
5. **Use the built-in Q&A chat** to ask follow-up questions:
   - *"Is this candidate worth interviewing?"*
   - *"What skills are missing for this role?"*
   - *"Any signs of exaggeration?"*

---

## 🔧 Configuration

### Ollama Endpoint

By default, the app connects to:

```python
OLLAMA_BASE = "http://localhost:11434"
```

To use Ollama on another machine on your network:

```python
OLLAMA_BASE = "http://192.168.1.50:11434"
```

### Supported Models

Tested with Llama 3. Other compatible models:

```bash
ollama pull mistral
ollama pull phi3
ollama pull gemma3
```

You can select the model directly from the sidebar inside the app.

---

## 🐛 Troubleshooting

### `No module named 'fitz'`

```bash
pip uninstall fitz
pip install pymupdf
pip show pymupdf  # Verify
```

### Ollama Not Responding

Make sure Ollama is running:

```bash
ollama serve
```

Test the connection:

```bash
curl http://localhost:11434/api/tags
```

### Model Not Found

```bash
ollama pull llama3
ollama list  # Confirm it's there
```

### Slow Responses

Performance depends on available hardware. For best results:

- 16 GB+ RAM recommended
- GPU acceleration supported but not required

---

## 🔒 Privacy

This application runs **100% locally**. Your resume data is never sent to any external server.

- No OpenAI or cloud API calls
- No data logging or storage
- All analysis happens through your local Ollama instance

---

## 👤 Author

**Muhammad Hamza Rashid**  
BS Artificial Intelligence  
Resume Analyzer using Streamlit + Ollama + Llama 3

---

## 📄 License

MIT License — free to use, modify, and distribute. 🚀
