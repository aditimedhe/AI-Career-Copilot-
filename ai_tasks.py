"""
ai_tasks.py
-----------

This file contains all the AI-related functions used in the
AI Career Copilot project.

Features:
1. Resume Summarization
2. Structured Data Extraction
3. Named Entity Recognition (NER)
4. Resume Classification
5. Skill Tag Generation
6. Translation
7. Cold Email Generation
8. Email Rewriting
9. Interview Feedback Sentiment Analysis
"""

import json

from config import client, MODEL


# ============================================================
# Helper Function
# ============================================================

def _ask(
    system: str,
    user: str,
    temperature: float = 0,
    json_mode: bool = False,
) -> str:
    """
    Sends a request to the OpenAI model.

    Parameters
    ----------
    system : str
        System prompt that defines the AI's behavior.

    user : str
        User input or resume text.

    temperature : float
        Controls creativity.
        0 = factual
        1 = creative

    json_mode : bool
        If True, forces JSON output.

    Returns
    -------
    str
        AI response.
    """

    if client is None:
        if json_mode:
            return json.dumps(
                {
                    "fallback": True,
                    "message": "OpenAI is not configured. Add OPENAI_API_KEY to enable AI features.",
                }
            )
        return "OpenAI is not configured. Add OPENAI_API_KEY to enable AI features."

    kwargs = {
        "model": MODEL,
        "temperature": temperature,
        "messages": [
            {
                "role": "system",
                "content": system,
            },
            {
                "role": "user",
                "content": user,
            },
        ],
    }

    if json_mode:
        kwargs["response_format"] = {
            "type": "json_object"
        }

    try:
        response = client.chat.completions.create(**kwargs)
        return response.choices[0].message.content.strip()
    except Exception:
        if json_mode:
            return json.dumps(
                {
                    "fallback": True,
                    "message": "OpenAI request failed. Please check your API key or network connection.",
                }
            )
        return "OpenAI request failed. Please check your API key or network connection."


# ============================================================
# 1. Resume Summarization
# ============================================================

def summarize_resume(resume_text: str) -> str:
    """
    Generate a professional summary of the resume.
    """

    system = (
        "You are an experienced career coach.\n\n"
        "Read the resume carefully and write a professional "
        "3-sentence summary suitable for a LinkedIn About section."
    )

    return _ask(system, resume_text)


# ============================================================
# 2. Structured Data Extraction
# ============================================================

def extract_structured_data(resume_text: str) -> dict:
    """
    Extract structured information from the resume.
    """

    system = (
        "Extract information from the resume.\n\n"

        "Return ONLY valid JSON.\n\n"

        "Use exactly these keys:\n"

        "name\n"
        "email\n"
        "phone\n"
        "skills\n"
        "experience\n"
        "education\n\n"

        "skills should be a list.\n"

        "experience should be a list of objects containing:\n"
        "- title\n"
        "- company\n"
        "- years\n\n"

        "education should be a list containing:\n"
        "- degree\n"
        "- school\n\n"

        "Use null or [] when information is missing."
    )

    raw = _ask(
        system,
        resume_text,
        json_mode=True,
    )

    try:
        return json.loads(raw)
    except Exception:
        return {
            "name": None,
            "email": None,
            "phone": None,
            "skills": [],
            "experience": [],
            "education": [],
        }


# ============================================================
# 3. Named Entity Recognition
# ============================================================

def extract_entities(resume_text: str) -> dict:
    """
    Extract important entities from the resume.
    """

    system = (
        "You are an expert Named Entity Recognition system.\n\n"

        "Return ONLY JSON.\n\n"

        "Extract these entities:\n"

        "people\n"
        "companies\n"
        "job_titles\n"
        "technologies\n"
        "locations\n\n"

        "Each value should be a list."
    )

    raw = _ask(
        system,
        resume_text,
        json_mode=True,
    )

    try:
        return json.loads(raw)
    except Exception:
        return {
            "people": [],
            "companies": [],
            "job_titles": [],
            "technologies": [],
            "locations": [],
        }


# ============================================================
# 4. Resume Classification
# ============================================================

def classify_domain_and_level(resume_text: str) -> dict:
    """
    Classify resume domain and experience level.
    """

    system = (
        "Read the resume.\n\n"

        "Return ONLY JSON.\n\n"

        "Use two keys:\n"

        "domain\n"
        "seniority\n\n"

        "Domain must be one of:\n"

        "- Software Engineering\n"
        "- Data Science\n"
        "- Web Development\n"
        "- Artificial Intelligence\n"
        "- Cyber Security\n"
        "- Cloud Computing\n"
        "- DevOps\n"
        "- Marketing\n"
        "- Sales\n"
        "- Design\n"
        "- Finance\n"
        "- Human Resources\n"
        "- Other\n\n"

        "Seniority must be:\n"

        "- Fresher/Entry\n"
        "- Mid-Level\n"
        "- Senior"
    )

    raw = _ask(
        system,
        resume_text,
        json_mode=True,
    )

    try:
        return json.loads(raw)
    except Exception:
        return {
            "domain": "Other",
            "seniority": "Fresher/Entry",
        }


# ============================================================
# 5. Skill Tag Generation
# ============================================================

def tag_skills(resume_text: str) -> list:
    """
    Generate skill tags.
    """

    system = (
        "Read the resume.\n\n"

        "Return ONLY JSON.\n"

        "Generate between 5 and 10 skill tags.\n"

        'Return format:\n{"tags":["Python","SQL"]}'
    )

    raw = _ask(
        system,
        resume_text,
        json_mode=True,
    )

    try:
        return json.loads(raw)["tags"]
    except Exception:
        return []


# ============================================================
# 6. Translation
# ============================================================

def translate_text(
    text: str,
    target_language: str,
) -> str:
    """
    Translate text into another language.
    """

    system = (
        f"You are a professional translator.\n"
        f"Translate the given text into {target_language}.\n"
        "Return only the translated text."
    )

    return _ask(system, text)


# ============================================================
# 7. Cold Email Generator
# ============================================================

def generate_cold_email(
    resume_summary: str,
    job_title: str,
    company: str,
) -> str:
    """
    Generate a recruiter cold email.
    """

    system = (
        "You are an expert career coach.\n"

        "Write a professional cold email.\n"

        "Maximum 150 words.\n"

        "No subject line.\n"

        "Use the candidate summary as context."
    )

    user = f"""
Candidate Summary:
{resume_summary}

Job Title:
{job_title}

Company:
{company}
"""

    return _ask(
        system,
        user,
        temperature=0.6,
    )


# ============================================================
# 8. Rewrite Email
# ============================================================

def rewrite_email(
    email_text: str,
    tone: str = "more professional",
) -> str:
    """
    Rewrite the email using a different tone.
    """

    system = (
        f"Rewrite the email so it sounds {tone}.\n"
        "Keep the same meaning."
    )

    return _ask(
        system,
        email_text,
        temperature=0.5,
    )


# ============================================================
# 9. Feedback Sentiment Analysis
# ============================================================

def analyze_feedback_sentiment(
    feedback_text: str,
) -> dict:
    """
    Analyze interview feedback sentiment.
    """

    system = (
        "Analyze the interview feedback.\n\n"

        "Return ONLY JSON.\n\n"

        "Keys:\n"

        "sentiment\n"
        "reason\n\n"

        "Sentiment must be one of:\n"

        "- Positive\n"
        "- Neutral\n"
        "- Negative"
    )

    raw = _ask(
        system,
        feedback_text,
        json_mode=True,
    )

    try:
        return json.loads(raw)
    except Exception:
        return {
            "sentiment": "Neutral",
            "reason": "OpenAI response unavailable.",
        }

'''
# ============================================================
# Testing (Optional)
# ============================================================

if __name__ == "__main__":

    sample_resume = """
    John Doe

    Python Developer

    Skills:
    Python
    SQL
    Machine Learning

    Experience:
    Software Engineer at ABC Company
    """

    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(summarize_resume(sample_resume))

    print("\n")

    print("=" * 60)
    print("STRUCTURED DATA")
    print("=" * 60)
    print(extract_structured_data(sample_resume))

    print("\n")

    print("=" * 60)
    print("NER")
    print("=" * 60)
    print(extract_entities(sample_resume))

    print("\n")

    print("=" * 60)
    print("CLASSIFICATION")
    print("=" * 60)
    print(classify_domain_and_level(sample_resume))

    print("\n")

    print("=" * 60)
    print("SKILL TAGS")
    print("=" * 60)
    print(tag_skills(sample_resume))
'''