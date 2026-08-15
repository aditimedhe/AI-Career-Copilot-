"""
resume_parser.py
----------------
Reads resume files (.txt, .md, and .pdf)
and converts them into plain text.
"""

import os


def load_resume(path: str) -> str:
    """
    Reads a resume file and returns its text.
    """

    # Get the file extension
    extension = os.path.splitext(path)[1].lower()

    # Handle PDF files
    if extension == ".pdf":

        from pypdf import PdfReader

        reader = PdfReader(path)

        text = "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

    # Handle TXT and Markdown files
    elif extension in [".txt", ".md"]:

        with open(path, "r", encoding="utf-8") as file:

            text = file.read()

    else:

        raise ValueError(
            f"Unsupported file type: {extension}"
        )

    # Remove extra spaces
    text = text.strip()

    # Check if text is empty
    if not text:

        raise ValueError(
            "No readable text found in the resume."
        )

    return text

if __name__ == "__main__":
    text = load_resume("sample_resume.txt")
    print(text)