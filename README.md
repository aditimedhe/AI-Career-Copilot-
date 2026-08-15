# 🚀 AI Career Copilot

AI Career Copilot is a Gradio-based web app that uses OpenAI's GPT models to help job seekers analyze their resume, prep for interviews, and craft outreach emails — all in one place.

## ✨ Features

- **📄 Resume Analyzer** — Upload a resume (`.pdf`, `.txt`, or `.md`) and get an instant AI-generated summary, structured data extraction (skills, experience, education), named entity extraction, and domain/seniority classification with tagged skills.
- **🌍 Resume Translator** — Translate your resume summary into another language.
- **✉️ Cold Email Generator** — Generate a tailored cold outreach email for a specific job title and company, with optional tone rewriting (e.g. formal, friendly, persuasive).
- **🎤 Mock Interview** — Chat with an AI interview bot that asks questions based on your resume content.
- **😊 Interview Feedback Analysis** — Paste interview feedback and get an automated sentiment analysis.

## 🛠️ Tech Stack

- [Gradio](https://www.gradio.app/) — web UI
- [OpenAI API](https://platform.openai.com/) (`gpt-4o-mini`) — resume analysis, email generation, interview bot, sentiment analysis
- [pypdf](https://pypi.org/project/pypdf/) — PDF resume parsing
- [python-dotenv](https://pypi.org/project/python-dotenv/) — environment variable management

## 📦 Installation

1. Clone the repo:
   ```bash
   git clone https://github.com/<your-username>/ai-career-copilot.git
   cd ai-career-copilot
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Add your OpenAI API key:
   Create a `.env` file in the project root with:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

## ▶️ Usage

Run the app:
```bash
python app.py
```

Then open the local Gradio URL shown in your terminal (usually `http://127.0.0.1:7860`).

## 📁 Project Structure

```
AI Career Copilot/
├── app.py              # Main Gradio application and UI tabs
├── ai_tasks.py          # OpenAI-powered functions (summarize, extract, classify, translate, etc.)
├── resume_parser.py      # Resume file loading (.pdf, .txt, .md)
├── interview_bot.py      # Mock interview chatbot logic
├── config.py             # OpenAI client setup and model config
├── sample_resume.txt      # Example resume for testing
├── tests/                 # Test suite
└── requirements.txt        # Python dependencies
```

## ⚠️ Notes

- If no `OPENAI_API_KEY` is set, the app falls back to a safe mode without live AI calls.
- Supported resume formats: `.pdf`, `.txt`, `.md`.

## 📄 License

Add your preferred license here (e.g. MIT).
