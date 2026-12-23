from app.agents.candidate_profile import analyse_candidate
from app.agents.job_requirements import analyse_job
from app.agents.career_recommendation import recommend_roles
from app.agents.learning_recommendation import recommend_learning

def run_analysis(resume_text: str, target_role: str, job_description: str, mode: str):
    profile=analyse_candidate(resume_text)
    requirements=analyse_job(target_role, job_description, profile.get("skills", []))
    if mode == "discovery":
        requirements["target_role"] = ""
        requirements["required_skills"] = []
        requirements["message"] = "Career Discovery mode: suggested roles are based on resume evidence; complete assessments to validate them."
    roles=recommend_roles(profile, target_role=target_role)
    learning=recommend_learning(profile, requirements)
    return {"profile":profile,"requirements":requirements,"career_recommendations":roles,"learning":learning}
