import re


def analyze_resume_text(resume_text: str) -> dict:
    text = resume_text.strip()
    text_lower = text.lower()

    score = 0
    strengths = []
    weaknesses = []

    # -------------------------
    # 1. Section Completeness (25)
    # -------------------------
    section_score = 0
    sections_found = []

    expected_sections = {
        "skills": 5,
        "experience": 8,
        "education": 5,
        "projects": 4,
        "summary": 3,
    }

    for section, points in expected_sections.items():
        if section in text_lower:
            section_score += points
            sections_found.append(section.capitalize())

    score += section_score

    if sections_found:
        strengths.append(f"Sections detected: {', '.join(sections_found)}")
    else:
        weaknesses.append("No major resume sections detected clearly")

    if "experience" not in text_lower:
        weaknesses.append("Experience section missing")
    if "skills" not in text_lower:
        weaknesses.append("Skills section missing")
    if "education" not in text_lower:
        weaknesses.append("Education section missing")

    # -------------------------
    # 2. Skills Quality (20)
    # -------------------------
    skill_keywords = [
        "python", "java", "javascript", "sql", "react", "fastapi",
        "aws", "docker", "postgresql", "git", "html", "css",
        "node", "mongodb", "pandas", "numpy", "tensorflow"
    ]

    found_skills = [skill for skill in skill_keywords if skill in text_lower]
    skill_count = len(found_skills)

    if skill_count >= 8:
        score += 20
        strengths.append(f"Strong technical skill coverage: {', '.join(found_skills[:8])}")
    elif skill_count >= 5:
        score += 15
        strengths.append(f"Good technical skill coverage: {', '.join(found_skills[:5])}")
    elif skill_count >= 3:
        score += 10
        strengths.append(f"Some technical skills found: {', '.join(found_skills[:3])}")
    else:
        score += 5
        weaknesses.append("Limited technical skill keywords detected")

    # -------------------------
    # 3. Action Verbs (15)
    # -------------------------
    action_verbs = [
        "developed", "built", "designed", "implemented", "optimized",
        "created", "engineered", "deployed", "automated", "improved",
        "led", "integrated", "analyzed", "managed", "delivered"
    ]

    found_verbs = [verb for verb in action_verbs if verb in text_lower]
    verb_count = len(found_verbs)

    if verb_count >= 8:
        score += 15
        strengths.append("Strong use of action verbs")
    elif verb_count >= 5:
        score += 10
        strengths.append("Good use of action verbs")
    elif verb_count >= 2:
        score += 6
        weaknesses.append("Could use more strong action verbs")
    else:
        score += 2
        weaknesses.append("Resume lacks strong action-oriented language")

    # -------------------------
    # 4. Measurable Impact (15)
    # -------------------------
    metric_matches = re.findall(r"\b\d+%|\b\d+\+|\$\d+|\b\d+\b", text)

    if len(metric_matches) >= 8:
        score += 15
        strengths.append("Strong measurable impact shown with metrics")
    elif len(metric_matches) >= 4:
        score += 10
        strengths.append("Some measurable impact detected")
    elif len(metric_matches) >= 1:
        score += 5
        weaknesses.append("Resume has limited measurable achievements")
    else:
        weaknesses.append("No measurable achievements detected")

    # -------------------------
    # 5. Contact / Professional Presence (10)
    # -------------------------
    contact_score = 0

    if "@" in text:
        contact_score += 4
    else:
        weaknesses.append("Email not detected")

    if "linkedin.com" in text_lower:
        contact_score += 3
    else:
        weaknesses.append("LinkedIn profile not detected")

    if "github.com" in text_lower:
        contact_score += 3
    else:
        weaknesses.append("GitHub profile not detected")

    score += contact_score

    if contact_score >= 7:
        strengths.append("Professional contact links detected")

    # -------------------------
    # 6. Resume Length / Clarity (15)
    # -------------------------
    word_count = len(text.split())

    if 350 <= word_count <= 900:
        score += 15
        strengths.append(f"Good resume content length ({word_count} words)")
    elif 250 <= word_count < 350 or 900 < word_count <= 1100:
        score += 10
        weaknesses.append(f"Resume length is acceptable but not ideal ({word_count} words)")
    elif 150 <= word_count < 250:
        score += 6
        weaknesses.append(f"Resume may be too short ({word_count} words)")
    else:
        score += 3
        weaknesses.append(f"Resume length needs improvement ({word_count} words)")

    # Final cap
    score = min(score, 100)

    return {
        "score": score,
        "strengths": strengths,
        "weaknesses": weaknesses,
        "detected_skills": found_skills,
        "detected_action_verbs": found_verbs,
        "word_count": word_count
    }