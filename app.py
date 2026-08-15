"""
app.py
-------

AI Career Copilot
Main Gradio Application
"""

import json
import gradio as gr

from resume_parser import load_resume

from ai_tasks import (
    summarize_resume,
    extract_structured_data,
    extract_entities,
    classify_domain_and_level,
    tag_skills,
    translate_text,
    generate_cold_email,
    rewrite_email,
    analyze_feedback_sentiment,
)

from interview_bot import make_interview_bot


# ==========================================================
# Global Application State
# ==========================================================

STATE = {
    "resume_text": "",
    "resume_summary": "",
    "structured_data": {},
    "entities": {},
    "classification": {},
    "skill_tags": [],
    "bot": None,
}


# ==========================================================
# Resume Analyzer
# ==========================================================

def analyze_resume(file):

    if file is None:

        return (
            "Please upload a resume.",
            "",
            "",
            "",
        )

    try:

        resume_text = load_resume(file.name)

        STATE["resume_text"] = resume_text

        summary = summarize_resume(resume_text)

        structured = extract_structured_data(resume_text)

        entities = extract_entities(resume_text)

        classification = classify_domain_and_level(
            resume_text
        )

        tags = tag_skills(resume_text)

        STATE["resume_summary"] = summary
        STATE["structured_data"] = structured
        STATE["entities"] = entities
        STATE["classification"] = classification
        STATE["skill_tags"] = tags

        structured_output = json.dumps(
            structured,
            indent=4,
        )

        entity_output = json.dumps(
            entities,
            indent=4,
        )

        class_output = (
            f"Domain : {classification.get('domain')}\n\n"
            f"Level : {classification.get('seniority')}\n\n"
            f"Skills : {', '.join(tags)}"
        )

        return (
            summary,
            structured_output,
            entity_output,
            class_output,
        )

    except Exception as e:

        return (
            f"Error:\n{str(e)}",
            "",
            "",
            "",
        )


# ==========================================================
# Resume Translation
# ==========================================================

def translate_resume(language):

    if not STATE["resume_summary"]:

        return "Please analyze a resume first."

    try:

        translated = translate_text(
            STATE["resume_summary"],
            language,
        )

        return translated

    except Exception as e:

        return str(e)


# ==========================================================
# Cold Email Generator
# ==========================================================

def generate_email(
    job_title,
    company,
    tone,
):

    if not STATE["resume_summary"]:

        return "Please analyze a resume first."

    try:

        email = generate_cold_email(
            STATE["resume_summary"],
            job_title,
            company,
        )

        if tone.strip().lower() != "default":

            email = rewrite_email(
                email,
                tone,
            )

        return email

    except Exception as e:

        return str(e)


# ==========================================================
# Start Interview
# ==========================================================

def start_interview():

    if not STATE["resume_text"]:

        return (
            [],
            "Please analyze a resume first.",
        )

    STATE["bot"] = make_interview_bot(
        STATE["resume_text"]
    )

    return (
        [],
        "Interview Started Successfully!",
    )


# ==========================================================
# Chat Function
# ==========================================================

def interview_chat(
    message,
    history,
):

    if STATE["bot"] is None:

        history.append(
            (
                message,
                "Click 'Start Interview' first.",
            )
        )

        return history, ""

    try:

        answer = STATE["bot"].ask(message)

        history.append(
            (
                message,
                answer,
            )
        )

        return history, ""

    except Exception as e:

        history.append(
            (
                message,
                str(e),
            )
        )

        return history, ""


# ==========================================================
# Feedback Sentiment
# ==========================================================

def sentiment_analysis(feedback):

    if not feedback.strip():

        return "Please paste interview feedback."

    try:

        result = analyze_feedback_sentiment(
            feedback
        )

        sentiment = result.get(
            "sentiment",
            "Unknown",
        )

        reason = result.get(
            "reason",
            "",
        )

        return (
            f"Sentiment : {sentiment}\n\n"
            f"Reason : {reason}"
        )

    except Exception as e:

        return str(e)


# ==========================================================
# Build Gradio Interface
# ==========================================================

with gr.Blocks(
    title="AI Career Copilot"
) as demo:

    gr.Markdown(
        """
# 🚀 AI Career Copilot

### Upload Resume • Analyze • Translate • Generate Emails • Mock Interview • Sentiment Analysis
"""
    )

    # ======================================================
    # TAB 1
    # ======================================================

    with gr.Tab("📄 Resume Analyzer"):

        resume_file = gr.File(
            label="Upload Resume (.pdf /.txt)"
        )

        analyze_button = gr.Button(
            "Analyze Resume"
        )

        summary_box = gr.Textbox(
            label="Professional Summary",
            lines=6,
        )

        structured_box = gr.Textbox(
            label="Structured JSON",
            lines=15,
        )

        entity_box = gr.Textbox(
            label="Named Entities",
            lines=10,
        )

        classify_box = gr.Textbox(
            label="Classification",
            lines=6,
        )
    analyze_button.click(
        fn=analyze_resume,
        inputs=resume_file,
        outputs=[
            summary_box,
            structured_box,
            entity_box,
            classify_box,
        ],
    )

    # ======================================================
    # TAB 2
    # ======================================================

    with gr.Tab("🌍 Resume Translator"):

        gr.Markdown(
            "Translate the AI-generated resume summary into another language."
        )

        language_box = gr.Dropdown(
            choices=[
                "Hindi",
                "Marathi",
                "English",
                "French",
                "German",
                "Spanish",
                "Japanese",
                "Chinese",
            ],
            value="Hindi",
            label="Target Language",
        )

        translate_button = gr.Button(
            "Translate Resume Summary"
        )

        translation_output = gr.Textbox(
            label="Translated Summary",
            lines=12,
        )

        translate_button.click(
            fn=translate_resume,
            inputs=language_box,
            outputs=translation_output,
        )

    # ======================================================
    # TAB 3
    # ======================================================

    with gr.Tab("✉️ Cold Email Generator"):

        gr.Markdown(
            "Generate a professional cold email using your resume."
        )

        job_title_box = gr.Textbox(
            label="Job Title",
            placeholder="AI Engineer",
        )

        company_box = gr.Textbox(
            label="Company",
            placeholder="Google",
        )

        tone_box = gr.Dropdown(
            choices=[
                "default",
                "more professional",
                "friendly",
                "formal",
                "confident",
                "enthusiastic",
            ],
            value="default",
            label="Rewrite Tone",
        )

        email_button = gr.Button(
            "Generate Email"
        )

        email_output = gr.Textbox(
            label="Generated Email",
            lines=15,
        )

        email_button.click(
            fn=generate_email,
            inputs=[
                job_title_box,
                company_box,
                tone_box,
            ],
            outputs=email_output,
        )

    # ======================================================
    # TAB 4
    # ======================================================

    with gr.Tab("🎤 Mock Interview"):

        gr.Markdown(
            "Practice interview questions based on your uploaded resume."
        )

        start_button = gr.Button(
            "Start Interview"
        )

        interview_status = gr.Textbox(
            label="Status",
        )

        chatbot = gr.Chatbot(
            label="Interview Chat",
            height=450,
        )

        user_message = gr.Textbox(
            placeholder="Ask an interview question...",
            label="Question",
        )

        clear_chat = gr.Button(
            "Clear Chat"
        )

        start_button.click(
            fn=start_interview,
            outputs=[
                chatbot,
                interview_status,
            ],
        )

        user_message.submit(
            fn=interview_chat,
            inputs=[
                user_message,
                chatbot,
            ],
            outputs=[
                chatbot,
                user_message,
            ],
        )

        clear_chat.click(
            lambda: ([], ""),
            outputs=[
                chatbot,
                user_message,
            ],
        )
            # ======================================================
    # TAB 5 - Interview Feedback Sentiment Analysis
    # ======================================================

    with gr.Tab("😊 Interview Feedback Analysis"):

        gr.Markdown(
            "Paste interview feedback and let AI analyze the sentiment."
        )

        feedback_input = gr.Textbox(
            label="Interview Feedback",
            lines=10,
            placeholder="Paste interview feedback here...",
        )

        sentiment_button = gr.Button(
            "Analyze Feedback"
        )

        sentiment_output = gr.Textbox(
            label="Sentiment Analysis",
            lines=8,
        )

        sentiment_button.click(
            fn=sentiment_analysis,
            inputs=feedback_input,
            outputs=sentiment_output,
        )

    # ======================================================
    # Footer
    # ======================================================

    gr.Markdown(
        """
---

# 🚀 AI Career Copilot

### Features Included

✅ Resume Summarization

✅ Structured Resume Extraction

✅ Named Entity Recognition (NER)

✅ Resume Classification

✅ Skill Tag Generation

✅ Resume Translation

✅ Cold Email Generator

✅ Email Tone Rewriter

✅ AI Mock Interview Chatbot

✅ Interview Feedback Sentiment Analysis

---

Developed using:

- Python
- OpenAI API
- Gradio
- PyPDF
"""
    )


# ==========================================================
# Launch Application
# ==========================================================

if __name__ == "__main__":

    demo.launch(
        share=True,
        debug=True,
    )