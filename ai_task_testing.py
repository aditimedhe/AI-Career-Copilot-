# ============================================================
# Testing (Optional)
# ============================================================
from ai_tasks import (
    summarize_resume,
    extract_structured_data,
    extract_entities,
    classify_domain_and_level,
    tag_skills,
)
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
    