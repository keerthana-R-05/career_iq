import re

SKILLS = ["python", "java", "c++", "javascript", "react", "html", "css", "sql",
          "mysql", "postgresql", "flask", "django", "fastapi", "selenium",
          "pandas", "numpy", "machine learning", "communication", "french", "german",
          "spanish", "hindi", "tamil", "english", "data structures", "api development",
          "spring", "oops", "responsive design", "excel", "data visualisation",
          "testing", "api testing", "data analysis", "git", "github"]

def analyse_candidate(text: str) -> dict:
    lower = text.lower()
    found = [skill for skill in SKILLS if re.search(r"(?<![a-z])" + re.escape(skill) + r"(?![a-z])", lower)]
    education = [line.strip() for line in text.splitlines() if any(x in line.lower() for x in ["b.tech", "b.e.", "bachelor", "master", "degree"])]
    projects = [line.strip() for line in text.splitlines() if "project" in line.lower()]
    return {
        "skills": found,
        "education_evidence": education[:5],
        "project_evidence": projects[:8],
        "experience_band": "1-3 years" if re.search(r"\b[1-3]\s*years?\b", lower) else "College student / Fresher",
        "languages": [s for s in found if s in ["english", "french", "german", "spanish", "hindi", "tamil"]],
        "evidence_note": "Resume matches are unverified claims until supported by assessment or documented evidence."
    }
