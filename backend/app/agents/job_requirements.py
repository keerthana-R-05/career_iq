ROLE_SKILLS = {
    'python developer': ['python', 'sql', 'data structures', 'flask', 'api development'],
    'java developer': ['java', 'sql', 'data structures', 'spring', 'oops'],
    'frontend developer': ['javascript', 'html', 'css', 'react', 'responsive design'],
    'data analyst': ['sql', 'python', 'pandas', 'excel', 'data visualisation'],
    'qa automation engineer': ['selenium', 'java', 'python', 'testing', 'api testing'],
}

def canonical_role(value: str) -> str:
    v=(value or '').strip().lower()
    aliases={'qa engineer':'qa automation engineer','automation tester':'qa automation engineer','web developer':'frontend developer','data analytics':'data analyst'}
    for alias, canonical in aliases.items():
        if alias in v: return canonical.title()
    for key in ROLE_SKILLS:
        if key in v: return key.title()
    return (value or 'Career Discovery').strip()

def detect_jd_role(job_description: str) -> str:
    jd=(job_description or '').lower()
    if not jd.strip(): return ''
    # Explicit role/title phrases take priority over skill overlap.
    title_patterns = [
      ('qa automation engineer', ['qa automation engineer','automation test engineer','qa engineer','test automation engineer']),
      ('frontend developer', ['frontend developer','front-end developer','frontend engineer','react developer','ui developer']),
      ('data analyst', ['data analyst','business data analyst','analytics analyst']),
      ('java developer', ['java developer','java software engineer','java backend developer']),
      ('python developer', ['python developer','python software engineer','python backend developer'])]
    for role, phrases in title_patterns:
        if any(p in jd for p in phrases): return role.title()
    scores={}
    for role, skills in ROLE_SKILLS.items():
        scores[role]=sum(1 for skill in skills if skill in jd)
    ranked=sorted(scores.items(),key=lambda x:x[1],reverse=True)
    if ranked and ranked[0][1]>=3 and (len(ranked)==1 or ranked[0][1]>ranked[1][1]):
        return ranked[0][0].title()
    return ''

def analyse_job(target_role: str, job_description: str = '', resume_skills=None) -> dict:
    target=canonical_role(target_role)
    role_key=next((k for k in ROLE_SKILLS if k in target.lower()), '')
    jd_role=detect_jd_role(job_description)
    required=ROLE_SKILLS.get(role_key, [])
    resume={str(s).lower() for s in (resume_skills or [])}
    resume_gaps=[s for s in required if s.lower() not in resume]
    resume_match=[s for s in required if s.lower() in resume]
    jd_mismatch=bool(target_role and jd_role and jd_role.lower()!=target.lower())
    resume_mismatch=bool(target_role and resume and not any(s.lower() in resume for s in required))
    return {'target_role':target,'detected_role':jd_role or target,'jd_detected_role':jd_role,
            'required_skills':required,'resume_matched_skills':resume_match,'resume_skill_gaps':resume_gaps,
            'resume_target_mismatch':resume_mismatch,'jd_target_mismatch':jd_mismatch,
            'message':('Your resume does not currently show the core skills for the selected target. This is a profile mismatch, not proof that you cannot perform the role.' if resume_mismatch else 'Your resume contains some evidence relevant to the selected target role.') + (' The pasted job description appears to describe a different role.' if jd_mismatch else '')}
