COURSES = {
    "python": {"title":"Python programming practice","provider":"Python.org tutorial","url":"https://docs.python.org/3/tutorial/"},
    "sql": {"title":"SQL learning path","provider":"SQLBolt","url":"https://sqlbolt.com/"},
    "javascript": {"title":"JavaScript guide","provider":"MDN","url":"https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide"},
    "react": {"title":"React learn","provider":"React documentation","url":"https://react.dev/learn"},
    "selenium": {"title":"Selenium documentation","provider":"Selenium","url":"https://www.selenium.dev/documentation/"},
    "pandas": {"title":"Pandas getting started","provider":"Pandas","url":"https://pandas.pydata.org/docs/getting_started/index.html"}
}

def recommend_learning(profile: dict, requirements: dict):
    have = set(profile.get("skills", []))
    required = requirements.get("required_skills", [])
    gaps = [s for s in required if s.lower() not in have]
    resources = []
    for gap in gaps:
        item = COURSES.get(gap.lower())
        if item:
            resources.append({"skill":gap, **item, "type":"Curated resource"})
        else:
            resources.append({"skill":gap, "title":f"Learn {gap}", "provider":"Search learning resources",
                              "url":f"https://www.google.com/search?q={gap.replace(' ','+')}+course", "type":"Search link"})
    roadmap=[f"Strengthen {skill} using the linked learning resource." for skill in gaps]
    if not roadmap: roadmap=["Practise the core skills for your target role.", "Build a role-relevant portfolio project.", "Complete a practical reassessment and review your results."]
    roadmap += ["Build or improve a project that demonstrates the target-role skills.", "Complete a reassessment to measure progress against the same role requirements."]
    return {"target_role":requirements.get("target_role", ""), "skill_gaps":gaps, "resources":resources, "roadmap":roadmap}
