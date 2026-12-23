def recommend_roles(profile: dict, assessment: dict | None = None, target_role: str = ""):
    skills = set(profile.get("skills", []))
    roles = []
    if target_role:
        roles.append({"role":target_role,"reason":"Your selected target role. Use the personalised skill roadmap and assessment evidence to work towards this goal."})
    if "python" in skills or "flask" in skills:
        roles.append({"role":"Junior Python Developer","reason":"Resume mentions Python/backend skills; verify with practical assessment."})
    if "sql" in skills or "pandas" in skills:
        roles.append({"role":"Junior Data Analyst","reason":"Resume mentions data or database skills; verify with an applied task."})
    if "selenium" in skills:
        roles.append({"role":"QA Automation Engineer","reason":"Resume mentions Selenium; validate automation fundamentals."})
    if "react" in skills or "javascript" in skills:
        roles.append({"role":"Frontend Developer","reason":"Resume mentions web development skills; validate with a frontend task."})
    return roles or [{"role":"Entry-Level IT Trainee","reason":"Insufficient profile evidence for a more specific recommendation; complete assessments."}]
