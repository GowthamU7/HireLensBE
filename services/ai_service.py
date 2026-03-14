from openai import OpenAI
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None


def generate_resume_feedback(resume_text: str, job_description: str | None = None) -> dict:
    if not client:
        return {"error": "OPENAI_API_KEY is missing in .env"}

    try:
        prompt = f"""
You are an expert resume reviewer for software engineering, backend, and data roles.

Analyze the following resume and return:
1. A short overall assessment
2. 5 concrete improvement suggestions
3. A rewritten professional summary
4. 3 stronger resume bullet examples
5. Missing keywords that are important for the target role

Resume:
{resume_text}
"""

        if job_description and job_description.strip():
            prompt += f"""

Target Job Description:
{job_description}
"""

        prompt += """

Return the answer in valid JSON with keys:
overall_assessment, improvement_suggestions, rewritten_summary, rewritten_bullets, missing_keywords
"""

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt
        )

        return {"raw_response": response.output_text}

    except Exception as e:
        return {"error": str(e)}


def rewrite_single_bullet(bullet_text: str, job_description: str | None = None) -> dict:
    if not client:
        return {"error": "OPENAI_API_KEY is missing in .env"}

    try:
        prompt = f"""
Rewrite this resume bullet to make it stronger, more specific, and more achievement-oriented.

Original bullet:
{bullet_text}
"""

        if job_description and job_description.strip():
            prompt += f"""

Target Job Description:
{job_description}
"""

        prompt += """

Return valid JSON with one key:
rewritten_bullet
"""

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt
        )

        return {"raw_response": response.output_text}

    except Exception as e:
        return {"error": str(e)}