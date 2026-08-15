"""
interview_bot.py
----------------

Conversation memory for the AI Career Copilot.

This file creates a chatbot that role-plays as the
candidate whose resume was uploaded.
"""

from config import client, MODEL


class Conversation:
    """
    A reusable conversation class.

    It stores every message so the AI
    remembers the interview.
    """

    def __init__(
        self,
        system: str,
        temperature: float = 0.6,
    ):

        self.temperature = temperature

        self.messages = [
            {
                "role": "system",
                "content": system,
            }
        ]

    def ask(self, user_text: str) -> str:
        """
        Send one user message
        and return AI response.
        """

        self.messages.append(
            {
                "role": "user",
                "content": user_text,
            }
        )

        if client is None:
            reply = (
                "OpenAI is not configured. "
                "Add OPENAI_API_KEY to enable live interview responses."
            )
        else:
            try:
                response = client.chat.completions.create(
                    model=MODEL,
                    messages=self.messages,
                    temperature=self.temperature,
                )
                reply = response.choices[0].message.content.strip()
            except Exception:
                reply = (
                    "OpenAI request failed. "
                    "Please check your API key or network connection."
                )

        self.messages.append(
            {
                "role": "assistant",
                "content": reply,
            }
        )

        return reply

    def reset(self):
        """
        Remove conversation history.
        """

        self.messages = self.messages[:1]


# ==========================================================
# Candidate Prompt
# ==========================================================

def candidate_system(resume_text: str) -> str:
    """
    Build the system prompt that makes
    GPT role-play as the resume owner.
    """

    return f"""
You are role-playing as the candidate described
in the resume below.

The user is acting as the interviewer.

Your job is to answer interview questions
exactly like the candidate would.

Rules:

1. Speak in FIRST PERSON.

Example:

"I developed..."

"I worked..."

"I completed..."

2. Base answers on the resume.

3. If information is missing,
give a short realistic answer.

Do NOT invent unrealistic achievements.

4. Behavioural questions
should follow the STAR method.

Situation

Task

Action

Result

5. Keep answers between
3 and 6 sentences.

Resume

{resume_text}
"""


# ==========================================================
# Factory Function
# ==========================================================

def make_interview_bot(
    resume_text: str,
) -> Conversation:
    """
    Create a ready-to-use interview bot.
    """

    return Conversation(
        system=candidate_system(resume_text),
        temperature=0.6,
    )


# ==========================================================
# Terminal Practice
# ==========================================================

def run_cli_practice(
    resume_text: str,
):
    """
    Practice interview
    inside terminal.
    """

    bot = make_interview_bot(resume_text)

    print("=" * 60)
    print("Mock Interview Started")
    print("Type 'quit' to exit.")
    print("=" * 60)

    while True:

        question = input("\nInterviewer: ")

        if question.lower() in (
            "quit",
            "exit",
        ):
            print("\nInterview Ended.")
            break

        answer = bot.ask(question)

        print("\nCandidate:")
        print(answer)


# ==========================================================
# Testing
# ==========================================================

if __name__ == "__main__":

    sample_resume = """
    John Doe

    Python Developer

    Skills:
    Python
    SQL
    Machine Learning

    Experience:
    Software Engineer
    """

    run_cli_practice(sample_resume)