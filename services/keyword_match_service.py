import re
from collections import Counter


COMMON_WORDS = {
    "the", "and", "or", "with", "for", "to", "of", "in", "on", "a", "an",
    "is", "are", "be", "as", "by", "at", "from", "that", "this", "will",
    "you", "your", "our", "we", "they", "their", "has", "have", "had",
    "using", "use", "used", "ability", "required", "preferred", "strong",
    "experience", "skills", "knowledge", "work", "working", "team",
    "developer", "engineer", "engineering", "software"
}

TECH_KEYWORDS = [
    "python", "java", "javascript", "typescript", "react", "fastapi",
    "node.js", "node", "sql", "postgresql", "mysql", "mongodb",
    "docker", "kubernetes", "aws", "azure", "gcp", "git", "github",
    "rest", "api", "microservices", "redis", "linux", "html", "css",
    "tailwind", "pandas", "numpy", "spark", "airflow", "dbt",
    "databricks", "etl", "elt", "ci/cd", "jenkins", "terraform"
]


def normalize_text(text: str) -> str:
    return re.sub(r"[^a-zA-Z0-9+.#/ ]", " ", text.lower())


def extract_keywords(text: str) -> list[str]:
    text = normalize_text(text)
    words = text.split()

    filtered = []
    for word in words:
        if len(word) < 3:
            continue
        if word in COMMON_WORDS:
            continue
        filtered.append(word)

    return filtered


def extract_tech_keywords(text: str) -> list[str]:
    text_lower = text.lower()
    found = []

    for keyword in TECH_KEYWORDS:
        if keyword in text_lower:
            found.append(keyword)

    return sorted(list(set(found)))


def match_resume_to_job(resume_text: str, job_description: str) -> dict:
    resume_text_lower = resume_text.lower()
    jd_text_lower = job_description.lower()

    jd_keywords = extract_tech_keywords(job_description)
    matched_keywords = [kw for kw in jd_keywords if kw in resume_text_lower]
    missing_keywords = [kw for kw in jd_keywords if kw not in resume_text_lower]

    # Weighted scoring
    if len(jd_keywords) == 0:
        keyword_score = 0
    else:
        keyword_score = int((len(matched_keywords) / len(jd_keywords)) * 70)

    # Broad text overlap score
    resume_words = extract_keywords(resume_text)
    jd_words = extract_keywords(job_description)

    resume_counter = Counter(resume_words)
    jd_unique = set(jd_words)

    overlap_count = sum(1 for word in jd_unique if word in resume_counter)

    if len(jd_unique) == 0:
        overlap_score = 0
    else:
        overlap_score = int((overlap_count / len(jd_unique)) * 30)

    overall_score = min(keyword_score + overlap_score, 100)

    recommendations = []

    if missing_keywords:
        recommendations.append(
            f"Consider adding these missing keywords where genuinely applicable: {', '.join(missing_keywords[:10])}"
        )

    if overall_score < 50:
        recommendations.append("Resume appears weakly aligned with this job description.")
    elif overall_score < 75:
        recommendations.append("Resume is moderately aligned but could be tailored further.")
    else:
        recommendations.append("Resume shows strong alignment with the job description.")

    return {
        "match_score": overall_score,
        "job_keywords": jd_keywords,
        "matched_keywords": matched_keywords,
        "missing_keywords": missing_keywords,
        "recommendations": recommendations
    }