
# ✦ WriteGenius AI
### Intelligent AI Writing Assistant

WriteGenius AI is a modern AI-powered writing application developed using Python, Streamlit and Google's Gemini API.

It helps users create professional blogs, emails, programming explanations and social media content.

## 🚀 Features

- AI Blog Writer
- Professional Email Drafter
- Code Explainer
- Social Media Content Generator
- Five AI Personas
- Temperature and Creativity Controls
- Multiple Output Formats
- Generated Content Downloads
- Generation History
- Interactive Dashboard

## 📚 Assignment Tasks

1. 20 Optimized Prompts
2. BPE, WordPiece and SentencePiece Comparison
3. Five AI Persona Templates
4. LLM Problem-Solving Demonstration

## 🛠 Technologies

- Python
- Streamlit
- Google Gemini API
- Hugging Face Transformers
- SentencePiece
- Pandas

## 📂 Project Structure

```text
GenAI-Week1/
│
├── assignment/
│   ├── optimized_prompts.py
│   ├── tokenizer_comparison.py
│   ├── persona_templates.py
│   └── reasoning_demo.py
│
├── mini_project/
│   ├── app.py
│   ├── prompts.py
│   └── requirements.txt
│
├── README.md
└── .gitignore
```

## ⚙ Installation

### Step 1: Create Virtual Environment

```bash
py -m venv .venv
```

### Step 2: Activate Environment

Windows:

```powershell
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r mini_project/requirements.txt
```

### Step 4: Configure Gemini API

Get an API key from:

https://aistudio.google.com/app/apikey

Set the key in PowerShell:

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

### Step 5: Run Application

```bash
streamlit run mini_project/app.py
```

## 🧪 Run Assignment Programs

```bash
python assignment/optimized_prompts.py

python assignment/persona_templates.py

python assignment/tokenizer_comparison.py

python assignment/reasoning_demo.py
```

## ⚠ Responsible AI

AI-generated content should be checked for factual accuracy before use.

API keys must never be uploaded to public repositories.

## 👩‍💻 Project Information

Project: WriteGenius AI

Program: GenAI Foundations & Prompt Engineering

Project Type: Week 1 Mini Project
